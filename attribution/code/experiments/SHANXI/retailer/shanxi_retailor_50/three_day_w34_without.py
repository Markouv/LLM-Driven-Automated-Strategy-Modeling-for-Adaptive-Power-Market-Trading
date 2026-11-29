"""Kov: explicitly authored week 34 proposals, without attribution."""
import sys

from record_three_day_proposals import record


CASES = {
    1: dict(
        evidence="001负荷四块一致高估；单日实际/预测负荷块均比为0.9404、0.9405、0.9421、0.9441，超额成本1685.74元。继承策略的负荷块比例校准从0.70增至0.80，保持原情景权重及价格校准；只增强当天得到一致支持的负荷方向，不能认定跨日持续。",
        edits=[("np.array([0.70, 0.70, 0.70, 0.70])", "np.array([0.80, 0.80, 0.80, 0.80])")],
    ),
    2: dict(
        evidence="002固定策略补入温和联合校准；单日负荷实际减预测15.485MW，四块负荷比1.0884至1.1073，短缺成本3370.14元；日前价格四块实际减预测均为正23.00至44.16元。以0.45强度校准负荷块比例、0.20强度校准日前块残差，原预测占0.70；运行使用此前7天配对残差，仅一天作者证据不足以确认持久偏差。",
        body="""
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -120.0, 120.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.45 * (lb - 1.0)
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])
""",
    ),
    3: dict(
        evidence="003负荷日均误差掩盖小时波动；单日负荷实际减预测仅-1.949MW但MAE19.602MW，四块残差-4.77、10.97、-1.24、-12.75MW，超额成本84653.32元。原负荷日均及块均项外加入0.10倍已截断小时减块均残差，保留块内变化；不把高超额成本视为校准因果证明，也不外推单日小时形态。",
        edits=[("x[:, :, 0] += 0.05 * lr.mean(axis=1, keepdims=True) + 0.30 * lb", "x[:, :, 0] += 0.05 * lr.mean(axis=1, keepdims=True) + 0.30 * lb + 0.10 * (lr - lb)")],
    ),
    4: dict(
        evidence="004加入较小的中长期价格校准；单日中长期价格四块实际减预测为2.131、1.709、1.857、1.702元，负荷日均误差-0.223MW。继承负荷及日前校准，只新增0.25倍截断至正负6元的中长期价格日均残差，维持原预测0.75权重；仅有一天一致方向，不能认定跨日稳定。",
        edits=[("x[:, :, 0] += 0.25 * lb", "x[:, :, 0] += 0.25 * lb\n    x[:, :, 1] += 0.25 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)")],
    ),
    5: dict(
        evidence="005固定策略加入负荷形态情景；单日负荷MAE19.252MW，实际减预测四块为-13.676、10.312、-1.660、-9.063MW，超额成本45960.99元；日前残差块均正负混合。新增截断至正负40MW的负荷残差，块均强度0.30、块内差0.10，原预测权重0.70，价格沿用输入；小时形态只据当天提出保守修改，不宣称收益或持续性。",
        body="""
lr = np.clip((ha - hf)[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb + 0.10 * (lr - lb)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])
""",
    ),
    6: dict(
        evidence="006为日前误差增加低权重块情景；单日负荷MAE0.531MW而日前价格MAE79.980元，日前四块残差-13.812、25.593、-47.995、-41.009元，价差方向有5小时不一致。保留原中长期价格校准，增加截断至正负160元的日前块均残差乘0.15，沿用原预测0.80权重；方向混合且仅一天，不追踪完整小时噪声。",
        edits=[("x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)", "x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)\n    dr = np.clip((ha - hf)[:, :, 2], -160.0, 160.0)\n    db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] += 0.15 * db")],
    ),
    7: dict(
        evidence="007增强负荷分块项；单日负荷四块实际/预测比0.9405、0.9467、0.9182、0.9299，超额成本14941.71元，日前块残差符号混合。把继承负荷块校准从0.30升至0.40，保留0.50日均项和价格处理，以小幅加强不同六小时段的负荷偏差表达；不把单日块差异解释成多日规律。",
        edits=[("0.50 * (load_day - 1.0) + 0.30 * (load_block - 1.0)", "0.50 * (load_day - 1.0) + 0.40 * (load_block - 1.0)")],
    ),
    8: dict(
        evidence="008增强负荷共同偏差项；单日负荷四块比0.9234、0.9288、0.9181、0.9175，均低于1，超额成本15034.09元。负荷日均比例校准从0.50增至0.60，保留0.35块项、0.60原预测权重和价格校准；块间方向一致支持温和调整，单日不能证明未来仍然高估。",
        edits=[("0.50 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.35 * (lb - 1.0)", "0.60 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.35 * (lb - 1.0)")],
    ),
    9: dict(
        evidence="009略收缩日前块方向修正；单日日前价格MAE116.687元而实际减预测均值-14.995元，四块均值41.721、-75.492、-52.701、26.492元，方向混合；负荷MAE仅1.016MW。将原日前块中位数残差系数0.25降至0.20，保留其形态、其他校准及0.80原预测权重；这是单日高离散下的保守收缩，不声称原校准已造成损失。",
        edits=[("x[:, :, 2] += 0.25 * db", "x[:, :, 2] += 0.20 * db")],
    ),
    10: dict(
        evidence="010温和增强日前共同方向修正；单日日前价格实际减预测均值-36.145元且MAE同为36.145元，四块均值-31.764至-41.443元。继承日前日均校准系数由0.65增至0.75，原预测仍占0.75；负荷处理不改。当天方向一致支持有限加强，但只有一天，不能推断长期稳定。",
        edits=[("x[:, :, 2] += 0.65 * dr.mean(axis=1, keepdims=True)", "x[:, :, 2] += 0.75 * dr.mean(axis=1, keepdims=True)")],
    ),
    11: dict(
        evidence="011增强负荷块内时段差异的表达；单日负荷实际减预测均值-0.418MW但MAE24.830MW，四块均值23.002、-6.583、4.064、-22.155MW，超额成本99295.66元。继承负荷块均系数由0.40升至0.50，保留0.05小时差项、价格处理及0.65原预测权重；仅据当天异号块均作小幅修改，不能证明未来同样形态。",
        edits=[("x[:, :, 0] += 0.40 * lb + 0.05 * (lr - lb)", "x[:, :, 0] += 0.50 * lb + 0.05 * (lr - lb)")],
    ),
    12: dict(
        evidence="012固定策略加入轻量负荷块情景；单日负荷均值误差0.296MW而MAE13.207MW，实际减预测四块9.732、4.543、-10.435、-2.655MW，超额成本31674.76元；价差符号当天无不一致。仅加入截断至正负30MW的负荷块均0.25及块内差0.05，原预测占0.80，保持价格输入；单日平均接近零不代表小时无误差，亦不足以确认时段模式持续。",
        body="""
lr = np.clip((ha - hf)[:, :, 0], -30.0, 30.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb + 0.05 * (lr - lb)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])
""",
    ),
    13: dict(
        evidence="013固定策略加入收缩的日前形态情景；单日负荷MAE0.923MW，日前价格MAE102.114元，四块残差44.903、-52.679、46.949、-107.673元，有6小时价差符号不一致。运行以此前7天日前残差截断至正负180元，块均系数0.15、块内差0.03，原预测占0.80；不硬编码当天方向，单日高噪声不足以全额校准。",
        body="""
dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.15 * db + 0.03 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])
""",
    ),
    14: dict(
        evidence="014固定策略加入温和价格联合校准；单日中长期与日前价格实际减预测分别2.001、26.041元且各自MAE相同，日前四块残差21.946至29.833元，负荷MAE4.662MW。新增中长期日均残差0.35、日前日均0.40加块均0.10，同日配对形成情景，原预测占0.70；不依据一天方向确认长期偏差。",
        body="""
r = ha - hf
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -100.0, 100.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.40 * dr.mean(axis=1, keepdims=True) + 0.10 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])
""",
    ),
    15: dict(
        evidence="015补充负荷块内残差；单日负荷MAE14.530MW，四块均值-6.477、1.146、0.498、0.202MW，后三块均值较小但小时误差不能忽略，超额成本70081.02元。保留原截断、日均和分块系数，在负荷情景增加0.10倍小时减块均项，维持0.75原预测权重；只保留少量小时结构，不把当日成本归因于原块校准。",
        edits=[("x[:, :, 0] += 0.05 * ld + np.repeat(np.array([0.45, 0.20, 0.30, 0.30]), 6)[None, :] * lb", "x[:, :, 0] += 0.05 * ld + np.repeat(np.array([0.45, 0.20, 0.30, 0.30]), 6)[None, :] * lb + 0.10 * (lr - lb)")],
    ),
    16: dict(
        evidence="016小幅增加首尾块日前校准；单日日前残差四块31.617、1.454、7.211、29.743元，首尾块方向和幅度较明确，负荷比四块均高于1。保留原负荷中位数与中长期校准，把日前块系数从全0.04改为0.10、0.04、0.04、0.10；新增幅度有限，只有一天块证据，不能认定持续的首尾时段规律。",
        edits=[("np.array([0.04, 0.04, 0.04, 0.04])", "np.array([0.10, 0.04, 0.04, 0.10])")],
    ),
    17: dict(
        evidence="017增强中长期价格块校准；单日中长期价格实际减预测四块2.243、3.621、2.534、4.646元，均为正而存在块差，负荷MAE0.992MW。中长期日均0.55保持，块项0.15增至0.25，其余继承；仅加强当天支持的分块部分，单日不能证明中长期价格偏差持续。",
        edits=[("0.55 * r[:, :, 1].mean(axis=1, keepdims=True) + 0.15 * ltb", "0.55 * r[:, :, 1].mean(axis=1, keepdims=True) + 0.25 * ltb")],
    ),
    18: dict(
        evidence="018加强有截断的负荷块校准；单日负荷四块实际减预测-24.122、-21.901、-24.103、3.100MW，MAE27.919MW，超额成本118143.19元。继承均值与中位数各半的块残差，把负荷块系数0.35增至0.45，保持日均0.05及原预测0.80权重；保留末块异号，不使用统一向下偏移，单日证据不能保证改善。",
        edits=[("0.05 * lr.mean(axis=1, keepdims=True) + 0.35 * lb", "0.05 * lr.mean(axis=1, keepdims=True) + 0.45 * lb")],
    ),
    19: dict(
        evidence="019略增强中长期价格共同偏差项；单日中长期价格实际减预测均值和MAE均2.660元，四块均值2.591至2.706元，负荷MAE3.753MW。中长期日均残差系数0.60升至0.70，保留负荷、日前处理及0.70原预测权重；只据当天块间一致性作有限调整，不推断多日稳定。",
        edits=[("x[:, :, 1] += 0.60 * tr.mean(axis=1, keepdims=True)", "x[:, :, 1] += 0.70 * tr.mean(axis=1, keepdims=True)")],
    ),
    20: dict(
        evidence="020增强负荷块均表达；单日负荷实际减预测均值-10.295MW，四块-10.046、1.929、-11.961、-21.104MW，超额成本106254.54元。原截断负荷块均系数0.35升至0.45，保留第二块相反方向、价格处理与原预测0.75权重；此为当日块证据支持的小幅校准，不认定高超额成本的唯一成因或未来结果。",
        edits=[("x[:, :, 0] += 0.35 * lb", "x[:, :, 0] += 0.45 * lb")],
    ),
    21: dict(
        evidence="021增强日前价格共同偏差项；单日日前实际减预测均值-28.276元且MAE同值，四块为-29.250、-28.492、-26.799、-28.563元，负荷MAE1.088MW。双负荷扰动情景中的日前日均系数均由0.45升至0.55，保留0.10块项及原权重；当天块间一致支持有限加强，不外推多日一致性。",
        edits=[("0.45 * dr.mean(axis=1, keepdims=True) + 0.10 * db", "0.55 * dr.mean(axis=1, keepdims=True) + 0.10 * db")],
    ),
    22: dict(
        evidence="022把负荷单一日均改为日均与分块混合；单日负荷四块实际减预测3.552、-12.696、-7.401、-0.022MW，日均-4.142MW，超额成本57559.03元。原0.40日均项改为0.20日均加0.25六小时块均，保留正负12MW截断及原价格处理；日前MAE108.095元且块均方向不清，单日不支持扩大价格修正。",
        edits=[("x[:, :, 0] += 0.40 * lr.mean(axis=1, keepdims=True)", "x[:, :, 0] += 0.20 * lr.mean(axis=1, keepdims=True) + 0.25 * np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)")],
    ),
    23: dict(
        evidence="023略增强日前共同方向校准；单日日前实际减预测及MAE均31.178元，四块残差23.001至39.036元；负荷与中长期价格实际减预测分别-3.460MW、-2.828元。继承两段报价模型及负荷、中长期校准，仅把日前日均项0.15增至0.25，块项0.35保留；只据一天同向证据，无法保证后续收益。",
        edits=[("0.15 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.35 * db", "0.25 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.35 * db")],
    ),
    24: dict(
        evidence="024固定策略补入小幅负荷及中长期校准；单日负荷四块比1.0169、1.0222、1.0258、1.0193，短缺成本686.23元且超额成本为0，中长期价格块残差均为正1.308至2.471元。新增0.55倍负荷日均比例修正及0.25倍中长期日均残差，原预测占0.75；日前块残差混合暂保留原预测，单日不足以认定长期方向。",
        body="""
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.55 * (ratio.mean(axis=1, keepdims=True) - 1.0)
x[:, :, 1] += 0.25 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
    25: dict(
        evidence="025固定策略补入共同负荷比例情景；单日负荷四块比1.0180、1.0173、1.0171、1.0171，短缺成本640.24元，中长期价格四块实际减预测1.090至2.636元，价差符号无不一致。以0.50强度修正负荷日均比例，0.30强度修正中长期日均残差，原预测占0.75；日前处理保留，只有一天一致比例不足以断言跨日持续。",
        body="""
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (ratio.mean(axis=1, keepdims=True) - 1.0)
x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
    26: dict(
        evidence="026增加常规情景中长期分块校准；单日中长期价格四块实际减预测1.104、2.269、3.239、0.068元，日均1.670元，负荷MAE1.010MW。常规情景中长期块项由0.15增至0.25，日均0.30保留，沿用原常规、尾部权重及报价网格；末块接近零故保留分块区分，不能从一天确认长期时段规律。",
        edits=[("current[None, :, 1] + 0.30 * td + 0.15 * tb", "current[None, :, 1] + 0.30 * td + 0.25 * tb")],
    ),
    27: dict(
        evidence="027让稳健负荷比例修正更接近观测中心；单日负荷实际减预测均值-13.686MW、MAE13.686MW，四块比0.9204至0.9319，超额成本7922.98元。历史情景和中性情景的负荷中位数比例系数均由0.90增至1.00，保留比例截断、原预测0.20权重及价格项；单日块间一致不代表持续性。",
        edits=[("0.90 * (load_day - 1.0)", "1.00 * (load_day - 1.0)"), ("0.90 * (np.median(load_ratio) - 1.0)", "1.00 * (np.median(load_ratio) - 1.0)")],
    ),
    28: dict(
        evidence="028小幅增强日前日均校准；单日日前价格实际减预测-32.651元，四块为-38.042、-38.072、-32.438、-22.052元，MAE35.676元。继承日前截断与情景权重，仅把日均系数0.35增至0.45；负荷和中长期校准不改。当天四块同向支持温和调整，但一天不能确定长期价格偏差。",
        edits=[("x[:, :, 2] += 0.35 * dr.mean(axis=1, keepdims=True)", "x[:, :, 2] += 0.45 * dr.mean(axis=1, keepdims=True)")],
    ),
    29: dict(
        evidence="029优先增强一致的负荷校准；单日负荷四块比0.9414、0.9409、0.9395、0.9418，超额成本30304.24元；日前MAE123.312元而日均残差-8.001元且四块异号。只把历史情景负荷日中位数比例系数0.50增至0.65，保留两段报价和价格项；单日不足以确认持续偏差，也不能据成本断言校准因果。",
        edits=[("1.0 + 0.50 * (load_day - 1.0)", "1.0 + 0.65 * (load_day - 1.0)")],
    ),
    30: dict(
        evidence="030固定策略加入温和负荷与中长期情景；单日负荷实际减预测四块2.774、3.649、7.216、2.049MW，短缺成本1019.41元；中长期价格四块残差1.125至1.429元。加入截断至正负15MW的负荷块均乘0.35及截断中长期日均乘0.25，原预测占0.75；日前MAE105.889元，只凭一天不扩张其校准。",
        body="""
lr = np.clip((ha - hf)[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -4.0, 4.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb
x[:, :, 1] += 0.25 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
    31: dict(
        evidence="031增强较一致的中长期价格校准；单日中长期价格实际减预测均值-1.667元且MAE1.667元，四块-1.432至-1.994元；日前MAE140.451元且块均异号，负荷MAE0.850MW。只把中长期日均残差系数0.45增至0.55，保留日前中位数处理与原权重；一天不足以确认持续性，未把噪声较大的日前项扩张。",
        edits=[("x[:, :, 1] += 0.45 * tr.mean(axis=1, keepdims=True)", "x[:, :, 1] += 0.55 * tr.mean(axis=1, keepdims=True)")],
    ),
    32: dict(
        evidence="032略加强负荷共同中心校准；单日负荷实际减预测均值2.891MW，MAE3.338MW，四块均值2.500、3.131、2.540、3.391MW。继承负荷日中位数系数0.15增至0.25，块项0.30与小时项0.02保持，沿用价格模型及原预测0.65权重；当天同向块偏差支持有限提高，不能证明跨日持续。",
        edits=[("0.15 * lc + 0.30 * lb + 0.02 * (r[:, :, 0] - lc)", "0.25 * lc + 0.30 * lb + 0.02 * (r[:, :, 0] - lc)")],
    ),
    33: dict(
        evidence="033收缩日前的统一平移项；单日日前残差四块17.301、15.165、-0.040、31.807元，第三块近零，MAE35.399元。保留日前块中心0.70和小时偏离0.01，仅把共同中位数项0.10降至0.05，使已有块差异相对更突出；这是一日异质性下的小幅收缩，不判定原策略过度校准或未来盈利。",
        edits=[("0.10 * da_center + 0.70 * price_center[None, :, 1]", "0.05 * da_center + 0.70 * price_center[None, :, 1]")],
    ),
    34: dict(
        evidence="034温和加强日前共同中心修正；单日日前实际减预测均值-39.100元且MAE同值，四块为-41.734、-34.387、-38.120、-42.161元；负荷MAE26.553MW且块残差混合。仅把日前全历史中位数系数0.60增至0.70，保留负荷稳健结构及原权重；作者证据只有一天，不因当日超额成本推断校准因果。",
        edits=[("current[None, :, 2] + 0.60 * np.median(r[:, :, 2])", "current[None, :, 2] + 0.70 * np.median(r[:, :, 2])")],
    ),
    35: dict(
        evidence="035固定策略增加收缩的负荷与日前块情景；单日负荷四块实际减预测2.198至3.644MW均为正，短缺成本450.60元；日前块残差71.411、51.579、3.761、42.443元但MAE97.742元。加入截断负荷块均0.40和日前块均0.15，同日配对，原预测占0.80；弱化高离散日前信号，不从一天推断稳定偏差。",
        body="""
r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb
x[:, :, 2] += 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])
""",
    ),
    36: dict(
        evidence="036固定策略增加受收缩的联合块情景；单日负荷四块残差24.136、-25.167、12.245、5.734MW，超额成本85598.19元；日前四块115.172、10.986、38.868、-102.636元而中长期四块均负。加入负荷块均0.35和块内差0.05、中长期日均0.30、日前块均0.10，均先截断，原预测占0.75；保留同日配对但只凭一天不全额追踪噪声。",
        body="""
r = ha - hf
lr = np.clip(r[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -220.0, 220.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.10 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
    37: dict(
        evidence="037小幅增强首尾负荷块校准；单日负荷实际减预测四块25.920、13.726、-8.391、-18.871MW，MAE23.568MW，超额成本93125.23元。继承负荷块系数从0.20、0.40、0.40、0.40改成0.30、0.40、0.40、0.45，分别保留首尾相反方向，价格项和原预测0.70权重不改；只用当天块证据，不声称该时段形态持久。",
        edits=[("np.array([0.20, 0.40, 0.40, 0.40])", "np.array([0.30, 0.40, 0.40, 0.45])")],
    ),
    38: dict(
        evidence="038加入低强度日前分块情景；单日日前价格四块实际减预测111.868、25.151、125.721、-4.417元，MAE123.402元且4小时价差符号不一致。保留原负荷、中长期校准，新增截断至正负200元的日前块均乘0.10，原预测0.80权重不变；不用统一日均上移，只有一天且离散很大，修改保持收缩。",
        edits=[("x[:, :, 1] += 0.40 * td", "x[:, :, 1] += 0.40 * td\n    dr = np.clip(r[:, :, 2], -200.0, 200.0)\n    db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] += 0.10 * db")],
    ),
    39: dict(
        evidence="039略增强日前共同偏差校准；单日日前实际减预测均值-12.663元且MAE同值，四块-13.240、-12.750、-10.542、-14.118元，负荷MAE2.882MW。日前日均系数从0.55增至0.65，保留0.10块项、其余校准与0.75原预测权重；仅据一天块间一致方向提出修改，不能认定未来持续。",
        edits=[("0.55 * dr.mean(axis=1, keepdims=True) + 0.10 * db", "0.65 * dr.mean(axis=1, keepdims=True) + 0.10 * db")],
    ),
    40: dict(
        evidence="040固定策略加入分块负荷修正；单日负荷实际减预测四块2.371、3.196、4.317、9.681MW，MAE6.019MW，短缺成本1233.57元；日前块残差正负混合且价差符号无不一致。新增截断至正负20MW的负荷块均乘0.40，原预测占0.75，价格保持输入；保留末块较大误差而不用统一增量，单日不足以确定长期形态。",
        body="""
lr = np.clip((ha - hf)[:, :, 0], -20.0, 20.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
    41: dict(
        evidence="041固定策略加入温和负荷与中长期校准；单日负荷四块实际减预测1.257、1.376、2.624、3.997MW，中长期四块1.283至2.232元均为正；日前MAE71.891元而日均-2.207元，块均异号。新增负荷块均0.30和中长期日均0.35，原预测占0.80；保持价格高离散部分收缩，单日不支持持续方向判断。",
        body="""
lr = np.clip((ha - hf)[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])
""",
    ),
    42: dict(
        evidence="042补充小幅负荷块内残差；单日负荷实际减预测均值-1.186MW而MAE14.294MW，块均-0.196、-5.795、3.438、-2.191MW，超额成本44777.86元。继承负荷块均0.25并加入0.08倍已截断小时减块均项，价格日均校准和0.70原预测权重保持；均值抵消提示保留少量小时变化，不把单日成本当作因果或持续性证据。",
        edits=[("x[:, :, 0] += 0.25 * lb", "x[:, :, 0] += 0.25 * lb + 0.08 * (lr - lb)")],
    ),
    43: dict(
        evidence="043固定策略加入低权重稳健日前情景；单日日前价格MAE118.331元，四块残差-14.476、-19.247、-134.459、34.074元，6小时价差符号不一致；负荷MAE1.107MW。新增截断至正负180元的六小时日前中位数残差乘0.12，原预测占0.85，负荷与中长期输入保持；使用收缩中心表达异质性，单日不足以全额校准。",
        body="""
dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.12 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])
""",
    ),
    44: dict(
        evidence="044略加强中长期稳健中心修正；单日中长期价格实际减预测均值和MAE均1.927元，四块1.720至2.177元；负荷MAE1.565MW、日前MAE5.219元。中长期截断日中位数系数从0.90增至1.00，保留其余结构、端点报价网格及0.60原预测权重；只据当天一致方向进行小幅调整，不能推断跨日稳定。",
        edits=[("x[:, :, 1] += 0.90 * ltc", "x[:, :, 1] += 1.00 * ltc")],
    ),
    45: dict(
        evidence="045在负荷日中心周围补入分块差异；单日负荷四块比0.9195、0.9430、0.9534、0.9403，超额成本23422.41元；日前MAE134.940元而均值1.961元。保留负荷日中位数系数0.55，另加0.15倍块均比例减日中心，原预测占0.70且价格处理不变；仅保留有限块形态，不把一天差异外推成固定规律。",
        edits=[("load_day = np.median(ratio, axis=1, keepdims=True)", "load_day = np.median(ratio, axis=1, keepdims=True)\n    load_block = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)"), ("1.0 + 0.55 * (load_day - 1.0)", "1.0 + 0.55 * (load_day - 1.0) + 0.15 * (load_block - load_day)")],
    ),
    46: dict(
        evidence="046固定策略加入保守负荷形态及日前共同校准；单日负荷四块实际减预测8.652、3.095、9.182、18.802MW，MAE22.777MW，短缺2970.49元且超额44011.09元；日前四块均为负-18.223至-24.580元。新增截断负荷块均0.30与块内差0.05、截断日前日均0.35，原预测占0.75；同时存在短缺与超额，单日不支持全额统一负荷上移。",
        body="""
r = ha - hf
lr = np.clip(r[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -100.0, 100.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb + 0.05 * (lr - lb)
x[:, :, 2] += 0.35 * dr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
    47: dict(
        evidence="047增强负荷分块校准并保留首块异号；单日负荷四块实际减预测5.651、-6.660、-9.828、-5.042MW，超额成本66943.12元，日前MAE150.080元且块均异号。负荷块系数从0.15、0.25、0.25、0.15改为0.20、0.30、0.35、0.25，沿用价格处理与原预测0.75权重；仅对当天负荷形态作有限加强，不宣称时段持续性或收益改善。",
        edits=[("np.array([0.15, 0.25, 0.25, 0.15])", "np.array([0.20, 0.30, 0.35, 0.25])")],
    ),
    48: dict(
        evidence="048略增强一致的中长期偏差校准；单日中长期价格实际减预测均值-1.322元、MAE1.322元，四块-1.340、-1.283、-1.419、-1.245元；日前MAE3.653元。只把中长期截断日均系数0.40增至0.50，保留日前稳健块结构和0.70原预测权重；一天一致方向支持小幅修改，不代表多日稳定。",
        edits=[("x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)", "x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)")],
    ),
    49: dict(
        evidence="049略加强中长期中位数修正；单日中长期实际减预测均值-1.888元、MAE1.900元，四块-2.050、-2.123、-1.401、-1.977元；日前MAE98.819元且块均混合。历史情景中长期日中位数系数0.85增至0.95，后续压力情景沿用修改后输入，保持权重和负荷处理；当天同向不足以保证跨日持续。",
        edits=[("current[None, :, 1] + 0.85 * ltc", "current[None, :, 1] + 0.95 * ltc")],
    ),
    50: dict(
        evidence="050固定策略加入小幅中长期价格情景；单日负荷MAE0.884MW、日前MAE4.528元，中长期实际减预测均值2.391元、MAE2.445元，四块1.883至2.698元均为正。仅新增截断至正负6元的中长期日均残差乘0.50，原预测占0.75，其余预测保持；只据一天同向价格误差，不能认定长期偏差。",
        body="""
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])
""",
    ),
}


if __name__ == "__main__":
    scenario_ids = [int(arg) for arg in sys.argv[1:]] or sorted(CASES)
    for sid in scenario_ids:
        record("without_attribution", 34, sid, source_kind="previous_strategy.py", **CASES[sid])
    print(f"Kov: recorded {len(scenario_ids)} explicit proposals.")
