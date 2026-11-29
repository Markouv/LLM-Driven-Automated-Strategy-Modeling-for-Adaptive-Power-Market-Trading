"""Audit saved decisions and summarize the four paired, complete experiments.

Use --progress during execution to audit completed weeks without publishing
partial-trajectory confidence intervals. The default requires all 50 trajectories
and all 361 evaluation days for each method before producing the final tables.
"""
from __future__ import annotations

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace


import argparse
from collections import Counter
from datetime import datetime
import json
Path = _workspace.WorkspacePath
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from scipy.stats import t

from scenarios import DEFAULT_RUN

METHODS = ('with_attribution', 'without_attribution', 'fixed', 'rolling_stochastic')
ADAPTIVE = METHODS[:2]


def independent_profit(q, segments, prices, actual):
    """Independent vectorized implementation of the unchanged market settlement."""
    load, lt, da = (actual[:, :, j] for j in range(3))
    clear = (segments * (prices >= lt[:, :, None])).sum(axis=2)
    spread = lt - da
    pos, neg = np.maximum(spread, 0), np.maximum(-spread, 0)
    cost = spread * clear
    cost += 1.5 * pos * np.maximum(.30 * load - q, 0)
    cost += 1.2 * neg * np.maximum(q - 1.08 * load, 0)
    cost += 1.1 * pos * np.maximum(.20 * load - clear, 0)
    cost += .9 * neg * np.maximum(clear - .55 * load, 0)
    return -cost.sum(axis=1)


def check_decisions(q, segments, prices, forecast):
    n = len(forecast)
    assert q.shape == (n, 24)
    assert segments.shape == prices.shape == (n, 24, 2)
    assert all(np.isfinite(v).all() for v in (q, segments, prices))
    assert (q >= -1e-5).all() and (segments >= -1e-5).all()
    assert (q <= 1.2 * forecast[:, :, 0] + 1e-5).all()
    assert np.allclose(segments.sum(axis=2), q, atol=1e-6, rtol=0)
    assert np.allclose(segments[:, :, 0], segments[:, :, 1], atol=1e-5, rtol=0)
    assert (prices >= -1e-5).all() and (prices <= 2000 + 1e-5).all()


def mean_interval(values):
    x = np.asarray(values, dtype=float)
    assert len(x) == 50 and np.isfinite(x).all()
    sd = float(x.std(ddof=1)); se = sd / np.sqrt(len(x))
    mean = float(x.mean()); width = float(t.ppf(.975, len(x) - 1) * se)
    return dict(n=len(x), mean_profit=mean, ci95_low=mean-width,
                ci95_high=mean+width, sample_sd=sd, standard_error=se,
                median=float(np.median(x)), q25=float(np.quantile(x, .25)),
                q75=float(np.quantile(x, .75)))


