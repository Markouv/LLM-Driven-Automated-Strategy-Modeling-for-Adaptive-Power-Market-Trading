"""Explicit semantic decisions made while reviewing M10 and M12.

These are annotations, not outputs of a text-similarity classifier.
"""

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

import json
Path = _workspace.WorkspacePath

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
DATA = json.loads((OUT / "records.json").read_text())
RESULT = {"market": "pjm", "reviewed_documents": [],
          "reference_equivalence_groups": [], "matches": [],
          "unresolved": [], "review_notes": []}


def add(doc, ref, units, reason, valid_rounds=None):
    if isinstance(units, str):
        units = [units]
    qualified = [u if "::" in u else doc + "::" + u for u in units]
    model = qualified[0].split("::")[1].split(".")[0]
    assert all(u.split("::")[1].split(".")[0] == model for u in qualified)
    for u in qualified:
        d, uid = u.split("::")
        assert any(item["id"] == uid for item in DATA[d]["units"]), u
    rid = f"R{ref:03d}" if isinstance(ref, int) else ref
    assert any(r["id"] == rid for r in DATA[doc]["references"])
    value = {"reference": doc + "::" + rid, "model": model,
             "alternatives": [qualified], "reason": reason}
    if valid_rounds is not None:
        value["valid_rounds"] = valid_rounds
    RESULT["matches"].append(value)


def singles(doc, ref, units, reason):
    for u in units.split():
        add(doc, ref, u, reason)


def equivalent(doc, refs, reason):
    RESULT["reference_equivalence_groups"].append({
        "members": [doc + f"::R{r:03d}" for r in refs], "reason": reason})


d = "pjm_m10_clean"
equivalent(d, [11, 55], "两条均规定 USN 实际排程触发当运行日报价锁定，公式表达锁定后沿用同一报价。")
equivalent(d, [43, 53], "三条产品到服务的嵌套不等式完全一致，均完整表达 SR/NSR/Secondary 的服务层级。")
equivalent(d, [45, 54], "调频资源必须处于 PJM 计量电气边界内，边界门控公式相同。")
for m, o, restriction in [("claude", "O1", "E24"), ("grok", "O1", "I2"),
                           ("deepseek", "O1", "E26"), ("seed", "O1", "E21")]:
    add(d, 1, [f"{m}.{o}.v3", f"{m}.{restriction}.v3"],
        "日前出清量乘价的收入项，结合获批停运部分不得报价的约束，覆盖参照中的可用性条件。")
