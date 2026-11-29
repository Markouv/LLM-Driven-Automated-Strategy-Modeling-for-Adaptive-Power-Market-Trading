"""Complete five-method report without rewriting the earlier adaptive report."""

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

from itertools import combinations
Path = _workspace.WorkspacePath
import numpy as np
import pandas as pd
from run_experiment import OUT, CASH_KEYS, data, read, jwrite, baseline_dir, now
from summarize import mean_ci

DEST = OUT / 'rolling_completion_v1'
METHODS = ['with_attribution', 'without_attribution', 'rolling', 'fixed']
NAMES = dict(with_attribution='有归因自适应', without_attribution='无归因自适应',
             rolling='滚动随机优化', fixed='固定策略', groundtruth='Groundtruth最优值')


def main():
    _, _, dates = data(1)
    scored = list(map(str, dates[14:153]))
    # The three previously audited methods remain the original saved results.
    base = _workspace.mapped_call(pd.read_csv, [0], OUT/'summary'/'daily_profit.csv')
    assert set(base.method) == {'fixed', 'with_attribution', 'without_attribution'}
    rows = []
    for sid in range(1, 51):
        for d in range(14, 153):
            date = str(dates[d]); p = baseline_dir('rolling', sid, date)
            assert (p/'completed.json').is_file(), str(p)
            r = read(p/'result.json')
            rows.append(dict(scenario_id=sid, method='rolling', week=(d-14)//7+1,
                             date=date, history_end=str(dates[d-1]), accepted=None,
                             profit=r['profit'], **r['cash_components']))
    daily = pd.concat([base, pd.DataFrame(rows)], ignore_index=True)
    assert len(daily) == 4*50*139
    for (method, sid), group in daily.groupby(['method', 'scenario_id']):
        assert list(group.date) == scored and np.isfinite(group.profit).all()
    totals = daily.groupby(['scenario_id', 'method']).profit.sum().unstack('method')[METHODS]
    assert list(totals.index) == list(range(1, 51)) and totals.notna().all().all()
    previous = _workspace.mapped_call(pd.read_csv, [0], OUT/'summary'/'profit_by_scenario.csv', index_col='scenario_id')
    prior_error = float(np.abs(totals[previous.columns].to_numpy()-previous.to_numpy()).max())
    assert prior_error < 1e-8
    gt = _workspace.mapped_call(pd.read_csv, [0], OUT/'summary'/'groundtruth_daily.csv')
    assert list(gt.date) == scored and np.isfinite(gt.profit).all()
    oracle = float(gt.profit.sum())
    excess = daily.profit-daily.date.map(gt.set_index('date').objective_bound)
    assert excess.max() <= 1e-3
    summary = [dict(method=m, **mean_ci(totals[m]), unit='USD', days=139,
                    estimate_type='mean_over_50_forecast_trajectories') for m in METHODS]
    summary.append(dict(method='groundtruth', mean_usd=oracle, ci95_low_usd=None,
                        ci95_high_usd=None, ci95_half_width_usd=None, n_scenarios=1,
                        unit='USD', days=139, estimate_type='single_common_truth_optimum'))
    pairs = []; values = []
    contrasts = list(combinations(METHODS, 2)) + [(m, 'groundtruth') for m in METHODS]
    for a, b in contrasts:
        diff = totals[a]-(oracle if b == 'groundtruth' else totals[b])
        pairs.append(dict(method_a=a, method_b=b, contrast=f'{a} minus {b}',
                          primary=(a,b)==('with_attribution','without_attribution'),
                          reference_type='constant_common_truth' if b=='groundtruth' else 'paired_forecast_id',
                          **mean_ci(diff), positive_scenarios=int((diff>0).sum()),
                          negative_scenarios=int((diff<0).sum()), equal_scenarios=int((diff==0).sum())))
        values.extend(dict(scenario_id=int(s), method_a=a, method_b=b,
                           difference_usd=float(v)) for s,v in diff.items())
    assert len(pairs) == 10
    target = DEST/'summary'; target.mkdir(parents=True, exist_ok=True)
    daily.to_csv(target/'daily_profit.csv', index=False)
    totals.to_csv(target/'profit_by_scenario.csv')
    pd.DataFrame(summary).to_csv(target/'profit_summary.csv', index=False)
    pd.DataFrame(pairs).to_csv(target/'paired_profit_comparisons.csv', index=False)
    pd.DataFrame(values).to_csv(target/'paired_profit_by_scenario.csv', index=False)
    gt.to_csv(target/'groundtruth_daily.csv', index=False)
    daily.groupby(['scenario_id','method'])[list(CASH_KEYS)].sum().groupby('method').mean().to_csv(target/'mean_cash_components.csv')
    payload = dict(status='complete', created_at=now(), scored_dates=[scored[0],scored[-1]],
                   days=139, n_scenarios=50, summary=summary, paired_comparisons=pairs,
                   groundtruth=dict(profit_usd=oracle, path_count=1, days=139),
                   prior_methods_max_csv_roundtrip_difference_usd=prior_error,
                   max_daily_profit_minus_oracle_bound_usd=float(excess.max()),
                   rolling_completed_days=len(rows), external_api_calls=0,
                   uncertainty='95% Student t mean intervals across 50 complete synthetic forecast trajectories, conditional on one actual history and the saved proposal generator policies; pairwise intervals are not simultaneous family-wise intervals',
                   groundtruth_comparison='One deterministic optimum; method-minus-Groundtruth intervals shift each method’s 50 scenario profits by the same constant, without re-solving or treating Groundtruth as 50 independent paths',
                   original_results_preserved='../summary and all existing daily results')
    jwrite(target/'result_payload.json', payload)
    lines = ['PJM储能＋光伏五方法完整结果',
             '评价期：2025-06-15—2025-10-31，139天；50条相同预测轨迹。',
             '滚动基线：此前7个完整日的联合误差形成7个等权内部情景；共同模型及Gurobi设置保持原样。',
             '单位：万美元。区间为累计利润均值的95% Student t置信区间，不是利润分位数。', '']
    for r in summary:
        ci = '单条共同真值路径，无自身抽样区间' if r['method']=='groundtruth' else f"[{r['ci95_low_usd']/1e4:.2f}, {r['ci95_high_usd']/1e4:.2f}]"
        lines.append(f"{NAMES[r['method']]}：{r['mean_usd']/1e4:.2f}，{ci}")
    lines.extend(['', '配对差：前者减后者；均值及95%区间，单位万美元。'])
    for r in pairs:
        lines.append(f"{NAMES[r['method_a']]}－{NAMES[r['method_b']]}：{r['mean_usd']/1e4:.2f} [{r['ci95_low_usd']/1e4:.2f}, {r['ci95_high_usd']/1e4:.2f}]；正差{r['positive_scenarios']}/50")
    lines += ['', 'Groundtruth只求过一条共同最优路径。与它的差额区间仅来自预测驱动方法的50条结果差异。',
              '所有区间条件于共同真实历史、这50条合成轨迹和本次保存策略；不涵盖重新生成proposal generator策略或更换市场历史的变动，也未做多重比较同时覆盖校正。',
              '原两自适应、固定和Groundtruth结果及原summary目录保持不变。',
              '算例来源：NYISO的PJM接口价格＋气象估算光伏；采用已确认的简化日内两结算时序。']
    (target/'五方法结果汇总.txt').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines[:10]))


if __name__ == '__main__':
    main()
