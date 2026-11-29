"""Render the completed fourteen-day result as a concise Chinese text report."""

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

Path = _workspace.WorkspacePath
import json
import pandas as pd
from run_fourteen_day_policy_experiment import OUT


def render():
    result = json.loads((OUT / 'result_payload.json').read_text())
    audit = json.loads((OUT / 'full_period_audit.json').read_text())
    crosscheck = json.loads((OUT / 'final_statistics_crosscheck.json').read_text())
    assert audit['status'] == 'passed' and audit['complete_full_period']
    assert crosscheck['status'] == 'passed'
    names = {'with_attribution': '有归因自适应', 'without_attribution': '无归因自适应',
             'fixed': '固定策略', 'rolling_stochastic': '滚动随机优化'}
    fmt = lambda row: f"{row['mean_profit']/10000:.2f} [{row['ci95_low']/10000:.2f}, {row['ci95_high']/10000:.2f}]"
    lines = [
        '山西售电商14天窗口实验已完成。', '',
        '50条冻结预测轨迹；评价2024-07-21至2025-07-09，共354天。',
        '每次使用6天推理与归因、8天验收，每7天更新一次；51次更新，末次4天。',
        '每场景每分支每次1份新提案，共5100份；无外部模型API调用；原实验结果保留。',
        '实际交易、历史验收和截至推理截止日已知策略的诊断使用Gurobi。', '',
        '统计口径：50条完整轨迹的累计利润均值及双侧95% Student t置信区间，单位万元。',
        '配对差值先在同一场景内相减，再计算区间。利润为原五项结算成本的相反数，不含共同固定零售收入。',
        '四方法利润：', '方法\t均值 [95%置信区间]',
    ]
    for row in result['full_period_summary']:
        lines.append(names[row['method']] + '\t' + fmt(row))
    lines += ['', '配对利润差：', '比较（前者减后者）\t均值 [95%置信区间]\t胜/负场景数']
    for row in result['full_period_paired_comparisons']:
        lines.append(f"{names[row['left']]}－{names[row['right']]}\t{fmt(row)}\t{row['wins']}/{row['losses']}")
    lines += ['', '本次结果：有归因自适应高于无归因和固定策略，但未超过滚动随机优化。',
              '有归因减无归因的配对区间完全大于0；有归因减滚动随机优化的配对区间完全小于0。', '',
              '原7天组同354天历史参照：', '方法\t均值 [95%置信区间]']
    for row in result['historical_reference']['summary']:
        lines.append(names[row['method']] + '\t' + fmt(row))
    lines += ['', '14天组减原7天组（同场景、同354天）：', '方法\t配对均值差 [95%置信区间]']
    for row in result['historical_reference']['paired_differences']:
        lines.append(names[row['method']] + '\t' + fmt(row))
    lines += ['',
        '解释边界：原7天组是历史参照，并未从同一固定初始策略重跑。初始自适应状态、作者生成路径、',
        '可继承状态边界以及窗口内校准样本跨度存在差异，不能把上述下降全部归因于窗口变长。',
        '本次诊断校准使用窗口内此前0—5天，验收使用此前6—13天，部署使用此前7天。',
        '原7天组相应为0—2天、3—6天、7天。第w次14天更新只继承推理截止日已知的w−2次状态。',
        '置信区间是给定同一真实市场历史与合成场景机制下的描述性区间；未涵盖重新生成proposal generator提案的不确定性，',
        '也未单独校正同一分支周次作者处理50场景可能引入的相关性；多组区间未做多重比较校正。', '',
        '验收：8天累计增益>0.01元，且至少6天增益≥−0.01元；失败回退原固定策略。',
    ]
    decisions = _workspace.mapped_call(pd.read_csv, [0], OUT / 'agent_decision_index.csv')
    for branch in ('with_attribution', 'without_attribution'):
        part = decisions[decisions.branch == branch]
        lines.append(f"{names[branch]}：通过{int(part.accepted.sum())}/2550次，回退{int(part.fallback_to_original_fixed.sum())}次。")
    lines += ['',
        '复核：5100次更新、2550份归因报告、70800条评价期日利润记录全量检查通过。',
        '199300次保存的日级Gurobi求解（含700次预热）及约束质量检查通过。',
        '首周和末周共8个冻结案例、300次日级求解重放，目标、结算利润、量、价差异均为0。',
        '四方法全部逐日利润均不超过已有相同约束和相同日期的Groundtruth。',
        'Gurobi与枚举参考并非完全相同：5100次验收中3次判定不同，已逐例保存。',
        '差异涉及近等价最优解的选择；真实结算收益与模型内部情景目标不是同一数值。',
        '枚举仅用于同一冻结策略的求解后核对，没有运行另一套会传播验收差异的自适应实验。', '',
        '主要文件：full_period_profit_summary.csv；full_period_paired_profit_comparisons.csv；',
        'historical_fourteen_day_minus_seven_day.csv；comparison_daily.csv；agent_decision_index.csv；',
        'full_period_audit.json；final_statistics_crosscheck.json；solver_difference_interpretation.json。',
        '复现说明：code/attribution/code/experiments/SHANXI/retailer/shanxi_retailor_50/FOURTEEN_DAY_REPRODUCTION.txt。',
        '保存策略可以重放；不宣称重新调用proposal generator会逐字生成同一策略。',
    ]
    target = OUT / '十四天窗口实验结果.txt'
    target.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return target


if __name__ == '__main__':
    print(render())