def audit(run, progress=False):
    archive = _workspace.mapped_call(np.load, [0], run / 'truth.npz')
    actual, dates = archive['actual'], archive['dates']
    assert len(actual) == 368 and len(dates) == 368
    totals = {sid: {} for sid in range(1, 51)}
    counts = Counter(); weekly_counts = Counter(); accepted_counts = Counter()
    fallback_counts = Counter(); repair_counts = Counter(); model_counts = Counter()
    usage_counts = {method:Counter() for method in ADAPTIVE}
    max_difference = 0.; audited_days = 0
    for sid in range(1, 51):
        forecast = _workspace.mapped_call(np.load, [0], run / f'scenarios/formal/formal_{sid:03d}.npz')['forecast']
        baseline = _workspace.mapped_call(pd.read_csv, [0], run / f'results/formal/baselines_{sid:03d}.csv')
        saved_bids = _workspace.mapped_call(np.load, [0], run / f'results/formal/baseline_bids_{sid:03d}.npz')
        assert len(baseline) == 722
        for method in METHODS[2:]:
            frame = baseline.loc[baseline.method == method].sort_values('date')
            assert frame.date.tolist() == dates[7:].tolist()
            assert (frame.scenario_id == sid).all()
            q = saved_bids[method]
            segments = np.repeat((q / 2)[:, :, None], 2, axis=2)
            prices = np.full(segments.shape, 2000.)
            check_decisions(q, segments, prices, forecast[7:])
            profit = independent_profit(q, segments, prices, actual[7:])
            error = float(np.max(np.abs(profit - frame.profit.to_numpy())))
            assert error < 1e-4, (sid, method, error)
            max_difference = max(max_difference, error); audited_days += len(frame)
            totals[sid][method] = float(frame.profit.sum()); counts[method] += 1
        for method in ADAPTIVE:
            folder = run / f'adaptive/formal/{sid:03d}/{method}'
            weekly = []
            for start in range(7, len(actual), 7):
                week = folder / f'week_{start:03d}'
                daily_path, bids_path = week/'realized_daily.csv', week/'decisions.json'
                if not daily_path.exists() or not bids_path.exists():
                    if progress:
                        break
                    raise AssertionError(f'Missing completed week: {week}')
                end = min(start + 7, len(actual))
                frame = _workspace.mapped_call(pd.read_csv, [0], daily_path)
                assert frame.date.tolist() == dates[start:end].tolist()
                assert (frame.scenario_id == sid).all() and (frame.method == method).all()
                assert (frame.information_end == str(dates[start-1])).all()
                assert (frame.update_start == str(dates[start])).all()
                history = json.loads((week/'historical_feedback.json').read_text())
                assert history['information_end'] == str(dates[start-1])
                assert history['historical_days'] == 7
                assert [r['date'] for r in history['realized_daily_performance']] == dates[start-7:start].tolist()
                bids = json.loads(bids_path.read_text())
                assert [r['date'] for r in bids] == dates[start:end].tolist()
                q = np.array([r['Q_bid'] for r in bids])
                segments = np.array([r['Q_bid_segment'] for r in bids])
                prices = np.array([r['P_bid'] for r in bids])
                check_decisions(q, segments, prices, forecast[start:end])
                profit = independent_profit(q, segments, prices, actual[start:end])
                error = float(np.max(np.abs(profit-frame.profit.to_numpy())))
                assert error < 1e-4, (sid, method, start, error)
                max_difference = max(max_difference, error); audited_days += len(frame)
                accepted = json.loads((week/'accepted.json').read_text())
                accepted_counts[method] += int(accepted['accepted_new_code'])
                weekly_counts[method] += 1
                repair_counts[method] += len(accepted['interface_errors'])
                fallback_counts[method] += int(frame.daily_fallback.sum())
                for call in week.glob('llm_*.json'):
                    details = json.loads(call.read_text())
                    model_counts[details.get('returned_model', details['model'])] += 1
                    usage_counts[method]['successful_calls'] += 1
                    for name in ('prompt_tokens', 'completion_tokens', 'total_tokens'):
                        usage_counts[method][name] += (details.get('usage') or {}).get(name, 0)
                weekly.append(frame)
            complete_file = run / f'results/formal/{method}_{sid:03d}.csv'
            if complete_file.exists():
                full = _workspace.mapped_call(pd.read_csv, [0], complete_file)
                combined = pd.concat(weekly, ignore_index=True)
                assert full.date.tolist() == combined.date.tolist() == dates[7:].tolist()
                assert np.allclose(full.profit, combined.profit, rtol=0, atol=1e-6)
                assert full.date.nunique() == 361 and len(weekly) == 52
                totals[sid][method] = float(full.profit.sum()); counts[method] += 1
            elif not progress:
                raise AssertionError(f'Missing complete trajectory: {complete_file}')
    info = dict(updated_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        all_four_methods_complete=all(counts[m] == 50 for m in METHODS),
        complete_trajectories={m:counts[m] for m in METHODS},
        completed_weekly_updates={m:weekly_counts[m] for m in ADAPTIVE},
        accepted_weekly_updates={m:accepted_counts[m] for m in ADAPTIVE},
        interface_validation_failures={m:repair_counts[m] for m in ADAPTIVE},
        daily_fallbacks={m:fallback_counts[m] for m in ADAPTIVE},
        successful_calls_in_completed_weeks=dict(model_counts),
        llm_usage_in_completed_weeks={method:dict(usage_counts[method]) for method in ADAPTIVE},
        audited_method_days=audited_days, maximum_settlement_difference_CNY=max_difference,
        score_start=str(dates[7]), score_end=str(dates[-1]), scored_days=361,
        historical_window_days=7, update_cadence_days=7,
        profit_definition='Negative original settlement cost; excludes fixed retail revenue',
        interval_scope='Conditional on the fixed historical path, the synthetic forecast generator, and this LLM protocol; not a future market profit prediction interval')
    if not progress:
        assert info['all_four_methods_complete'] and audited_days == 72200
    return pd.DataFrame.from_dict(totals, orient='index').rename_axis('scenario_id').reindex(columns=METHODS), info


