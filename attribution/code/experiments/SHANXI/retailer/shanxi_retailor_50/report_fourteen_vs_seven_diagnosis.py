"""Report archived-record findings; no trading or model calls."""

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
import numpy as np
import pandas as pd
from diagnose_fourteen_vs_seven_records import BASE, OUT, GROUPS, COSTS, BRANCHES

def main():
    costs=_workspace.mapped_call(pd.read_csv, [0], OUT/'mean_trajectory_costs_cny.csv').set_index(['group','method'])
    records=_workspace.mapped_call(pd.read_csv, [0], OUT/'policy_and_gate_records.csv')
    matched=_workspace.mapped_call(pd.read_csv, [0], OUT/'matched_week_records.csv')
    shared={}
    for p in (GROUPS['seven']/'source_snapshot').glob('*.py'):
        other=GROUPS['fourteen']/'source_snapshot'/p.name
        if other.exists():shared[p.name]=(p.read_bytes()==other.read_bytes())
    findings=dict(mode='archived-record analysis only',shared_source_identical=shared,branches={},example={})
    for branch in BRANCHES:
        x=matched[matched.method==branch];z=records[records.branch==branch]
        loss=(costs.loc[('seven',branch),'profit']-costs.loc[('fourteen',branch),'profit'])/10000
        findings['branches'][branch]=dict(profit_decline_wanyuan=loss,
            cost_increase_wanyuan={k:(costs.loc[('fourteen',branch),k]-costs.loc[('seven',branch),k])/10000 for k in COSTS},
            both_accepted_decline_wanyuan=x[x.accepted_7 & x.accepted_14].profit_drop_cny.sum()/50/10000,
            both_accepted_share=x[x.accepted_7 & x.accepted_14].profit_drop_cny.sum()/x.profit_drop_cny.sum(),
            old_accept_new_fail_decline_wanyuan=x[x.accepted_7 & ~x.accepted_14].profit_drop_cny.sum()/50/10000,
            acceptance_rates=z.groupby('group').accepted.mean().to_dict(),
            matched_weeks_with_lower_14_mean=int((x.groupby('aligned_week').profit_drop_cny.mean()>0).sum()))
    with _workspace.mapped_call(np.load, [0], BASE/'truth.npz') as z:actual=z['actual'];dates=z['dates'].astype(str)
    date='2024-12-01';day=int(np.where(dates==date)[0][0]);examples={}
    for group,week in [('seven',21),('fourteen',20)]:
        path=GROUPS[group]/'with_attribution/001'/f'week_{week:02d}'
        packet=json.loads((path/'agent_input.json').read_text());report=json.loads((path/'attribution_report.json').read_text())
        gate=json.loads((path/'economic_acceptance.json').read_text())
        d=next(v for v in json.loads((path/'decisions.json').read_text()) if v['date']==date)
        q=d['Q_bid'][0];prices=np.asarray(d['P_bid'][0]);load,lt,da=actual[day,0];clear=q/2*(prices>=lt).sum();delta=lt-da
        component=[delta*clear,1.5*max(delta,0)*max(.3*load-q,0),1.2*max(-delta,0)*max(q-1.08*load,0),
            1.1*max(delta,0)*max(.2*load-clear,0),.9*max(-delta,0)*max(clear-.55*load,0)]
        examples[group]=dict(folder=str(path),design_end=packet['proposal_information_end'],
            fixed_reference_contributions_cny=report['monetary_contributions_cny'],
            current_policy_contributions_cny=report['current_policy_diagnostics']['contributions_cny'],
            gate_passed=gate['passed'],validation_gain_cny=gate['cumulative_gain_vs_fixed_cny'],
            deployed_week_profit_cny=float(_workspace.mapped_call(pd.read_csv, [0], path/'realized_daily.csv').profit.sum()),
            hour_zero=dict(date=date,actual_load=load,actual_lt_price=lt,actual_da_price=da,
                quantity=q,bid_prices=prices.tolist(),cleared_quantity=clear,cost_components=dict(zip(COSTS,component)),profit_cny=-sum(component)))
    findings['example']=examples
    (OUT/'diagnosis_findings.json').write_text(json.dumps(findings,ensure_ascii=False,indent=2))
    text='14天与原7天组利润差异诊断（仅分析既有记录）\n\n结论\n两组没有保持“只改变窗口长度”。最突出的非窗口变化是全部策略从量价联合优化变为固定顶价的数量优化。\n14天结果可作为另一套proposal generator策略生成流程的结果，当前不能作为干净的窗口敏感性证据。\n之前仅泛称作者路径和初始状态不同，遗漏了这一可直接核实的决策结构变化，需要修正实验解释。\n\n审计范围\n相同50条场景、2024-07-21至2025-07-09共354天；每组每分支2550次更新。\n读取10200份提案/验收/作者输入，5100份归因报告和70800份已部署日决策。\n内部情景细查使用每场景每周首个部署日，共10200份保存的solver_inputs；其统计不代表每天逐一抽查。\n所有新文件均写入独立诊断目录；没有调用优化器、执行策略、补跑交易或调用外部API，原结果未改。\n\n1. 实际决策结构改变：最有力的机制证据\n原7天：两分支每份提案都调用expected_two_price；同354天中有归因2525次部署量价优化、25次固定回退。\n新14天：两分支全部5100份提案都调用expected_cap；有归因2228次部署顶价数量优化、322次固定回退。\nexpected_cap把两段报价都固定2000；expected_two_price同时选择总量和两段报价。Gurobi只优化调用方交给它的可行域。\n协议本来允许修改两段报价，并未禁止该能力；但新proposal generator提案全部没有利用它。\n新14天有归因全部8496小时/轨迹均为顶价，两段全部成交。原7天平均4829.82小时仅成交一段（56.85%）。\n真实中长期价格95.62—576.80元/MWh，因此2000报价在本数据中总会成交。\n原结算对申报量和成交量分别计费；价差不利时，两个价格可以兼顾申报量下界和较低实际成交量。\n新策略丢失该调节方式，只能通过减量应对不利价差，可能同时增加缺额成本。\n滚动随机优化同样固定顶价，新14天两分支回到接近该基线的利润量级，与这一结构变化一致。\n这不是放宽共同市场约束：原7天和新14天均允许总量0至原预测负荷1.2倍、两段各半、报价0至2000。\n\n2. 已实现利润的精确成本分解，单位万元（正数表示14天成本增加）\n成本项                     有归因       无归因\n价差结算成本增加           971.29       815.21\n缺额成本增加               132.74       101.05\n超额成本增加                44.29        88.43\n负偏差成本变化            -162.86      -204.60\n正偏差成本增加             208.69       364.16\n总成本增加/利润减少       1194.15      1164.25\n有归因缺口中971.29万元体现在价差结算收益减少。该表是会计恒等分解，不是报价、校准、窗口的因果贡献分解。\n无归因也全部收缩为顶价策略并出现相近下降，支持共同流程变化是重点问题，而不是只查归因指标。\n\n3. 从归因报告到代码再到交易的具体案例\n场景001，部署2024-12-01至12-07（14天第20周，7天第21周）。\n14天设计历史截至11月22日：固定参考日前归因240967.72元、负荷55507.83元。\n作者说明强调不追随不稳定偏差，采用日前块均值收缩、80%负荷离散和30%原预测权重；代码最终调用expected_cap。\n其可继承的第18周策略未通过，previous_strategy为fixed；这次虽然重建情景，但没有恢复报价优化。\n7天设计历史截至11月26日：日前归因247300.13元、负荷26674.72元；这些分别是3天、6天总额，不能直接判同强度。\n原7天沿用两段报价代码，调整日前近期中心权重，保留联合尾部与6小时内循环移位情景，调用expected_two_price。\n两者均通过验收：14天8日累计优于固定264394.99元；7天4日累计优于固定380244.89元。\n同一实际部署周利润：14天-663050.00元，7天-456534.71元，相差206515.28元。\n12月1日第1小时：实际负荷177.58，中长期334.50、日前270.25，价差不利。\n7天申报67.40、报价[0,2000]、成交33.70，小时利润-2293.59元；\n14天申报51.86、报价[2000,2000]、成交51.86，小时利润-3468.17元。\n该小时14天申报更少却成交更多，且新增缺额成本。说明“更保守地减量”并不等于结算损失更小。\n\n4. 校准与内部情景并未保持相同\n校准阶段              原7天                  新14天\n归因诊断              窗口内此前0—2天        窗口内此前0—5天\n历史验收              窗口内此前3—6天        窗口内此前6—13天\n实际部署              此前7天                此前7天\n因此配置中的calibration_days=7仅准确描述部署；验收并非固定7天滚动校准。\n长窗口后段验收会使用8—13天误差，部署重新用7天；短窗口原来是3—6天到7天。\n这会改变均值、分散度、情景数及按样本数定义的权重，属于随窗口一起变化的机制。\n\n对已接受策略每周首个部署日（此时两组校准输入都为相同此前7天）检查：\n有归因内部情景数中位数：原7天42个，新14天8个；这些是内部优化样本，不能与50条外部评价轨迹混淆。\n原7天2369/2550份有归因提案使用np.roll局部联合残差移位；新14天0/2550份使用该构造。\n新14天1571/2228份已接受案例含原始预测点的正权重，该权重总体中位数20%；原7天0/2525。\n内部日前离散/同小时历史残差离散的中位比：原7天1.040，新14天0.795；负荷相应1.134与0.838。\n这说明在相同7天部署校准历史下，新策略仍系统性收缩不确定性，差异来自策略代码，不是历史样本数。\n原7天检查的已接受部署输入无负价格；新14天有归因1236/2228例、无归因1169/2152例含负价格内部情景。\n新案例只截断负荷，未统一执行原7天常见的np.maximum(x,0)。真实数据本段价格不低于0。\n不能据此宣布负价一定非法或断言其利润影响，但价格支撑范围确实改变，必须在窗口对照中统一或单独说明。\n收缩、局部样本扩充、价格截断会共同改变价差方向概率和最优申报；不补做受控计算时，不能分出各自净利润贡献。\n\n5. 验收与回退增加，但不是全部下降的解释\n有归因通过率：原7天2525/2550=99.02%；新14天2228/2550=87.37%。\n无归因通过率：原7天2455/2550=96.27%；新14天2152/2550=84.39%。\n两组共同通过的2218个有归因场景周，合计对应每轨迹1028.77万元下降，占总缺口86.15%。\n旧通过、新失败的307个场景周对应167.32万元下降；旧失败、新通过的10个场景周抵消1.94万元；双方失败15例相同。\n这些是既有记录按验收状态的分组账目，不是替换验收后可恢复的反事实利润。\n有归因322次失败中，266次累计仍有收益、仅因不劣天数不足失败；3次仅总收益失败，53次两项都失败。\n对同一14天提案已保存的最后4个验收日做统计：126例8日失败但最后4日通过，80例8日通过但最后4日失败。\n这表明6/8与3/4是不同筛选器，不能只凭75%相同就认为等价，也不能说8天在任何情况下都更严格。\n该最后4日检查不等于重跑原7天：其候选、信息和校准历史仍是14天版本。\n两组验收都只要求优于固定，没有要求优于滚动随机优化或上一自适应策略。因此通过验收不保证保住原7天的优势。\n\n6. 作者状态与信息时点也变了\n原7天连续作者在相应分支保留上下文，继承上一周实际部署策略；后期有归因分两位作者处理场景。\n新14天每分支每周全新作者上下文，102个上下文，禁止转交上周作者经验，只读准备包。\n新14天前两次从固定开始，以后继承隔一周的策略/提案；原7天在共同评价期起点已经有一周自适应状态。\n新14天首周建立顶价情景策略后，两条间隔一周的继承链持续该结构，全部5100提案都未切回量价联合优化。\n按6+8冻结规则，设计信息截止在部署前第9天；原3+4截止在部署前第5天，最新诊断信息旧了4天。\n8天验收每7天更新会重叠1天，继承隔周状态是该冻结安排下避免提前看到留后验收信息的处理，不能简单改回上一周而忽视时点。\n这属于不同的更新时序和状态继承，需与单纯增加诊断样本数量区分。\n所有51个共同部署周，14天两分支的平均利润均低于7天；排除前两个共同周后，有归因仍少1166.06万元。\n所以并非只是统计期少了首周；但初始状态造成的长期路径影响无法用删除首周统计消除。\n\n7. 已排除/没有证据支持的解释\n两组共同354天的固定、滚动基线逐日利润完全一致；没有日期错位或更换真实市场历史的迹象。\n检查的10200份周首部署输入current和upper逐元素等于同一冻结预测及其1.2倍；没有偷偷改量上限。\n两组共同保存的13份底层源码逐字相同，含结算、报价优化器、归因和预测反馈实现。\n固定参考归因仍为同一monetary_counterfactual_v1，诊断针对输入误差；它不会自动报告固定顶价这一策略结构的机会损失。\n因此“中长期预测误差贡献小”不能推成“报价优化没有价值”。该归因参考模型限制两组原本都有，14天作者的应对不同。\n求解器仍为Gurobi。旧组部署与枚举参考利润相同；新14天有归因冻结策略差异平均仅-192.75元，远小于1194.15万元。\n新组有3次验收判定与枚举不同，原始记录已保存；没有另跑会传播验收差异的枚举实验，不把该检查当完整反事实。\n\n后续建议（本次均未执行）\n首先将现14天结果标注为“策略生成及窗口共同变化的探索实验”，不要据此写14天窗口本身导致38%的利润下降。\n真正比较窗口前，冻结共同的交易决策维度、价格支持范围、校准接口、内部情景构造约定、作者上下文规则及初始状态。\n不必恢复固定候选模板；仍可每案由proposal generator提出一份修改，但要记录任何放弃报价自由度、改变尾部处理等结构变更。\n明确研究“整个推理+验收窗口”还是“仅诊断历史”，明确校准是否固定7天；两组使用同一日历起点和同一初始策略。\n若之后允许补算，优先单独检验报价自由度、再检验校准/内部情景、最后验收时长，而不是一次全部改动追求排名。\n当前静态和账目证据足以识别严重可比性问题，但不足以宣称恢复某一设置就必然找回全部利润。\n\n复核入口\ndiagnosis_findings.json：关键数值、共同源码比较与具体小时案例。\npolicy_and_gate_records.csv：10200次提案、策略结构与验收记录索引。\nmatched_week_records.csv：同场景同部署周的逐项配对。\nmean_trajectory_costs_cny.csv、loss_by_gate_pair.csv：成本及验收分组账目。\nweekly_first_deployment_internal_outcomes.csv、internal_outcome_summary_accepted.csv：内部情景抽查。\nexisting_gate_subperiod_check.json：同一提案既有验收日的分段统计。\n分析源码：code/attribution/code/experiments/SHANXI/retailer/shanxi_retailor_50/diagnose_fourteen_vs_seven_records.py、diagnose_fourteen_calibration_records.py、report_fourteen_vs_seven_diagnosis.py。\n'
    (OUT/'14天与7天利润差异诊断.txt').write_text(text)
    # Small accounting checks only, with no experiment execution.
    for b in BRANCHES:
        x=findings['branches'][b]
        assert abs(sum(x['cost_increase_wanyuan'].values())-x['profit_decline_wanyuan'])<1e-8
    assert all(shared.values()) and len(shared)==13
    print(OUT/'14天与7天利润差异诊断.txt')

if __name__=='__main__':main()
