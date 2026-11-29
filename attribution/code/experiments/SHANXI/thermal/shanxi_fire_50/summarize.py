"""Publish full-period fire results only after independent complete-data audit.

No network, optimizer, proposal generation or scenario selection is performed.
Student t intervals use 50 whole-trajectory totals.  The Groundtruth path is
shared and deterministic conditional on the common truth; it is never treated
as 50 independent observations.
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
from itertools import combinations
Path = _workspace.WorkspacePath

import numpy as np
import pandas as pd
from scipy.stats import t as student_t

from audit import (METHODS, FIELDS, SCORE_DATES, SCENARIOS, WEEKS, AuditResult,
                   run_audit, write_audit)
from io_utils import DATA, OUT, COMPONENTS, read_json, write_json


LABELS = dict(with_attribution='有归因自适应', without_attribution='无归因自适应',
              fixed='固定策略', rolling_stochastic='滚动随机优化', groundtruth='Groundtruth 真实输入')
COMPONENT_LABELS = dict(profit='利润', Pi_DA='日前收入', Pi_RT='实时差额收入',
                        Pi_FR='调频参与收入', Pi_comp='补偿收入', C_gen='发电成本',
                        C_start='启动成本', C_NL_total='空载成本')
PAIRS = (('with_attribution', 'without_attribution'),
         ('with_attribution', 'fixed'),
         ('with_attribution', 'rolling_stochastic'),
         ('without_attribution', 'fixed'),
         ('without_attribution', 'rolling_stochastic'),
         ('fixed', 'rolling_stochastic'))


def interval(values) -> dict:
    """Two-sided 95% confidence interval for a mean of trajectory totals."""
    x = np.asarray(values, dtype=float)
    if x.shape != (50,) or not np.isfinite(x).all():
        raise ValueError('Final confidence intervals require exactly 50 finite, paired trajectory values')
    mean = float(x.mean())
    sd = float(x.std(ddof=1))
    se = sd / np.sqrt(len(x))
    half = float(student_t.ppf(.975, len(x) - 1) * se)
    return dict(n=50, mean_cny=mean, sd_cny=sd, standard_error_cny=se,
                ci95_low_cny=mean - half, ci95_high_cny=mean + half,
                ci95_half_width_cny=half,
                mean_wan_cny=mean / 10000., ci95_low_wan_cny=(mean - half) / 10000.,
                ci95_high_wan_cny=(mean + half) / 10000., ci95_half_width_wan_cny=half / 10000.,
                interval_kind='Student t mean CI, df=49', independent_unit='whole forecast trajectory')


def _period_tables(daily: pd.DataFrame, gt: pd.DataFrame):
    method_rows, component_rows, pair_rows, gt_rows = [], [], [], []
    for kind in ('month', 'week'):
        if kind == 'month':
            groups = daily.assign(period=daily['date'].str[:7])
            gt_groups = gt.assign(period=gt['date'].str[:7])
        else:
            groups = daily.assign(period=daily['week'].map(lambda w: f'week_{int(w):02d}'))
            gt_groups = gt.assign(period=gt['week'].map(lambda w: f'week_{int(w):02d}'))
        for period, frame in groups.groupby('period', sort=True):
            dates = sorted(frame['date'].unique())
            metadata = dict(period_type=kind, period=period, start_date=dates[0], end_date=dates[-1], days=len(dates))
            total = frame.groupby(['method', 'scenario_id'], sort=True)[list(FIELDS)].sum()
            period_gt = gt_groups[gt_groups['period'] == period]
            gt_values = period_gt[list(FIELDS)].sum()
            gt_rows.append(dict(**metadata, independent_true_paths=1,
                                optimality_certified=bool(period_gt['optimality_certified'].all()), **gt_values.to_dict()))
            for method in METHODS:
                selected = total.loc[method].reindex(SCENARIOS)
                method_rows.append(dict(**metadata, method=method, method_cn=LABELS[method], **interval(selected['profit'])))
                for component in COMPONENTS:
                    component_rows.append(dict(**metadata, method=method, component=component,
                                               component_cn=COMPONENT_LABELS[component],
                                               sign_in_profit=1 if component in COMPONENTS[:4] else -1,
                                               **interval(selected[component])))
            pivot = total['profit'].unstack('method').reindex(SCENARIOS)
            for first, second in PAIRS:
                difference = pivot[first] - pivot[second]
                pair_rows.append(dict(**metadata, first_method=first, second_method=second,
                                      difference_definition='first minus second', **interval(difference)))
    return (pd.DataFrame(method_rows), pd.DataFrame(component_rows),
            pd.DataFrame(pair_rows), pd.DataFrame(gt_rows))


def _acceptance_tables(updates: pd.DataFrame):
    rows = []
    for branch, frame in updates.groupby('branch', sort=True):
        rows.append(dict(scope='whole_period', branch=branch, scenario_id='', week='',
                         updates=len(frame), accepted=int(frame['accepted'].sum()),
                         acceptance_rate=float(frame['accepted'].mean()),
                         sum_validation_gain_cny=float(frame['validation_gain_cny'].sum())))
        for week, subset in frame.groupby('week', sort=True):
            rows.append(dict(scope='week', branch=branch, scenario_id='', week=week,
                             updates=len(subset), accepted=int(subset['accepted'].sum()),
                             acceptance_rate=float(subset['accepted'].mean()),
                             sum_validation_gain_cny=float(subset['validation_gain_cny'].sum())))
        for sid, subset in frame.groupby('scenario_id', sort=True):
            rows.append(dict(scope='scenario', branch=branch, scenario_id=sid, week='',
                             updates=len(subset), accepted=int(subset['accepted'].sum()),
                             acceptance_rate=float(subset['accepted'].mean()),
                             sum_validation_gain_cny=float(subset['validation_gain_cny'].sum())))
    return pd.DataFrame(rows)


def publish(result: AuditResult, output_dir: Path) -> dict:
    """Write final statistics only when complete independent audit permits it."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_audit(result, output_dir / 'audit')
    if not result.report.get('final_statistics_allowed', False):
        status = dict(status='progress_only', final_statistics_published=False,
                      observed_scored_records=result.report['observed_scored_records'], expected_scored_records=72200,
                      observed_groundtruth_days=result.report['observed_groundtruth_days'], expected_groundtruth_days=361,
                      completed_updates=result.report['completed_updates'], expected_updates=5200,
                      error_count=result.report['error_count'], warning_count=result.report['warning_count'],
                      reason='Full coverage and a passing independent audit are required before final confidence intervals.')
        write_json(output_dir / 'summary_status.json', status)
        (output_dir / '结果汇总.txt').write_text(
            'Kov 山西火电实验尚未满足最终统计条件。\n'
            f"四方法日记录 {status['observed_scored_records']}/72200；Groundtruth {status['observed_groundtruth_days']}/361；更新 {status['completed_updates']}/5200。\n"
            f"审计错误 {status['error_count']}，提示 {status['warning_count']}。\n"
            '本次只发布进度审计，不生成任何最终利润置信区间或方法排名。\n'
            '完整覆盖与问题明细见 audit/coverage.csv、audit/issues.csv、audit/审计报告.txt。\n'
            '若输出目录存在更早的最终 CSV，本次未更新它们；应以 summary_status.json 为准。\n')
        return status

    daily = pd.DataFrame(result.daily).sort_values(['method', 'scenario_id', 'date']).reset_index(drop=True)
    gt = pd.DataFrame(result.groundtruth).sort_values('date').reset_index(drop=True)
    updates = pd.DataFrame(result.updates).sort_values(['branch', 'scenario_id', 'week']).reset_index(drop=True)
    if len(daily) != 72200 or len(gt) != 361 or len(updates) != 5200:
        raise ValueError('Final table dimensions differ from the audited full experiment')
    totals = daily.groupby(['method', 'scenario_id'], sort=True)[list(FIELDS)].sum().reset_index()
    pivot = totals.pivot(index='scenario_id', columns='method', values='profit').reindex(SCENARIOS)
    if pivot.shape != (50, 4) or pivot.isna().any().any():
        raise ValueError('Paired comparison must align all four methods on the same 50 scenario IDs')
    gt_values = gt[list(FIELDS)].sum()
    gt_profit = float(gt_values['profit'])
    certified = bool(result.report['groundtruth_optimality_certified'])
    author_changes = [read_json(path) for path in sorted(
        (result.run_dir / 'author_configuration_changes').glob('*/change_record.json'))]
    write_json(output_dir / 'author_configuration_changes.json', author_changes)

    methods, components, pairs, gt_gaps = [], [], [], []
    for method in METHODS:
        selected = totals[totals['method'] == method].set_index('scenario_id').reindex(SCENARIOS)
        methods.append(dict(method=method, method_cn=LABELS[method], days_per_trajectory=361, **interval(selected['profit'])))
        for component in COMPONENTS:
            components.append(dict(method=method, method_cn=LABELS[method], component=component,
                                   component_cn=COMPONENT_LABELS[component],
                                   sign_in_profit=1 if component in COMPONENTS[:4] else -1,
                                   **interval(selected[component])))
        gap = pivot[method] - gt_profit
        gt_gaps.append(dict(method=method, method_cn=LABELS[method],
                            difference_definition='method minus one shared Groundtruth path',
                            groundtruth_profit_cny=gt_profit, groundtruth_independent_paths=1,
                            groundtruth_optimality_certified=certified, **interval(gap)))
    for first, second in PAIRS:
        difference = pivot[first] - pivot[second]
        estimate = interval(difference)
        pairs.append(dict(first_method=first, second_method=second,
                          comparison_cn=f'{LABELS[first]} − {LABELS[second]}',
                          primary_comparison=(first, second) == PAIRS[0],
                          difference_definition='first minus second, same scenario ID',
                          positive_scenarios=int((difference > .01).sum()),
                          negative_scenarios=int((difference < -.01).sum()),
                          ties_within_one_cent=int((difference.abs() <= .01).sum()),
                          ci_entirely_above_zero=estimate['ci95_low_cny'] > 0.,
                          ci_entirely_below_zero=estimate['ci95_high_cny'] < 0.,
                          multiplicity='Unadjusted; primary contrast pre-specified, five remaining contrasts descriptive',
                          **estimate))
    method_table = pd.DataFrame(methods)
    pair_table = pd.DataFrame(pairs)
    acceptance = _acceptance_tables(updates)
    period_method, period_component, period_pair, period_gt = _period_tables(daily, gt)
    gt_summary = dict(method='groundtruth', method_cn=LABELS['groundtruth'], days=361,
                      independent_true_paths=1, profit_cny=gt_profit, profit_wan_cny=gt_profit / 10000.,
                      ci_kind='Not applicable: one shared deterministic true-input path',
                      optimality_certified=certified,
                      certified_days=int(gt['optimality_certified'].sum()),
                      solver_objective_bound_cny=float(gt['solver_bound_cny'].sum()) if certified else None,
                      settlement_upper_bound_cny=float(gt['settlement_upper_bound_cny'].sum()) if certified else None,
                      **{k: float(gt_values[k]) for k in COMPONENTS})
    five_rows = []
    for row in methods:
        five_rows.append(dict(method=row['method'], method_cn=row['method_cn'],
                              value_kind='Mean of 50 forecast-trajectory cumulative profits',
                              value_cny=row['mean_cny'], ci95_low_cny=row['ci95_low_cny'], ci95_high_cny=row['ci95_high_cny'],
                              value_wan_cny=row['mean_wan_cny'], ci95_low_wan_cny=row['ci95_low_wan_cny'], ci95_high_wan_cny=row['ci95_high_wan_cny'],
                              independent_forecast_trajectories=50, independent_truth_paths=1,
                              optimality_status='All saved decisions checked; see solver certificates'))
    five_rows.append(dict(method='groundtruth', method_cn=LABELS['groundtruth'],
                          value_kind='One shared true-input path; no sampling CI', value_cny=gt_profit,
                          ci95_low_cny=None, ci95_high_cny=None, value_wan_cny=gt_profit / 10000.,
                          ci95_low_wan_cny=None, ci95_high_wan_cny=None,
                          independent_forecast_trajectories=0, independent_truth_paths=1,
                          optimality_status='Numerically optimal within the common model' if certified else 'Feasible value; optimality not certified for every day'))
    files = {
        'daily_profit_and_components.csv': daily,
        'scenario_totals.csv': totals,
        'method_profit_ci95.csv': method_table,
        'five_method_comparison.csv': pd.DataFrame(five_rows),
        'paired_profit_differences_ci95.csv': pair_table,
        'method_minus_groundtruth_ci95.csv': pd.DataFrame(gt_gaps),
        'component_totals_ci95.csv': pd.DataFrame(components),
        'groundtruth_daily.csv': gt,
        'groundtruth_summary.csv': pd.DataFrame([gt_summary]),
        'period_profit_ci95.csv': period_method,
        'period_components_ci95.csv': period_component,
        'period_paired_differences_ci95.csv': period_pair,
        'groundtruth_periods.csv': period_gt,
        'acceptance_updates.csv': updates,
        'acceptance_summary.csv': acceptance,
    }
    for name, frame in files.items():
        frame.to_csv(output_dir / name, index=False)
    main_difference = pairs[0]
    status = dict(status='complete', final_statistics_published=True,
                  score_start=str(SCORE_DATES[0]), score_end=str(SCORE_DATES[-1]), score_days=361,
                  trajectories=50, methods=4, updates=5200, proposal_barriers=52,
                  primary_comparison='with_attribution minus without_attribution',
                  primary_difference_mean_cny=main_difference['mean_cny'],
                  primary_difference_ci95=[main_difference['ci95_low_cny'], main_difference['ci95_high_cny']],
                  groundtruth_independent_paths=1, groundtruth_optimality_certified=certified,
                  author_configuration_changes=author_changes,
                  output_files=list(files), external_api_calls=0, optimizer_calls=0, author_calls=0)
    write_json(output_dir / 'summary_status.json', status)
    lines = [
        'Kov 山西火电 7 天窗口五方法实验结果',
        f'评价期：{SCORE_DATES[0]}—{SCORE_DATES[-1]}，361 天；预热 7 天；52 次周更新，末周 4 天计入。',
        '50 条外部预测轨迹，四种方法逐场景配对；每场景每周每分支一份提案，共 5,200 份。',
        '前 3 天归因/推理，后 4 天验收；部署每日校准只用此前 7 天；未通过验收回退固定策略。',
        '共同模型和 Gurobi 求解记录、真实出清、七项结算、信息日期、验收规则与完整覆盖已独立核查。',
        '',
        '累计利润，单位万元；四方法为均值 ± 均值的 95% Student t 置信区间半宽：',
    ]
    for row in methods:
        lines.append(f"{row['method_cn']}：{row['mean_wan_cny']:.4f} ± {row['ci95_half_width_wan_cny']:.4f}，95% CI [{row['ci95_low_wan_cny']:.4f}, {row['ci95_high_wan_cny']:.4f}]。")
    lines += [f"Groundtruth：{gt_profit / 10000.:.4f} 万元；共享真实路径一个确定值，不构造抽样置信区间。",
              f"Groundtruth 361 日数值最优证书：{'全部满足' if certified else '未全部满足，仅列可行真实输入收益，不能声称最优上界'}。",
              '', '六组配对累计利润差，单位万元，正值表示前者更高：']
    for row in pairs:
        lines.append(f"{row['comparison_cn']}：{row['mean_wan_cny']:.4f}，95% CI [{row['ci95_low_wan_cny']:.4f}, {row['ci95_high_wan_cny']:.4f}]；正差场景 {row['positive_scenarios']}/50。")
    if main_difference['ci95_low_cny'] > 0.:
        conclusion = '主要比较支持有归因分支的平均累计利润高于无归因分支。'
    elif main_difference['ci95_high_cny'] < 0.:
        conclusion = '主要比较显示有归因分支的平均累计利润低于无归因分支；不能据预期修改结果。'
    else:
        conclusion = '主要比较的区间跨越 0，当前 50 条轨迹不足以支持归因模块带来正的平均利润贡献。'
    lines += ['', conclusion, '', '验收率：']
    for row in acceptance[acceptance['scope'] == 'whole_period'].to_dict('records'):
        lines.append(f"{LABELS[row['branch']]}：{row['accepted']}/{row['updates']} = {100. * row['acceptance_rate']:.2f}%。")
    lines += [
        '', '统计口径与解释：',
        '均值以 50 个完整轨迹累计利润为样本；区间不是利润分位范围，也不是中位数区间。',
        '配对区间先在同一编号场景内求两方法累计利润差，再以 50 个差值计算；不能用两条均值区间是否重叠代替配对检验。',
        '这些区间刻画固定真实历史和既定合成预测机制下的场景间不确定性，不是对真实市场多年收益或未来收益的保证。',
        '有归因减无归因为预先指定的主要比较；其余五组及月/周分解为描述性未作多重比较调整的区间。',
        'Groundtruth 与四方法共享真实输入及共同约束；方法减 Groundtruth 的区间只来自方法的 50 条预测轨迹。',
        '七项组件按原始收入/成本正值汇总，利润等于前四项收入之和减后三项成本之和；实时差额收入可能为负。',
        '固定日初态、零预留量调频收入代理和负荷代理出力均是本实验共同模型约定。',
        '月度、52 周、七项分解、逐场景累计值、验收明细和审计文件均与本报告同时保存。',
        '', f'结果目录：{output_dir.resolve()}',
    ]
    if author_changes:
        lines += ['', '作者配置变化：']
        for change in author_changes:
            lines.append(
                f"用户在第 {change['first_affected_week']} 周提交前调整会话推理强度；"
                '此前已完成结果保留，此后两分支均使用继承当前配置的全新作者上下文。'
                '每案一份提案及经济验收规则不变。具体强度名称未向执行端公开。')
        lines.append('因此全期包含不同作者配置阶段，不能表述为全期作者推理强度完全相同；'
                     '阶段内两分支使用相同配置。阶段间收益还同时受市场日期和策略状态影响。')
    (output_dir / '结果汇总.txt').write_text('\n'.join(lines) + '\n')
    return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', type=Path, default=OUT)
    parser.add_argument('--data-dir', type=Path, default=DATA)
    parser.add_argument('--output-dir', type=Path)
    args = parser.parse_args()
    result = run_audit(args.run_dir, args.data_dir, full=True)
    destination = args.output_dir or args.run_dir / 'summary'
    status = publish(result, destination)
    print(f"Kov，汇总状态={status['status']}；结果目录={destination.resolve()}")
    return 0 if status['final_statistics_published'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