add(d, 2, ["claude.O3.v3", "claude.E25.v3", "claude.E30.v3"], "三类备用收入、同步资格及完整产品服务层级共同覆盖复合参照。")
add(d, 2, ["grok.O1.v3", "grok.E43.v3", "grok.E44.v3", "grok.E45.v3"], "收入与三类备用产品资格、服务层级共同表达。")
add(d, 4, ["claude.O9.v3", "claude.E31.v3"], "超过下一运行日的双边交易报告范围与合同价乘量的估值共同表达。")
add(d, 4, ["seed.O5.v3", "seed.E26.v3"], "合同价乘量，并由专门报告规则明确长于下一运行日的合同范围。")
singles(d, 5, "claude.O5.v3 gemini.O6.v3 deepseek.O8.v3 seed.O6.v3", "可变生产成本以实际发电量计取；综合成本项中的相应分项也可完整表达该规则。")
singles(d, 6, "claude.O7.v3 gemini.O4.v3 grok.O2.v3 qwen.O5.v3 qwen.O7.v3 deepseek.O10.v3 kimi.O5.v3 kimi.O7.optimization_objective..v3 seed.O6.v3", "启动费用乘实际启动事件，综合成本中的启动分项亦完整覆盖。")
singles(d, 7, "claude.O6.v3 gemini.O5.v3 grok.O2.v3 qwen.O6.v3 qwen.O7.v3 deepseek.O9.v3 kimi.O6.v3 kimi.O7.optimization_objective..v3 seed.O6.v3", "空载费用按在线状态计取，与增量发电量无关。")
singles(d, 8, "claude.E1.v3 claude.E39.v3 gemini.E1.v3 kimi.E2.v3 seed.E1.v3", "高峰月通知加启动时间不超过六天，超限归强迫停运的条件在生成文字中明确。")
add(d, 8, ["grok.E7.v3", "grok.E8.v3"], "六天时限与超限强迫停运两条共同表达。")
singles(d, 9, "gemini.E6.v3 grok.E5.v3 deepseek.E1.v3 deepseek.I16.explicit_and_implicit_constraints.2.v3", "就绪期限为 min(通知加启动时间, 六天) 减48小时。")
singles(d, 10, "claude.E3.v3 grok.E6.v3", "已就绪并被调用后48小时内上线，失败列强迫停运。")
singles(d, 11, "claude.E23.v3", "相同 USN 排程事件触发运行日报价锁定。")
singles(d, 12, "claude.E20.v3 grok.E12.v3 seed.E16.v3", "不能达到可报告容量的全部或部分停运均须报告，未上线亦在范围内。")
singles(d, 14, "grok.E13.v3", "环境降容识别后即报 Unplanned Ambient Air，并取当日最严格预期限额。")
singles(d, 15, "grok.E14.v3 seed.E17.v3", "超报告容量使用负维修环境工单，且不得与正降容工单同时生效。")
singles(d, 16, "grok.E16.v3", "维修工单覆盖多日降载/回升，首日预计削减与后续定期更新均明确。")
add(d, 16, ["claude.E35.v3", "claude.E36.v3"], "降载首日及动态更新，与恢复满载的定期更新分别由两条表达。")
singles(d, 17, "claude.E38.v3 grok.E17.v3 deepseek.I14.explicit_and_implicit_constraints.1.v3", "外部输电/管道停运须按实际受限期报送，计划维修资格与突发非计划分类均覆盖。")
add(d, 18, ["grok.E18.v3", "grok.E19.v3", "grok.E12.v3"], "共因一分钟多机故障需口头及eDART报告；零削减信息票和实际受限票由通用报告分支补齐。")
singles(d, 19, "grok.E19.v3", "无出力削减的运行信息使用零削减维修工单。")
for m, a, b in [("claude", "E18", "E19"), ("grok", "E22", "E24"),
                 ("deepseek", "E23", "E24"), ("seed", "E18", "E19")]:
    add(d, 20, [f"{m}.{a}.v3", f"{m}.{b}.v3"], "开始与完成工单分别在对应预计开始/实际结束后一小时内办理。")
singles(d, 21, "grok.E23.v3", "活动工单的削减量或预计返回时间发生变化时须更新。")
singles(d, 22, "grok.E25.v3 seed.E20.v3", "未事先批准且已结束的停运不得补录，已完成工单的削减MW不得追溯修改。")
singles(d, 23, "claude.E5.v3 grok.E28.v3 deepseek.E7.v3 kimi.E4.v3 seed.E6.v3 qwen.I4.v3", "计划停运初次申请须至少提前30天，按运行日比较。")
singles(d, 24, "grok.E28.v3", "Forecasted Planned 在开始前30天自动转 Planned。")
singles(d, 25, "claude.E9.v3 grok.E29.v3", "因备用充裕/可靠性撤回计划停运批准，至少提前24小时通知。")
for ref, grok_unit in [(26, "E30"), (33, "E36"), (36, "E40")]:
    singles(d, ref, f"claude.E24.v3 grok.{grok_unit}.v3 grok.I2.v3 deepseek.E26.v3 seed.E21.v3",
            "生成内容明确不得从相应已批准全部或部分停运容量出售能源、服务或履约。")
