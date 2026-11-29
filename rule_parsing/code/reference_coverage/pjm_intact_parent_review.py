"""Whole-record M10/M12 review; imported by pjm_intact_annotations.py.

The old atom signatures retrieve candidates only. No generated record or human
label is changed, and a whole record belongs to exactly one output group.
"""

def apply(ns):
    C, G, S = ns['C'], ns['GROUP'], ns['S']
    ack, split, revise, merge = (ns[x] for x in ('ack', 'split', 'revise', 'merge'))
    owned = [k for k, v in C.items() if any(
        u.startswith(('pjm_m10_clean::', 'pjm_m12_clean::')) for u in v['units'])]
    assert len(owned) == 309
    ack(' '.join(owned), '已逐条比较原始描述与原文规则范围；歧义处核对计算说明和公式。同一主要规定的参数展开、条件说明和写法差异不另增组。')

    def uid(short):
        doc, item = short.split('|')
        doc = {'10': 'pjm_m10_clean', '12': 'pjm_m12_clean',
               '11a': 'pjm_m11_clean_part1', '11b': 'pjm_m11_clean_part2',
               '15a': 'pjm_m15_clean_part1', '15b': 'pjm_m15_clean_part2'}[doc]
        matches = [u for u in S if u.startswith(doc + '::' + item + '.')
                   and any(i['round'] == 3 for i in S[u]['instances'])]
        assert len(matches) == 1, (short, matches)
        return matches[0]

    def locate(u):
        matches = [k for k, v in G.items() if u in v['units']]
        assert len(matches) == 1, (u, matches)
        return matches[0]

    def move(shorts, label, summary, reason):
        us = [uid(x) for x in shorts.split()]
        keys = {locate(u) for u in us}
        assert len(keys) == 1, (shorts, keys)
        base = keys.pop()
        if set(us) == set(G[base]['units']):
            revise(base, summary, reason)
            return base
        split(base, label, us, summary, reason)
        return base + '_' + label

    def join(keys, summary, reason):
        if isinstance(keys, str): keys = keys.split()
        keys = list(dict.fromkeys(keys))
        if len(keys) == 1: revise(keys[0], summary, reason)
        else: merge(keys, summary, reason)
        return keys[0]

    # Old state-transition and segment tags included different whole scopes.
    move('12|claude.I16', 'start_stop_exclusion', '启动与停机事件互斥。', '仅启停互斥，不包含相邻开机状态差恒等式。')
    move('15b|kimi.E6', 'startup_definition', '启动事件由相邻开机状态变化确定。', '仅启动定义，未同时给出完整启停状态恒等式。')
    move('10|seed.I10', 'event_gates', '启动仅允许前期停机，停机仅允许前期开机。', '两项事件可行性门控不等于相邻状态差等式。')
    move('11a|claude.I14', 'offered_segments', '增量报价分段总量等于经济最大与最小出力之差。', '报价总量定义不同于日前出清分段总量。')
    move('15a|claude.I3', 'actual_segments', '实际出力等于在线经济最小出力加增量分段出力。', '实际出力分解与日前出清量分解的对象不同。')
    revise('C0139', '日前出清总量等于各报价分段出清量之和。')
    move('11b|grok.O6 11a|qwen.O7', 'four_costs', '总发电成本包括可变、空载、启动及停机成本。', '计算说明和公式均另含停机成本；其余候选只有前三项。')
    revise('C0150', '总发电成本包括可变、空载及启动成本。')

    # Keep the intact quantity being constrained, without splitting its formula.
    move('11a|claude.I6', 'combined_min', '描述要求能量、调频及备用承诺合计达到在线经济最小值。', '原始描述列出多产品，公式只写能量；保留原始人工yes，按整条较宽描述单列，不代为修订原文。')
    move('11a|seed.I8', 'self_schedule', '自调度能量非负且不超过最大出力。', '对象是自调度量，并非实际出力上下界。')
    move('15a|kimi.I2', 'offer_bounds', '报价MW位于经济最小及最大值之间。', '对象是报价分段量，并非实际出力。')
    join('C0108 C0109', '在线实际出力须满足适用最小与最大出力，离线为零。', '可用最大值扣除检修量、紧急限值及一般技术限值均是同一出力范围的参数/条件说明。')
    move('10|deepseek.I19', 'da_upper', '日前市场报价/出清量不超过扣除故障减额的能力。', '原始公式约束日前出清量，不是实际运行出力。')
    move('10|deepseek.I20', 'full_outage_zero', '完全停机检修期间实际能量输出为零。', '整条只有完全停机与输出的排斥条件。')
    join('C0143 C0121', '实际出力不超过适用物理/经济可用最大值，并按在线及检修状态调整。', '非负域、离线零出力及检修可用上限是同一出力上界的域和状态说明，不逐项细分。')
    move('15a|gemini.I1', 'energy_reg_sr_domain', '能量、调频及同步备用数量须非负。', '描述只包含同步备用，未覆盖其他独立备用产品；不同产品域不因相同非负符号而合并。')

    # Nondecreasing bids versus the additional no-load adjustment procedure.
    move('15a|claude.I11', 'heat_convexity', '热耗率为正且总热输入成本曲线凸。', '独立物理热耗定义，不是报价价格单调性。')
    move('15b|claude.E38 15b|grok.E12 15b|deepseek.E15 15b|seed.E16', 'noload_adjustment',
         '成本报价须单调，并调整空载成本使起始报价段满足单调性条件。',
         '整条除单调性外另给空载调整程序；1美元细节属于同一程序，不再细分。')

    # Definition of capability is not an offer-sum constraint.
    kcap = move('10|kimi.I11', 'offered_sum', '能量、备用、调频报价合计不超过扣减检修后的能力。', '旧标签只列可用能力定义，原式实际约束多产品报价合计。')
    revise('C0245', '可用能力等于eDART可报告容量扣除检修及物理减额。')
    move('10|deepseek.O12', 'reporting_cost', '未按检修报告程序执行产生的条件性成本。', '报告程序违规成本与未满足启动/调度要求导致强迫停机成本的触发机制不同。')
    move('10|grok.I5', 'as_eligibility', '辅助服务须满足在线/离线资格并限于未检修可用能力。', '另有备用产品资格，整条不等同于一般检修期间报价禁止规定。')
    move('10|claude.I20', 'reduction_lower', '普通检修MW减额非负，负Ambient Air票除外。', '非负域与减额不超过可报告容量的上界是两个独立单边约束。')
    revise('C0328', '检修MW减额不得超过可报告容量。')

    # Conditional detail within one original procedure is not an extra record.
    join('C0254 C0255', '共同模式故障风险须口头及eDART报告，并按是否减出力选用信息票或减额票。', '信息票零减额及实际减额是同一报告规定的条件说明。')
    join('C0290 C0296', '非高峰月份通知时间可反映真实物理准备时间，召唤后仍须在通知加启动时间与6天的较小者内响应。', 'GPT I11未另列新的未达目标规则，旧候选额外标签不改变相同整条范围。')
    join('C0291 C0292', '新资源须向PJM提交规定的报价资料。', '列举启动和空载费属于所需报价资料的内容详略。')
    join('C0301 C0302', '计划或维护检修须取得PJM批准，PJM按可靠性审查。', '可靠性是同一批准流程的裁量条件。')
    join('C0308 C0252 C0309', '资源不能达到eDART可报告能力时须报告完整或部分停机，包括离线期间。', '可报告能力的分资源定义及豁免条件是同一报告要求的输入/适用条件说明。')

    # Full score calculation: normalized errors and latency expand parameters.
    join('C0378 C0379 C0380 C0381', '调频时段性能分数为1减平均绝对归一化误差。', '归一化分母、10秒延迟及无分配量时不计分是同一评分计算的参数/适用条件；没有拆出新记录。')
    join('C0401 C0402', '一次调频响应性能平均至少达到50%，按规定事件样本窗口评价。', '事件数、季度/12个月窗口及期望响应展开属于同一合格判据。')
    join('C0374 C0375 C0450', '具有至少15分钟连续数据时计算性能分数，否则采用历史分数。', '正常分支、缺失分支及部分时段分配均为同一缺失数据处理规则。')
    join('C0387 C0388', '所有权及信号路径变化后须完成一次PJM调频复测。', '过渡资格限制和复测后分数初始化是该复测程序的后果说明。')
    join('C0448 C0433', '既有资源控制系统/信号路径变化按与PJM约定进行复测。', '复测后分数初始化为同一复测流程的后果说明。')
    join('C0369 C0426 C0427', '被取消调频资格后须通过一次认证测试，并重置历史评分。', '阈值、重新加权历史分数和不沿用旧区间为同一重新认证流程的条件/结果说明。')
    join('C0346 C0347', '初始调频资格须连续两次合格测试，提高能力须一次PJM合格测试。', '测试实施方与先后顺序是该组合认证规定的实施细节。')
    join('C0715 C0443', '初始调频认证须完成连续两次至少75分的规定测试。', '自测后PJM测试或两次PJM测试的路径是同一初始认证规定的实施说明。')
    join('C0413 C0352', '受约束运行中按调度率、资源报价及转移因子计算最小重调度成本。', '未提供报价时使用零，是同一目标函数的输入默认值。')
    join('C0419 C0437', '调频历史评分低于40%会失去资格，自行退出使剩余承诺时段评分为零。', '收入机会影响是两项同样处罚后果的说明，并非独立付费公式。')
    move('12|seed.E27', 'dynamic_cp', '动态计划资源不得报价调频、事故备用或容量履约产品。', '原始描述和公式含独立容量履约产品，而其他同组记录含二次备用；保留原始yes但区分整条产品范围。')
    revise('C0405', '性能评分采用按资源比例分配调频信号，显式提供其他分配时例外。', '原始描述和公式未写无分配时发送零信号；移除旧候选的额外标签，不改变生成记录。')
    move('12|gpt.I11', 'deliverable_event', '备用事件加载量不超过承诺且可交付的备用或请求比例对应数量。', '整条是加载量可行性上限，不是事件召唤与持续加载操作指令。')

    # Product scope and direction are kept distinct.
    move('10|qwen.E3', 'up_and_down', '机组须满足最小连续开机及最小连续停机时间。', '正文和公式均包含开机与停机两个时长，不是仅最小开机时间。')
    knsr = move('10|claude.I13', 'offline_only', '非同步备用只能由未同步资源提供。', '没有10分钟响应要求，保留原始整条范围。')
    move('10|gpt.E36', 'sr_hierarchy', '同步备用产品可满足同步、一次及30分钟备用服务。', '仅同步备用这一产品的服务对应关系。')
    move('10|gpt.E37', 'nsr_hierarchy', '非同步备用产品可满足一次及30分钟备用服务。', '仅非同步备用这一产品的服务对应关系。')
    move('11a|claude.I11 11a|kimi.E14', 'ramp_up', '相邻时段出力增加不得超过上爬坡能力。', '仅向上方向。')
    move('11a|claude.I12 11a|kimi.E15', 'ramp_down', '相邻时段出力减少不得超过下爬坡能力。', '仅向下方向。')
    move('11a|grok.I3', 'ramp_atm', '出力须满足上下爬坡及基于前次指令/状态估计的ATM可达范围。', '除爬坡外另有ATM指令计算机制。')
    move('11b|grok.I3', 'ramp_reserves', '能量调度、备用交付及能力计算均须满足适用爬坡与响应时间。', '范围显式包括独立备用产品交付。')
    move('12|gpt.E5 12|qwen.E4', 'reg_submitted_ramp', '提供调频须遵守向PJM申报的调频爬坡速率。', '调频控制响应速率与一般能量相邻出力限制的适用服务不同。')
    join('C0329 C0333', '调频资源须依申报爬坡能力在5分钟内达到分配容量。', '申报速率与5分钟可达容量是同一容量响应规定的计算说明。')
    move('12|claude.I4', 'reg_offer_domain', '提交调频报价量须非负。', '报价量与分配量、总能力是不同变量。')
    move('12|deepseek.I3', 'reg_total_domain', '总调频能力TReg须非负。', '总能力与分配量/报价量是不同变量。')
    revise('C0757', '已分配/出清调频量AReg须非负。')
    move('11a|claude.I16 12|claude.I13', 'historic_score_domain', '历史滚动调频评分须位于0和1之间。', '历史评分与单时段评分是独立输出指标。')

    # Separate a deviation definition from a settlement amount formula.
    move('10|claude.I17', 'rt_deviation_definition', '实时偏差量等于实际出力减日前计划，可正可负。', '单独定义偏差量，没有实时价格乘偏差的结算计算。')
    move('10|deepseek.O2 10|qwen.O2 10|seed.O2 12|gemini.O1 12|gpt.O1',
         'rt_full_output', '以实际/出清实时能量全量乘实时价格计算收入。',
         '完整计算说明和公式未减去日前计划；单条全量金额与偏差结算金额不相等，不能以全套结算分解的等价性合并。')
    move('12|kimi.O2', 'rt_alternative_basis', '实时收入可用实际能量或相对日前计划偏差表示。',
         '原始说明显式保留两种数量口径；不替作者选择其中一个以强行归并。')
    revise('C0845', '实时价格乘实际出力相对日前计划的偏差，形成平衡结算收入或费用。')
    move('12|deepseek.O1', 'reg_and_bilateral', '调频收入包含市场分配容量收入和双边调频交易收入。',
         '计算说明和公式另加独立双边交易收入项，不是仅调频市场容量收入。')

    # Shared headroom: energy+reserve and energy+reserve+regulation differ.
    kres = move('10|claude.I10 10|deepseek.I3 10|deepseek.I4 10|seed.I112 11b|claude.I9 11b|gemini.I2 11b|kimi.I7',
         'energy_reserve', '能量与各备用产品承诺合计不得超过可用能力。', '这些整条未包含独立调频产品。')
    join(['C0870', 'C0246', kcap], '能量、调频与备用承诺合计不得超过可用能力。', '检修减额是可用容量参数展开；不同相加顺序和按能量移项是同一总容量约束。')
    join('C0867 C0864 C0862', '二次备用须在10至30分钟内由在线或离线资源可交付。', '启动/通知与爬坡能力展开均用于确定同一二次备用响应能力；不把参数展开计成独立记录。')

    ns['NOTES'].append({'action': 'review_scope', 'reviewer': 'parent',
        'candidate_groups': owned,
        'rule': '309个含M10/M12候选已逐条比较原始描述；歧义公式/计算说明另查。所有分组保留整条；不依据90%目标调整。'})