def summarize(run):
    totals, info = audit(run)
    summaries = [dict(method=m, **mean_interval(totals[m])) for m in METHODS]
    pairs = []
    for left, right in [('with_attribution', 'without_attribution'),
                        ('with_attribution', 'rolling_stochastic'),
                        ('with_attribution', 'fixed'),
                        ('rolling_stochastic', 'fixed')]:
        diff = totals[left] - totals[right]
        stats = mean_interval(diff)
        se = stats['standard_error']; mean = stats['mean_profit']
        p = float(t.sf(mean/se, 49)) if se else (0. if mean > 0 else 1.)
        pairs.append(dict(comparison=f'{left}_minus_{right}', left=left, right=right,
            **stats, positive_scenarios=int((diff > 0).sum()),
            negative_scenarios=int((diff < 0).sum()), tied_scenarios=int((diff == 0).sum()),
            one_sided_p_value=p))
    # The user's two primary comparisons form one family. Show unadjusted 95%
    # intervals as requested, and Holm-adjusted one-sided p-values separately.
    order = sorted(range(2), key=lambda i:pairs[i]['one_sided_p_value'])
    previous = 0.
    for rank, i in enumerate(order):
        adjusted = max(previous, min(1., (2-rank)*pairs[i]['one_sided_p_value']))
        pairs[i]['holm_adjusted_p_two_primary'] = adjusted; previous = adjusted
    info['paired_comparison_rule'] = 'Unadjusted two-sided 95% mean-difference t intervals; Holm adjustment of one-sided p-values for the two primary comparisons'
    info['attribution_has_highest_sample_mean'] = bool(all(totals.with_attribution.mean() > totals[m].mean() for m in METHODS[1:]))
    info['attribution_superior_in_two_primary_comparisons_at_family_alpha_05'] = bool(all(pairs[i]['mean_profit'] > 0 and pairs[i]['holm_adjusted_p_two_primary'] < .05 for i in range(2)))
    info['method_ranking_by_mean_profit'] = sorted(METHODS, key=lambda m:totals[m].mean(), reverse=True)
    totals.to_csv(run/'formal_four_method_profit_by_scenario.csv')
    pd.DataFrame(summaries).to_csv(run/'formal_four_method_profit_summary.csv', index=False)
    pd.DataFrame(pairs).to_csv(run/'formal_paired_profit_comparisons.csv', index=False)
    (run/'four_method_result_audit.json').write_text(json.dumps(info, ensure_ascii=False, indent=2))
    payload = dict(scenarios=totals.reset_index().to_dict(orient='records'),
        summary=summaries, paired_comparisons=pairs, audit=info,
        t_critical_95_df49=float(t.ppf(.975,49)))
    (run/'four_method_profit_payload.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    return payload


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--progress', action='store_true')
    args = parser.parse_args()
    if args.progress:
        _, info = audit(args.run, progress=True)
        (args.run/'adaptive_progress_audit.json').write_text(json.dumps(info, ensure_ascii=False, indent=2))
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        payload = summarize(args.run)
        print(json.dumps({k:v for k,v in payload.items() if k!='scenarios'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