singles(d, 26, "qwen.E6.v3", "禁止从已批准计划停运容量提交能量或辅助服务报价。")
singles(d, 33, "qwen.E6.v3", "禁止从已批准维修停运容量提交能量或辅助服务报价。")
singles(d, 27, "claude.E10.v3 grok.E31.v3 qwen.I7.v3 seed.E9.v3", "已发生的强迫停运故障须修复后才能转记计划停运。")
singles(d, 28, "claude.E11.v3 claude.E12.v3 grok.E33.v3 qwen.E8.v3 deepseek.E10.v3 kimi.E9.v3 seed.E10.v3", "高峰检修季同一工作首尾相接工单合计不得超过九天。")
singles(d, 32, "claude.E14.v3 claude.I31.v3 grok.E35.v3 kimi.E6.v3 seed.E12.v3 seed.E13.explicit_and_implicit_constraints..v3", "不足三天的维修申请不自动批准，转待评估/人工审核。")
singles(d, 34, "claude.E16.v3 grok.E38.v3 seed.E14.v3", "维修延期须在最近批准结束时点前申请，未提前通知则归非计划/强迫。")
singles(d, 35, "grok.E39.v3", "非计划停运尽快报送，允许暂填未知返回时间，后续更新返回时刻及原因。")
singles(d, 37, "grok.E41.v3", "已排程/自排程机组的工单结束须工作完成且并网。")
singles(d, 38, "grok.E41.v3", "未排程机组工作完成且具备被调用后启动能力即可结束工单。")
singles(d, 40, "claude.E25.v3 gemini.E3.v3 grok.E43.v3 deepseek.E15.v3 kimi.E10.v3 kimi.E10.v2 kimi.I6.v3 seed.E22.v3", "同步备用要求在线电气同步且十分钟内可兑现。")
singles(d, 41, "claude.E28.v3 deepseek.E16.v3", "一级应急备用可由在线或离线十分钟响应资源提供。")
add(d, 41, ["grok.E43.v3", "grok.E44.v3"], "同步/非同步两类产品均十分钟响应并覆盖一级备用。")
singles(d, 42, "claude.E29.v3 deepseek.E17.v3", "三十分钟服务可由在线/离线、三十分钟内响应的资源提供。")
add(d, 42, ["grok.E43.v3", "grok.E44.v3", "grok.E45.v3"], "十分钟产品及10至30分钟产品共同覆盖三十分钟服务的在线/离线资源。")
for ref in [43, 44, 53]:
    singles(d, ref, "claude.E30.v3", "完整三产品/三服务的层级关系及对应容量约束。")
    add(d, ref, ["grok.E43.v3", "grok.E44.v3", "grok.E45.v3"], "三条产品规则合起来表达同步、一级、三十分钟服务的完整包含关系。")
for ref in [45, 54]:
    singles(d, ref, "claude.I24.v3 deepseek.I6.v3 deepseek.I6.v1 seed.E25.v3", "调频资格限于PJM计量电气边界内的资源。")
singles(d, 46, "claude.E32.v3 grok.I2.v3 grok.I8.v3 qwen.I5.v3 deepseek.I8.explicit_and_implicit_constraints..v3 seed.E27.v3", "Markets Gateway 状态须反映全部或部分停运后的实际可用性。")
singles(d, 49, "claude.E24.v3 grok.I2.v3 deepseek.E26.v3 seed.E21.v3", "三类获批停运均不得用不可用部分提交能源或其他服务报价或履约。")
add(d, 50, ["claude.I8.v3", "claude.E21.v3"], "停运类别互斥及负环境工单不能与正削减工单同存，分别表达。")
add(d, 50, ["deepseek.I1.v3", "deepseek.I11.v3"], "类别互斥与正负环境工单不共存共同表达。")
singles(d, 50, "seed.I9.v3", "同一不可用部分的类别互斥和正负环境工单不共存均明确。")
add(d, 51, ["seed.E18.v3", "seed.E19.v3", "seed.I8.v3"], "工单时间先后与开始/结束两项一小时办理期限共同表达。")
add(d, 56, ["claude.E40.v3", "claude.I28.v3", "claude.E4.v3"], "非高峰延长通知须反映物理时间；调用按较小期限响应；错过上线目标归强迫停运。")
RESULT["review_notes"].append("M10 已阅读57条完整GPT参照和全部106组非GPT正确内容版本；本文件先记录本分册内明确完整覆盖。跨分册对应、参数语义和列明歧义尚待最终复核。")
RESULT["unresolved"].extend([
    {"reference": d + "::R009", "model": "gemini", "rounds": [1],
     "reason": "第一轮 T_start 的参数是否已定义为通知加启动的总时长，须按当轮参数核对。"},
    {"reference": d + "::R009", "model": "kimi", "rounds": [1, 2, 3],
     "reason": "文字写 anticipated shortage 之前而公式采用就绪经过时长，需核对参数时间起点。"},
    {"reference": d + "::R011", "model": "qwen", "rounds": [1, 2, 3],
     "reason": "目标写日前排程锁价，参照为USN程序触发；不能仅凭check_reason补齐触发范围。"},
    {"reference": d + "::R048", "model": "all", "rounds": [1, 2, 3],
     "reason": "GPT公式同时累计DA、RT和自安排量，但人工理由按互不重叠物理占用解释；与目标泛称实际出力的约束匹配需统一数量定义。"}
])


add(d, 9, "gemini.E6.v1", "第一轮参数栏将 T_start 明确定义为 submitted notification time plus startup time，故与后续展开写法等价。", [1])
RESULT["unresolved"] = [x for x in RESULT["unresolved"] if not (x["reference"] == d + "::R009" and x["model"] == "gemini")]

d = "pjm_m12_clean"
equivalent(d, [26, 45], "允许调频所需的历史分数至少40%，与低于40%失去资格是同一必要资格条件的逆否表达。")
equivalent(d, [28, 32], "完整40分钟测试期间必须保持同一基础负荷；改变基点使测试无效与有效测试须保持基点等价，公式同为 y_hold=1。")
equivalent(d, [69, 85], "Dynamic Schedule 不具备辅助服务资格；两项均将相应调频及备用分配置零。")
singles(d, 3, "seed.O7.v3", "PJM成员间调频双边合同，以合同单价乘调频量形成收入。")
singles(d, 5, "claude.O10.v3 grok.O2.v3 qwen.O10.v3 deepseek.O7.v3 kimi.O9.optimization_objective..v3", "成本项明确表示调频占用调度范围造成的能源收益/利润机会损失。")
singles(d, 9, "grok.I2.v3", "生成文本和跟踪容差式要求尽实际可能遵循经济基点及调频信号，采用Good Utility Practice。")
singles(d, 11, "claude.E3.v3 claude.E26.v3 grok.E2.v3", "获配调频资源必须能够立即响应控制信号。")
singles(d, 12, "claude.E3.v3 claude.E26.v3 gemini.E5.v3 grok.E2.v3 qwen.E3.v3 deepseek.E4.v3 seed.E9.explicit_and_implicit_constraints.1.v3", "五分钟内达到申报/分配调频能力。")
singles(d, 13, "claude.E3.v3 claude.I3.v3 gemini.E5.v3 grok.E2.v3 qwen.E4.v3 qwen.E7.v3 deepseek.I2.v3 seed.E9.explicit_and_implicit_constraints.1.v3 seed.I2.v3", "按向PJM申报的上下爬坡率响应并限制相邻时段出力变化。")
singles(d, 14, "claude.E1.v3 gemini.E1.v3 grok.E1.v3 deepseek.E1.v3 kimi.E3.v3 seed.E7.v3", "完整调频可调范围至少为获配量的两倍。")
singles(d, 15, "claude.E1.v3 gemini.E1.v3 grok.E1.v3 kimi.E3.v3 seed.E7.v3", "明确要求从设定点对称提供全部获配量，上下方向均留足能力。")
singles(d, 16, "claude.E2.v3 grok.E3.v3 qwen.E1.v3 deepseek.E3.v3 seed.E8.v3", "调频最大值减获配量、最小值加获配量分别给出能量调度上下界。")
add(d, 16, ["gemini.E2.v3", "gemini.E3.v3"], "分开的上、下调度限两条共同表达完整调度范围。")
singles(d, 20, "claude.I26.v3", "生成内容明确未获配资源发送0%资源分配比例。")
singles(d, 23, "claude.I25.v3 grok.E6.v3", "AReg为零时不计算绩效分，区别于记零分。")
singles(d, 24, "claude.E8.v3 grok.E10.v3 seed.E11.explicit_and_implicit_constraints..v3", "调度日志记载服务开始后十分钟才起算绩效。")
singles(d, 25, "claude.E9.v3 grok.E10.v3", "PJM调度员解除分配不影响绩效分，与资源自行退出的处罚区别明确。")
for ref in [26, 45]:
    singles(d, ref, "claude.E5.v3 gemini.E6.v3 grok.E5.v3 deepseek.E7.v3 seed.E2.v3 seed.O14.v3 grok.O3.v3 grok.O3.v2", "历史绩效低于40%丧失报价资格，达到40%是维持资格的必要条件。")
for ref in [27, 28, 32]:
    singles(d, ref, "claude.E11.v3 grok.E8.v3", "连续40分钟测试保持不变MW基点；改变基点不满足有效测试条件。")
for ref in [30, 31]:
    singles(d, ref, "claude.E12.v3 grok.E8.v3", "测试须全程40分钟提供调频并能达到正负完整测试范围。")
singles(d, 33, "claude.E13.v3 grok.E8.v3 deepseek.E24.v3 seed.I11.v3", "PJM主持测试时同群其他资源不得参与调频市场；全群退出规则亦蕴含此条件。")
singles(d, 34, "claude.E13.v3 grok.E8.v3 deepseek.E23.v3", "同一调频机群每小时最多一台资源测试。")
singles(d, 35, "claude.E4.v3 claude.I21.v3 grok.E4.v3 grok.E4.v1 deepseek.E6.v3", "初次认证须两次连续有效测试均达到75%。")
singles(d, 36, "claude.I21.v3", "选用一自测一PJM测试时明确先自测、后PJM测试。")
singles(d, 37, "deepseek.E22.v3 seed.I8.v3", "同一资源每日自测次数至多三次。")
singles(d, 38, "deepseek.E21.v3 seed.I8.v3", "同一资源每日PJM主持测试至多一次。")
singles(d, 40, "deepseek.E24.v3 seed.I11.v3", "PJM主持测试期间被测资源所属整个机群退出调频市场。")
add(d, 41, ["seed.E5.v3", "seed.I7.v3"], "所有权/信号路径改变后，单次PJM复测达75%方能维持资格，并以有效资格控制市场参与。")
singles(d, 43, "grok.E4.v3 grok.E4.v1 seed.E4.v3", "提升已认证容量须一次PJM主持测试达到75%。")
add(d, 44, ["seed.E4.v3", "seed.I11.v3"], "增容测试必须PJM主持，且PJM主持测试期间全机群不可用，联合覆盖。")
singles(d, 46, "seed.E3.explicit_and_implicit_constraints.1.v3", "失格后一次资格测试达到75%重新取得资格。")
add(d, 46, ["claude.E24.v3", "claude.E4.v3"], "失格后需要一次成功资格测试，资格测试成功阈值由认证规则明确为75%。")
singles(d, 47, "grok.E6.v3 seed.E10.v3", "时段信号平均绝对值在公式中明确为样本绝对值的算术平均。")
singles(d, 49, "grok.E6.v3 deepseek.E8.v3 seed.E10.v3", "时段分数为1减非负归一化误差样本的算术平均；本对应只覆盖汇总结构，不据此认定误差定义同参照R048。")
singles(d, 50, "grok.E6.v3 deepseek.E5.v3 seed.E10.v3", "调频绩效允许十秒信号传播延迟。")
for ref in [51, 52, 53]:
    singles(d, ref, "claude.E10.v3", "至少15分钟连续充足数据才使用实测分；不足或部分时段不足时使用历史分。")
singles(d, 54, "claude.E25.v3 grok.I3.v3", "绩效组资格完整列出LOC、10MW跨业主边界、同业主边界、等同报价与并网点等备选条件。")
singles(d, 56, "claude.I19.v3 qwen.I3.v3", "上调辅助服务容量合计受出力余量限制，其中已预留获配调频量；每一备用品种也受剩余空间上限。")
singles(d, 57, "grok.E9.v3 seed.E19.v3", "事件响应立即且不考虑价格地加载指定比例，直至PJM解除。")
singles(d, 58, "grok.E9.v3 grok.E9.v1 seed.E20.v3", "承担同步备用不得妨碍事件后迅速恢复准确调频。")
singles(d, 59, "claude.E16.v3 gemini.E4.v3 grok.E11.v3 deepseek.E13.v3 kimi.E2.v3 seed.E21.v3", "实时经济最小申报值不超过物理最小与CIR两者较大值。")
singles(d, 60, "claude.I23.v3 deepseek.E14.explicit_and_implicit_constraints..v3", "间歇/混合资源经济最小值表示最低可运行MW点。")
singles(d, 61, "deepseek.E15.v3 seed.E22.v3", "仅光伏、风电、电池构成的间歇/混合资源应急最小设零。")
singles(d, 62, "claude.I24.v3 seed.E22.v3", "带非逆变器组件的混合资源应急最小不超过该组件经济最小。")
singles(d, 63, "claude.E18.v3 grok.I5.v3 grok.I5.v2 qwen.E8.v3 seed.E23.v3", "混合资源五分钟内到达调度点，或按其申报爬坡率响应的替代分支。")
singles(d, 64, "claude.E19.v3 grok.I5.v3 grok.I5.v2 seed.E24.v3", "间歇资源十五分钟限发，或按申报爬坡率响应的替代分支。")
add(d, 65, ["grok.I5.v3", "grok.I2.v3"], "混合资源申报发电模式小时，并按资源通用指令跟踪约束运行；模式限制由专条给出。", [3])
singles(d, 66, "gemini.E7.v3 qwen.E9.v3 deepseek.I12.v3", "出力须满足PJM下达的有效MW稳定性限制。")
singles(d, 68, "claude.E31.v3", "伪联络资源采用与PJM内部资源相同的调频资格及评分标准。")
for ref in [69, 85]:
    singles(d, ref, "claude.E32.v3", "动态计划无调频、同步、非同步、二级备用资格。")
for ref in [75]:
    singles(d, ref, "claude.E1.v3 gemini.E1.v3 grok.E1.v3 qwen.I3.v3 deepseek.I10.v3 kimi.E3.v3 seed.E7.v3", "从设定点完整对称升降获配MW，或显式物理headroom/footroom双边不等式。")
singles(d, 77, "claude.I26.v3 qwen.I6.v3", "同群比例分配的份额之和为100%/1。")
singles(d, 80, "claude.I11.v3 grok.E7.v3 grok.E7.v1 seed.E17.v3", "一次调频评估排除核电、离线、无上下裕度、调频获配和调速器停运资源。")
singles(d, 81, "grok.E9.v3 grok.E9.v1 seed.E19.v3", "加载指定比例的可用/已承诺备用量，等式响应亦满足相应加载上界。")
singles(d, 83, "claude.E21.v3 grok.I6.v3 grok.I6.v2", "Markets Gateway未提供机组报价时默认成本/价格报价为零。")
RESULT["unresolved"].extend([
    {"reference": d + "::R048", "model": "all", "rounds": [1, 2, 3], "reason": "参照误差分子为||Resp|-|Signal||，其他生成式通常为|Resp-Signal|；人工yes理由限定同向，但参照生成内容未写同向条件。不得将两式自动等同。"},
    {"reference": d + "::R041", "model": "claude", "rounds": [1, 2, 3], "reason": "新所有者单次成功复测与过渡停报明确，但生成内容未明确复测必须由PJM主持；未按完整覆盖计。"},
    {"reference": d + "::R022", "model": "deepseek", "rounds": [2, 3], "reason": "通信失联按4.3.4执行reassignment procedures，但未明确转给另一所有者及恢复前持续，暂不将概括引用视为完整表达。"}
])
RESULT["reviewed_documents"] = ["pjm_m10_clean", "pjm_m12_clean"]
RESULT["review_notes"].append("M12 已读取85条完整GPT参照和全部103组正确输出版本；只完整覆盖才计数，明确只有部分条件的近似项不计。参照R048的绝对值顺序歧义单列。")

# Market-wide cross-document checks. Compound start-up amortization rules in
# Manual 11 part 1 are deliberately not collapsed into generic start-up costs.
RESULT["reference_equivalence_groups"].extend([
    {"members": ["pjm_m10_clean::R007", "pjm_m11_clean_part2::R014"],
     "reason": "两条均为机组在线时按在线状态计取申报的空载费；均不含快速启动报价摊销等额外条件。"},
    {"members": ["pjm_m10_clean::R043", "pjm_m10_clean::R053", "pjm_m11_clean_part2::R060"],
     "reason": "完整同步/一级/三十分钟服务的三层产品替代矩阵相同，跨手册只计一次。"}
])
add("pjm_m10_clean", 2, ["pjm_m10_clean::claude.O3.v3", "pjm_m10_clean::claude.E25.v3", "pjm_m11_clean_part2::claude.E17.v3"],
    "M10三类备用收入及同步资格，与M11完整替代层级共同覆盖参照中的全部条件。")
add("pjm_m11_clean_part2", 91, "pjm_m10_clean::kimi.I8.v3",
    "10至30分钟的增量备用能力分别按在线/离线及启动和爬坡约束给出，完整覆盖Secondary Reserve响应窗口和资格条件。")
add("pjm_m15_clean_part2", 68, "pjm_m10_clean::grok.I2.v3",
    "获批维修停运时不得出力且在线状态为零，覆盖未来维修不可用时不得安排运行和能量的规则。")
add("pjm_m15_clean_part2", 68, ["pjm_m10_clean::deepseek.I8.explicit_and_implicit_constraints..v3", "pjm_m10_clean::deepseek.I2.v3"],
    "完整停运时必须离线，且出力扣除全部降容后为零，两条联合覆盖运行状态和能量输出。")
add("pjm_m15_clean_part2", 68, ["pjm_m10_clean::seed.I1.v3", "pjm_m10_clean::seed.I2.v3"],
    "完整维修停运与在线互斥，能量出力不超过扣除停运后的容量，两条联合表达不可用时运行状态和能量均为零。")
partial_refs = {
    ("pjm_m10_clean::R011", "qwen"),
    ("pjm_m12_clean::R041", "claude"),
    ("pjm_m12_clean::R022", "deepseek"),
}
RESULT["excluded_partial_matches"] = [x for x in RESULT["unresolved"] if (x["reference"], x["model"]) in partial_refs]
RESULT["unresolved"] = [x for x in RESULT["unresolved"] if (x["reference"], x["model"]) not in partial_refs]
RESULT["review_notes"][0] = "M10的57条完整GPT参照和全部106组非GPT正确内容版本已阅读；跨册对应、参数语义及明确范围差异已复核。"
RESULT["review_notes"].append("已检查M10/M12与其余PJM手册的跨册候选；未把物理最大容量等同于适用的已验证经济/备用/调频限额，未把泛称能量收入等同于明确的节点日前/实时偏差结算，也未把普通启停费用等同于快速启动摊销复合规则。")

if __name__ == "__main__":
    (OUT / "parent_review.json").write_text(json.dumps(RESULT, ensure_ascii=False, indent=2))
    print("Confirmed match alternatives:", len(RESULT["matches"]))
