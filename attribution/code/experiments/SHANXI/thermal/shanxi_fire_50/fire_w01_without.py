"""Kov: 50 individually authored, without-attribution, week-01 proposals.

Only permitted July 7--9 design histories informed these explicit decisions.
No optimizer, economics evaluation, candidate search, external API, or ranking.
Numerical common prefix: e is actual-minus-forecast joint hourly residual;
n is history days; h is the same-hour residual mean; g is its daily mean;
b is the corresponding six-hour-block mean repeated to 24 hours; d contains
each day's 24-hour mean; gain shrinks calibration with short histories.
Each body below specifies its own calibration and optional joint distribution.
"""

from record_proposals import record


COMMON = """
e=ha-hf
n=len(e)
h=e.mean(axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
d=e.mean(axis=1)
gain=n/(n+2.0)
center=current.copy()
"""

LIMIT = (
    " 首周继承源码是未校准的point(params)，本次改变可执行数值策略。"
    "全部依据仅为2024-07-07至2024-07-09本案允许历史；Q为在线交付代理，误差均为实际减预测。"
    "默认历史收缩系数为历史天数除以历史天数加2，三天时为0.6；另有明确覆盖时以本案为准。"
    "若有联合情景，仅围绕校准中心重放同日同小时去均值残差，保留联合结构，未把它们当外部完整未来轨迹。"
    "三天不能证实稳定性、因果归因或利润改善；没有经济试验、归因、未来信息或方法排名保证。"
    "无历史由record包装返回原点预测，边界投影由共同接口负责。"
)


def submit(sid, evidence, body):
    record('without_attribution', 1, sid, evidence + LIMIT, body=COMMON + body)


def main():
    submit(1,
        "Q均误差-0.330 MW、DA为0.382元、RT为9.061元；RT日均7.016/26.810/-6.644方向不完全稳定，六小时均差先-22.294后33.268。"
        "保留接近原点的Q/DA中心，Q仅取全日偏差0.4倍，DA取全日0.15及分块0.10倍；RT取全日0.25及分块0.30倍后共同收缩。"
        "中央情景质量0.45，余量等权重放联合残差，Q/DA/RT幅度0.55/0.70/0.55。RT日际反转使分时校准也需收缩。",
        """
center[:,0]+=gain*0.40*g[0]
center[:,1]+=gain*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.25*g[2]+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.70,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(2,
        "Q三日日均误差均负(-1.009/-0.832/-1.315)，交付比0.995/0.996/0.994；DA三日均低估(8.532/9.935/3.184)，RT三日均差-2.311/-16.112/-0.896。"
        "采用单点联合中心校准：Q取日均交付比的中位数并以0.8倍收缩修正，DA取全日0.9和分块0.15倍，RT只取日均偏差中位数0.6倍。"
        "弱化RT第二日较大负值的支配，避免用其100.805元RMSE直接扩张校准幅度；三日同号仍不足以视为长期偏差。",
        """
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+gain*0.80*(ratio-1.0)
center[:,1]+=gain*(0.90*g[1]+0.15*b[:,1])
center[:,2]+=gain*0.60*np.median(d[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")

    submit(3,
        "Q误差均值-1.481且三日逐步由-1.029降至-1.965；DA均差-1.076较小；RT日均12.659/38.862/-7.237，晚段均差-26.002而前三段均为正。"
        "Q全日偏差0.8倍加分块0.1倍，DA仅全日0.2倍；RT全日0.3倍加分块0.3倍，均按历史长度收缩。"
        "中心质量0.40，联合残差幅度0.65/0.65/0.60；不把三天Q下降外推成趋势，RT留正负两侧的实际联合样本。",
        """
center[:,0]+=gain*(0.80*g[0]+0.10*b[:,0])
center[:,1]+=gain*0.20*g[1]
center[:,2]+=gain*(0.30*g[2]+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")

    submit(4,
        "DA三日日均4.821/13.906/2.932均正，06—17时两块三天也均正；RT日均20.723/5.337/-70.520，第三天明显拉低平均。"
        "Q均差仅0.458，轻调全日0.25倍；DA校准取0.55倍全日及0.35倍分块；RT采用0.4倍日均中位数加0.15倍分块，避免直接照搬末日。"
        "中心质量0.35，联合残差0.5/0.8/0.65；已见DA/RT残差相关约0.32，因此同日联合重放而不独立拼接。相关仅72小时估计。",
        """
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*(0.55*g[1]+0.35*b[:,1])
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.80,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,np.full(n,0.65/n)])
""")

    submit(5,
        "Q日均1.927/2.109/-0.949、RT日均53.104/-26.301/-12.019均有末日或前日反转；DA均差2.256，分块从8.796降到-4.057。"
        "Q用全日0.35倍，DA用全日0.25及分块0.25倍；RT只取全日0.15与分块0.20倍。"
        "中心质量0.50、联合残差幅度0.60/0.75/0.65，保留原预测附近质量；不依据三天正RT平均假设持续低估。",
        """
center[:,0]+=gain*0.35*g[0]
center[:,1]+=gain*(0.25*g[1]+0.25*b[:,1])
center[:,2]+=gain*(0.15*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.75,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(6,
        "DA日均6.072/8.557/2.468均正，但六小时晚段均差19.001明显高于前三段；RT均差仅1.086，日均-25.986/39.800/-10.556。"
        "DA中心取全日0.65倍及晚段更轻的分块修正(四块0.20/0.20/0.20/0.10)，不完全追随晚段尖峰。"
        "Q只校全日0.25倍；RT不校全日，分块0.15倍，中心质量0.40，联合残差0.60/0.80/0.65。三天不足判断晚段偏差能否延续。",
        """
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*(0.65*g[1]+b[:,1]*np.repeat([0.20,0.20,0.20,0.10],6))
center[:,2]+=gain*0.15*b[:,2]
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.80,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")

    submit(7,
        "Q日均均负(-2.762/-0.079/-1.878)。DA 06—11时三天均负(-4.04/-13.75/-19.46)。RT 12—17时三天均负但第二天-175.97明显极端；00—05时三天均正，晚段三天均负。"
        "Q校全日0.65倍；DA全日0.2加分块0.4倍；RT以逐日六小时残差中位数作0.55倍修正，减弱单日极端值。"
        "中心质量0.45、联合残差0.65/0.70/0.45；依然保留被收缩的实际负尾，三天分时同号不是长期保证。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.65*g[0]
center[:,1]+=gain*(0.20*g[1]+0.40*b[:,1])
center[:,2]+=gain*0.55*robust_blocks[:,2]
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.70,0.45])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(8,
        "RT日均-33.846/-50.938/-13.658均负，06—11时各日-63.69/-52.50/-39.83一致；其余块方向较混合。DA日均-11.209/-0.178/1.547，Q均差-0.454。"
        "Q取全日0.45倍，DA仅全日0.20倍；RT全日0.60倍加分块权重0.15/0.40/0.10/0.10，突出证据较一致的上午高估。"
        "中心质量0.50，联合残差0.50/0.70/0.50；RT标准差141.357远大于均差，故不全量修正或据此断言收益。",
        """
center[:,0]+=gain*0.45*g[0]
center[:,1]+=gain*0.20*g[1]
center[:,2]+=gain*(0.60*g[2]+b[:,2]*np.repeat([0.15,0.40,0.10,0.10],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.50])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(9,
        "全日Q/DA/RT均差0.646/-0.792/-3.055，日均DA与RT均反号；RT六小时均差-41.752/-13.906/-15.134/58.574提示全日抵消。"
        "Q只校全日0.25倍、DA只校分块0.15倍；RT保留分块0.35倍并仅加全日0.10倍。"
        "中心质量0.40，联合残差0.55/0.80/0.60。分时差异只由三天支持，收缩而不把晚段正偏差当确定价差。",
        """
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*0.15*b[:,1]
center[:,2]+=gain*(0.10*g[2]+0.35*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.80,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")

    submit(10,
        "Q三日日均2.633/0.507/1.017均正、交付比1.016/1.003/1.007；DA日均-11.377/-0.015/18.719跨零，RT7.150/-10.473/36.898。"
        "Q使用日均交付比中位数的0.75倍收缩乘法校准；DA仅0.15倍全日，RT0.35倍全日加0.20倍分块。"
        "以单点执行较温和中心修改，不从三天85.774元RT RMSE另估尾部分布；Q同号是主要校准依据，价格中心仍可能反转。",
        """
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+gain*0.75*(ratio-1.0)
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.35*g[2]+0.20*b[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")


    submit(11,
        "Q均差-0.319、DA-1.341接近零；RT三日日均-0.985/-39.391/3.124，整体-12.417主要受第二天影响，上午分块均差-34.834。"
        "Q全日0.20倍，DA全日0.15加分块0.15倍；RT以日均中位数0.25倍加分块0.25倍作中心修正。"
        "中心质量0.50、联合残差0.50/0.75/0.60，防止把单日RT低价直接当永久水平，同时保留小时波动对共同模型的影响。",
        """
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.15*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(12,
        "Q/DA/RT全日均差0.161/0.921/-2.733；Q六小时均差1.567/-2.708/2.400/-0.616相互抵消，RT日均15.287/-23.795/0.308缺少稳定符号。"
        "中心仅作Q全日0.10、DA全日0.10、RT分块0.20倍收缩修改，避免把Q分块波动直接变成固定负荷形状。"
        "中央质量0.50，剩余联合残差幅度0.65/0.80/0.65，意图让DA出清及RT价差在有限联合不确定性下优化。三天不能确认这些残差分布稳定。",
        """
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*0.10*g[1]
center[:,2]+=gain*0.20*b[:,2]
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.80,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(13,
        "DA均差0.032掩盖49.172的RMSE；00—05时DA三日19.61/15.95/5.40均正，12—17时有-44.06单日值。Q/DA残差相关约0.45，Q下午均差-5.366。"
        "Q取全日0.20加分块0.20倍；DA采用逐日分块中位数，四块系数0.60/0.20/0.20/0.25；RT仅取日均中位数0.20倍。"
        "中心质量0.35、联合残差0.75/0.75/0.50，保留Q与DA的观察配对；相关和分块稳定性仅据三天，不能据大RMSE全额校准。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*(0.20*g[0]+0.20*b[:,0])
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.60,0.20,0.20,0.25],6)
center[:,2]+=gain*0.20*np.median(d[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.75,0.75,0.50])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,np.full(n,0.65/n)])
""")

    submit(14,
        "DA日均4.156/-2.339/-9.460、RT23.887/-13.160/-34.462均由正转负；Q-0.900/1.584/-1.829无同向趋势。"
        "使用每天向前0.85的温和年龄衰减，重算小时、分块及全日均差，不作线性趋势外推。Q全日0.25倍；DA全日0.50加分块0.15倍；RT全日0.35加分块0.20倍。"
        "中心质量0.40，余量按相同年龄权重重放去加权均值联合残差，幅度0.55/0.75/0.60。三个日均下降也可能只是噪声。",
        """
w=0.85**np.arange(n-1,-1,-1)
w=w/w.sum()
h=np.sum(e*w[:,None,None],axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*(0.50*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.35*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.75,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,0.60*w])
""")

    submit(15,
        "DA三日日均-0.765/-2.313/-0.274同负但幅度很小；Q日均0.989/-1.761/1.833、RT-33.073/18.317/6.393均反号。"
        "选择温和单点校准：DA全日0.65倍，Q全日0.10倍，RT全日0.10加分块0.10倍，均受历史长度收缩。"
        "该案不凭三天将RT约102.237的RMSE拟合成尾部目标；DA同号仅支持小幅修正而非大幅移动报价中心。",
        """
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*0.65*g[1]
center[:,2]+=gain*(0.10*g[2]+0.10*b[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")

    submit(16,
        "RT日均51.045/-31.662/-49.720，夜间末块三日-13.84/-99.72/-17.18均负，首块后两日也明显负；DA均差-1.271、Q-0.524。"
        "RT中心取日均中位数0.40倍及逐日六小时块中位数0.25倍，Q取全日0.35倍，DA取全日0.15倍。"
        "中央质量0.35，联合残差0.50/0.80/0.60。用中位数缩小163.83等单块正尖峰对校准的影响，但仍保留其缩放后的联合情景，三日反转未被解释成因果。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.35*g[0]
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.25*robust_blocks[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.80,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,np.full(n,0.65/n)])
""")

    submit(17,
        "Q三日1.087/0.891/0.267均正，DA0.265/10.696/3.825均正；RT全日均差仅3.099，00—05时三日13.31/50.02/59.62均正而上午后一天反号。"
        "Q校全日0.65倍，DA全日0.65加分块0.10倍；RT全日0.10倍加分块系数0.55/0.15/0.15/0.15。"
        "中心质量0.30，联合残差0.50/0.80/0.75，保留DA/RT约0.21及Q/RT约-0.23的样本配对。已实现利润344408.881/165657.196/164194.209只作结果背景，不据它挑参数。",
        """
center[:,0]+=gain*0.65*g[0]
center[:,1]+=gain*(0.65*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.10*g[2]+b[:,2]*np.repeat([0.55,0.15,0.15,0.15],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.80,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.30,np.full(n,0.70/n)])
""")

    submit(18,
        "DA日均-14.414/-11.116/-7.184连续高估，06—17时两块三天均负；RT日均-10.927/-95.369/-35.755均负但幅度差异很大，Q三日跨零。"
        "本案使用历史天数除以天数加1的收缩(三天0.75)；Q不移动中心；DA全日0.70加分块0.30倍，RT全日0.50加逐日分块中位数0.40倍。"
        "中央质量0.50、联合残差0.50/0.75/0.55。较强DA修正来自同号小时块，RT仍中位数抗尖峰；这不是利润贡献归因或未来偏差保证。",
        """
gain=n/(n+1.0)
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.70*g[1]+0.30*b[:,1])
center[:,2]+=gain*(0.50*g[2]+0.40*robust_blocks[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(19,
        "RT三日日均-10.462/-8.432/-14.631较一致，RMSE78.143；DA均差0.616且日间反号，Q后两日0.921/1.433为正但首日-0.274。"
        "采用单点：RT取全日0.90倍加分块0.20倍收缩，Q用日均交付比中位数0.50倍收缩，DA只用全日0.10倍。"
        "较稳定的RT负均差支持下调结算价预测，但下午-36.695分块仍仅小比例加入；三天样本不能排除后续方向改变。",
        """
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+gain*0.50*(ratio-1.0)
center[:,1]+=gain*0.10*g[1]
center[:,2]+=gain*(0.90*g[2]+0.20*b[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")

    submit(20,
        "RT日均82.792/3.551/-29.320波动很大，00—05时107.16/28.35/76.94和晚段47.61/19.15/2.79却均正，12—17时从170.17转至-159.14。"
        "RT采用逐日分块中位数，四块系数0.60/0.35/0.15/0.35，加日均中位数0.15倍；DA仅分块0.20、Q全日0.15倍。"
        "中央质量0.35，联合残差0.50/0.75/0.55，弱化中午反转的定向中心估计；并未将首日高价当确定性上行趋势。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*0.20*b[:,1]
center[:,2]+=gain*(0.15*np.median(d[:,2])+robust_blocks[:,2]*np.repeat([0.60,0.35,0.15,0.35],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,np.full(n,0.65/n)])
""")


    submit(21,
        "DA三日日均-0.068/-3.164/-4.688同负，均差-2.640；Q-1.472/-0.062/0.458方向变化，RT45.057/-45.465/-16.277反转且全日仅-5.562。"
        "Q全日只取0.20倍；DA全日0.60加分块0.15倍；RT日均中位数0.25加分块0.15倍，均作短历史收缩。"
        "中心质量0.45，联合残差幅度0.60/0.80/0.60。小幅DA连续偏差与RT符号不稳分开处理，不能据三天认定RT下行趋势。",
        """
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.60*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.80,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(22,
        "Q日均-1.732/-1.732/-0.172均负，后两六小时块均差-3.471/-2.759；RT日均25.337/3.752/41.309全正，块均差也全正；DA由-9.087到3.098反号。"
        "Q全日0.65加分块0.15倍，DA仅全日0.15倍，RT全日0.70加分块0.20倍。"
        "中心质量0.55，联合残差0.60/0.70/0.60；同向RT中心上移仍受0.6收缩，117.154元残差标准差使三天同号证据有限。",
        """
center[:,0]+=gain*(0.65*g[0]+0.15*b[:,0])
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.70*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.70,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
""")

    submit(23,
        "Q/DA均差0.071/0.298几乎抵消；DA四块-9.023/-9.055/4.772/14.496；RT日均-22.510/65.274/7.182，平均16.649受第二日影响。"
        "Q全日0.10倍，DA只按分块0.25倍校准；RT日均中位数0.40加分块0.20倍，使单日高均差不主导中心。"
        "中心质量0.45，联合残差0.60/0.85/0.65，保留DA的时段出清不确定性；仅凭三天不能确认早晚DA误差图样持续。",
        """
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*0.25*b[:,1]
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.85,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(24,
        "DA全日均差0.142但00—05时三日10.63/11.96/2.86均正；RT该块88.39/15.67/25.99均正，下午70.00/2.55/2.68亦正，而晚段-46.66/-42.79/87.31反转。"
        "Q全日0.15倍；DA逐日分块中位数系数0.50/0.15/0.15/0.15；RT取日均中位数0.20加分块中位数系数0.55/0.15/0.40/0.10。"
        "中心质量0.40，联合残差0.50/0.75/0.65；中位数抑制单日70或87的幅度外推，三个正值仍不足以断言稳健盈利。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.50,0.15,0.15,0.15],6)
center[:,2]+=gain*(0.20*np.median(d[:,2])+robust_blocks[:,2]*np.repeat([0.55,0.15,0.40,0.10],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")

    submit(25,
        "DA三日日均0.811/9.243/9.156全正，06—17时两块均差15.398/15.791，而晚段-7.336；RT日均-35.758/-31.308/25.540反号，Q亦由正转负。"
        "Q全日0.30倍，DA全日0.60加分块0.30倍；RT全日0.20加分块0.20倍，方向不确定处保持轻校准。"
        "中心质量0.40，联合残差0.55/0.80/0.60；DA同号支持较多中心修正，RT负平均不解释成确定性持续偏差。",
        """
center[:,0]+=gain*0.30*g[0]
center[:,1]+=gain*(0.60*g[1]+0.30*b[:,1])
center[:,2]+=gain*(0.20*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.80,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")

    submit(26,
        "RT日均73.645/-7.217/-4.984表明正均差20.481受首日影响；06—11时135.60/2.93/12.77同正，DA下午-6.98/33.55/28.00。Q日均0.278/-1.398/3.202不稳定。"
        "Q采用日均中位数0.35倍；DA逐日分块中位数四块系数0.20/0.20/0.45/0.20；RT对应系数0.40/0.55/0.15/0.20而不加全日均值。"
        "中心质量0.50，联合残差0.75/0.80/0.65，保留DA/RT约-0.17的当日配对。中位数只是防止短样本尖峰决定中心，不能验证该相关稳定。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.35*np.median(d[:,0])
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.20,0.20,0.45,0.20],6)
center[:,2]+=gain*robust_blocks[:,2]*np.repeat([0.40,0.55,0.15,0.20],6)
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.75,0.80,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(27,
        "RT三日日均-53.249/-6.603/-34.220均负，四个六小时均差-24.900/-62.034/-19.701/-18.795也全负；Q均差-0.259、DA-1.030较小。"
        "RT全日0.80加分块0.20倍收缩，Q全日0.20倍，DA全日0.15加分块0.10倍。"
        "中心质量0.55，联合残差0.60/0.70/0.55。较明确的RT高估支持整体下调，但124.328标准差和仅三天观测要求保留不确定性。",
        """
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.80*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.70,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
""")

    submit(28,
        "DA日均1.466/3.820/8.144全正、RT-27.851/-31.666/-10.331全负；RT下午-79.72/-82.26/-34.23和晚段-16.13/-28.20/-29.57均负，上午反号。"
        "本案收缩改为天数除以天数加1；Q全日0.50倍，DA全日0.65加分块中位数0.20倍；RT全日0.45加分块中位数系数0.15/0.10/0.60/0.40。"
        "中心质量0.55，联合残差0.50/0.65/0.45，较多修正集中于重复出现的下午RT高估。三天一致不能保证未来重复。",
        """
gain=n/(n+1.0)
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.50*g[0]
center[:,1]+=gain*(0.65*g[1]+0.20*robust_blocks[:,1])
center[:,2]+=gain*(0.45*g[2]+robust_blocks[:,2]*np.repeat([0.15,0.10,0.60,0.40],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.45])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
""")

    submit(29,
        "DA日均9.503/1.953/-9.485逐日下降，Q1.543/-1.719/-1.170后两日负，RT7.789/-14.537/-2.419混合；上午RT分块均差-40.760。"
        "以0.90逐日年龄衰减重算中心，Q全日0.40倍，DA全日0.30加分块0.25倍，RT全日0.15加分块0.25倍。"
        "中心质量0.45，残差按同一年龄权重重放，幅度0.65/0.80/0.55。年龄权重只温和反映最近两天，不从三个点拟合线性趋势。",
        """
w=0.90**np.arange(n-1,-1,-1)
w=w/w.sum()
h=np.sum(e*w[:,None,None],axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=gain*0.40*g[0]
center[:,1]+=gain*(0.30*g[1]+0.25*b[:,1])
center[:,2]+=gain*(0.15*g[2]+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.80,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,0.55*w])
""")

    submit(30,
        "RT日均5.656/5.826/32.450均正，后两块均差49.688/23.861；Q全日0.070与DA-0.033近零，但DA分块-9.502/12.695/-7.687/4.362互相抵消。"
        "Q保持当前中心，DA仅分块0.20倍；RT日均中位数0.60加分块0.30倍，避免较大的第三天决定全日校准。"
        "中央质量0.45，联合残差0.50/0.80/0.60，Q虽均差小仍进入联合情景；不据预测误差小断言其决策价值为零。",
        """
center[:,1]+=gain*0.20*b[:,1]
center[:,2]+=gain*(0.60*np.median(d[:,2])+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.80,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")


    submit(31,
        "RT日均-13.208/-18.686/-6.674全负且接近，DA-9.152/-7.610/2.805最后转正；Q1.306/0.884/-0.360也转负。DA四个块均差均负，RT末块均差17.812与前三块相反。"
        "采用单点收缩校准，Q全日0.30倍，DA全日0.35加分块0.20倍，RT全日0.75加分块0.15倍。"
        "RT连续高估支持较强全日调整，同时让正晚段只轻微抵消；三天不足支持复杂尾部拟合，故不额外配置风险目标。",
        """
center[:,0]+=gain*0.30*g[0]
center[:,1]+=gain*(0.35*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.75*g[2]+0.15*b[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")

    submit(32,
        "Q/DA/RT均差-0.458/1.054/2.239都较小，RT三日日均26.192/-23.117/3.643反号且标准差127.453。Q末块均差-2.147，但其余块有正有负。"
        "中心取Q全日0.30、DA全日0.10、RT全日0.10加分块0.15倍，保持弱方向校准。"
        "中央质量0.35，联合残差幅度0.55/0.85/0.75，使小时联合波动进入报价模型；这里只是内部经验情景，三天不足精确估计尾部或风险厌恶。",
        """
center[:,0]+=gain*0.30*g[0]
center[:,1]+=gain*0.10*g[1]
center[:,2]+=gain*(0.10*g[2]+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.85,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,np.full(n,0.65/n)])
""")

    submit(33,
        "Q日均0.848/-2.981/0.429，中间日使全日均差-0.568；DA0.187/-2.651/-1.357小幅偏负；RT8.952/-7.121/35.617混合，12—17时块均差60.592。"
        "Q仅全日0.25倍；DA全日0.40加分块0.10倍；RT全日0.25加分块0.25倍，使下午偏差只部分进入中心。"
        "中心质量0.45，联合残差0.65/0.75/0.60；没有根据唯一Q负日重写负荷形状，也未把RT下午均差当作可确定实现的收益。",
        """
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*(0.40*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.25*g[2]+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.75,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(34,
        "Q日均1.143/2.944/0.721与交付比1.007/1.020/1.006全正；RT日均-13.342/-27.447/-16.294全负，但00—05时20.50/20.01/34.05全正、06—11时-96.03/-77.49/-30.54全负。"
        "Q日均交付比中位数0.80倍校准；DA分块中位数系数0.20/0.55/0.15/0.25，因上午三天均负；RT全日0.20加分块中位数系数0.45/0.70/0.15/0.30。"
        "中央质量0.50，联合残差0.65/0.80/0.55，保留约0.31的DA/RT样本相关；强分时对比仍经收缩且可能不延续。",
        """
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]*=1.0+gain*0.80*(ratio-1.0)
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.20,0.55,0.15,0.25],6)
center[:,2]+=gain*(0.20*g[2]+robust_blocks[:,2]*np.repeat([0.45,0.70,0.15,0.30],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.80,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(35,
        "Q均差-0.012基本抵消；DA日均-2.120/-1.596/12.330反号，但下午块9.62/3.06/16.94均正；RT首块122.84/35.19/63.00均正而其余块混合。"
        "Q中心不变，DA用逐日分块中位数系数0.10/0.10/0.50/0.10；RT日均中位数0.20加分块中位数系数0.65/0.15/0.15/0.15。"
        "中心质量0.50，联合残差0.50/0.70/0.55；使用中位数避免首日122.84全量重复，三天首块同向仅支持有限修正。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.10,0.10,0.50,0.10],6)
center[:,2]+=gain*(0.20*np.median(d[:,2])+robust_blocks[:,2]*np.repeat([0.65,0.15,0.15,0.15],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(36,
        "Q日均-1.848/0.831/2.373上移，DA15.954/4.417/-8.271与RT33.862/-13.387/-34.000下移；RT晚段三日-14.65/-1.37/-19.07均负。"
        "使用0.85年龄衰减重算小时残差，Q全日0.30，DA全日0.25加分块0.20，RT全日0.35加分块系数0.15/0.15/0.15/0.40。"
        "中央质量0.40，残差按该年龄权重重放，幅度0.75/0.85/0.65；保留价格残差约0.29的配对，既不外推线性趋势也不声称三日走势可预测。",
        """
w=0.85**np.arange(n-1,-1,-1)
w=w/w.sum()
h=np.sum(e*w[:,None,None],axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=gain*0.30*g[0]
center[:,1]+=gain*(0.25*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.35*g[2]+b[:,2]*np.repeat([0.15,0.15,0.15,0.40],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.75,0.85,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,0.60*w])
""")

    submit(37,
        "DA三日日均-1.364/-3.892/-0.366均负，18—23时均差-11.853；RT-2.580/50.990/-26.259仅第二天明显正，Q均差-0.302较小。"
        "单点校准中Q全日0.15倍，DA全日0.55倍并仅晚段额外取分块0.20倍；RT日均中位数0.30加分块0.15倍，避免全日正平均受第二日支配。"
        "这一小样本只支持温和DA下调，不把RT单日50.990认作持续低估，也不拟合尾部风险目标。",
        """
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.55*g[1]+b[:,1]*np.repeat([0.00,0.00,0.00,0.20],6))
center[:,2]+=gain*(0.30*np.median(d[:,2])+0.15*b[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")

    submit(38,
        "RT日均32.997/26.390/31.884较一致；06—11时46.70/36.67/52.99、晚段62.15/32.81/89.63均正。Q日均-1.659/-1.447/-0.101均负；DA首日12.227而后两日略负。"
        "采用天数除以天数加1的收缩，Q全日0.55倍；DA全日0.15加分块中位数0.20倍；RT全日0.60加分块中位数系数0.10/0.35/0.10/0.40。"
        "中央质量0.55，联合残差0.50/0.70/0.50；更稳定的RT同向证据支持中心修正，但三天绝不足以保证真实利润改善或长期稳定。",
        """
gain=n/(n+1.0)
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.55*g[0]
center[:,1]+=gain*(0.15*g[1]+0.20*robust_blocks[:,1])
center[:,2]+=gain*(0.60*g[2]+robust_blocks[:,2]*np.repeat([0.10,0.35,0.10,0.40],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.50])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
""")

    submit(39,
        "Q日均1.944/1.187/0.194全正但减弱；DA5.676/10.815/-4.339、RT41.766/47.706/-5.728末日均转负。RT各块均差为正，其中上午56.337。"
        "Q全日0.60倍，DA全日0.30加分块0.20倍，RT全日0.35加分块0.25倍。"
        "中心质量0.45，联合残差0.60/0.70/0.60；未用RT日均中位数强推前两日高值，也未把Q三日下降继续线性外推，三天样本不足辨别变点。",
        """
center[:,0]+=gain*0.60*g[0]
center[:,1]+=gain*(0.30*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.35*g[2]+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.70,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(40,
        "RT日均-3.648/-3.416/-18.815全负，但全日均差仅-8.626；晚块-64.86/-109.96/-61.88重复负值，首块51.34/135.28/-11.82则反号。DA上午13.44/6.07/14.47均正。"
        "Q日均中位数0.40倍；DA分块中位数系数0.10/0.45/0.10/0.10；RT日均中位数0.15加分块中位数系数0.25/0.25/0.25/0.65。"
        "中央质量0.40、联合残差0.65/0.75/0.55；重点为晚段持续高估的有限修正，141.610标准差及首块反号限制全天平均解释。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.40*np.median(d[:,0])
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.10,0.45,0.10,0.10],6)
center[:,2]+=gain*(0.15*np.median(d[:,2])+robust_blocks[:,2]*np.repeat([0.25,0.25,0.25,0.65],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.75,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")


    submit(41,
        "DA日均6.057/0.469/10.820均正，06—17时两块各日均正；RT日均-78.685/44.418/-31.440符号反转，首日上午块-228.83极端，RT标准差163.446。Q均差0.059。"
        "Q中心保持；DA全日0.60加分块中位数0.25倍，RT日均中位数0.25加分块中位数0.20倍。"
        "中央质量0.50，联合残差0.50/0.80/0.40，RT尾幅明显收缩但不删掉负日；防止单一极端块支配中心。三天不足可靠估计极端概率。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.60*g[1]+0.25*robust_blocks[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.20*robust_blocks[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.80,0.40])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(42,
        "RT日均62.306/24.312/23.023全正，上午块104.00/35.95/30.62与晚块25.22/1.63/121.33也均正但幅度不稳；DA由-6.207升至15.976，Q均差-0.169且日间反号。"
        "Q全日0.10倍，DA全日0.20加分块0.20倍；RT日均中位数0.60加逐日分块中位数0.30倍。"
        "中央质量0.55，联合残差0.60/0.85/0.55，避免把首日62或末日晚块121直接重复为中心；三天同号只支持部分向上校准。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.20*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.60*np.median(d[:,2])+0.30*robust_blocks[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.85,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
""")

    submit(43,
        "Q/DA/RT全日均差-0.141/-0.985/-0.592接近零，日均DA和RT都反号；DA上午/下午块-10.225/-7.639而晚块12.685，RT下午块-38.918。"
        "Q中心保持，DA仅分块0.25倍，RT仅分块0.20倍收缩；不把全日接近零误解为所有时段均准确。"
        "中心质量0.50，联合残差0.50/0.85/0.70，在保留当前中心较大质量的同时表达联合波动。三天分时图样可能是偶然，故不采用逐小时全额拟合。",
        """
center[:,1]+=gain*0.25*b[:,1]
center[:,2]+=gain*0.20*b[:,2]
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.85,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")

    submit(44,
        "Q日均-1.243/-1.014/1.201、DA6.478/7.271/-6.075在末日反号，Q/DA标准差7.668/39.337；RT-2.162/-9.302/29.125末日正值拉高均差5.887。"
        "Q日均中位数0.25倍，DA日均中位数0.20加分块0.15倍，RT日均中位数0.25加分块0.15倍。"
        "中心质量0.35，联合残差0.80/0.90/0.60，中心轻改而保留较明显Q/DA散布；中位数只是短样本稳健处理，不意味着末日变化无效。",
        """
center[:,0]+=gain*0.25*np.median(d[:,0])
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.80,0.90,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,np.full(n,0.65/n)])
""")

    submit(45,
        "DA三日日均2.289/2.193/6.406同正、全日3.630，RT23.508/-2.607/-3.178后两日略负；Q均差-0.230小且日间反号。RT首块35.381与下午块-27.174有差异。"
        "采用单点校准，Q全日0.10倍，DA全日0.70加分块0.15倍；RT日均中位数0.25加分块0.20倍，避免第一日推高整体中心。"
        "连续小幅DA低估是主要方向依据，RT的118.309 RMSE不被解释成偏差大小或可保证的收益机会。",
        """
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.70*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.20*b[:,2])
return dict(outcomes=center[None],weights=np.ones(1))
""")

    submit(46,
        "DA日均13.342/8.136/1.071同正但递减，RT45.793/19.745/-44.155末日反转；RT上午块38.68/7.44/28.96同正，其余块有反号。Q日均0.949/0.085/0.754全正。"
        "以0.90年龄衰减重算全日均差，Q取0.60倍，DA全日0.65加分块0.10倍；RT加权全日0.15倍及未加权逐日分块中位数系数0.10/0.50/0.10/0.10。"
        "中心质量0.35，按年龄权重重放联合残差0.50/0.85/0.60，保留约0.33的DA/RT残差配对；三日递减不作线性外推。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
w=0.90**np.arange(n-1,-1,-1)
w=w/w.sum()
h=np.sum(e*w[:,None,None],axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=gain*0.60*g[0]
center[:,1]+=gain*(0.65*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.15*g[2]+robust_blocks[:,2]*np.repeat([0.10,0.50,0.10,0.10],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.85,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.35,0.65*w])
""")

    submit(47,
        "Q日均2.962/0.626/-0.250，首日较大；DA-0.250/-3.628/-4.532均负；RT24.388/-28.540/48.518跨零，上午块36.354而晚段-16.506。"
        "Q日均中位数0.50倍，DA全日0.65加分块0.20倍，RT全日0.25加分块0.20倍，均受短历史收缩。"
        "中央质量0.45，联合残差0.70/0.75/0.65；较稳定的DA方向与不稳定的Q/RT幅度分开处理，三天不能支持强RT上行判断。",
        """
center[:,0]+=gain*0.50*np.median(d[:,0])
center[:,1]+=gain*(0.65*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.25*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.70,0.75,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(48,
        "Q日均-0.355/-0.150/-0.421小幅同负。DA首块-8.38/-14.66/-4.98同负、下午29.71/10.99/2.88同正；RT首块-127.29/-21.05/-59.75同负、下午43.01/18.22/19.12同正。"
        "Q全日0.35倍，DA逐日分块中位数系数0.50/0.15/0.45/0.10，RT对应0.60/0.20/0.45/0.10，不额外叠加RT全日-13.067。"
        "中心质量0.45，联合残差0.65/0.80/0.55；以分时中位数避免首日极端夜间偏差拖动全天，三天仍不足验证持续性。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.35*g[0]
center[:,1]+=gain*robust_blocks[:,1]*np.repeat([0.50,0.15,0.45,0.10],6)
center[:,2]+=gain*robust_blocks[:,2]*np.repeat([0.60,0.20,0.45,0.10],6)
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.80,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
""")

    submit(49,
        "Q日均2.984/-0.877/0.341混合、标准差7.306；DA-6.222/1.044/8.040向上跨零，RT24.509/-22.852/38.000有两个正日。Q下午块4.613较大但只由三天支持。"
        "Q取日均中位数0.30倍而不复制下午尖峰；DA全日0.20加分块0.20倍；RT日均中位数0.30加分块0.20倍。"
        "中央质量0.40，联合残差0.80/0.85/0.65；保留Q及价格散布，有限方向校准不等于确认DA趋势或RT固定正偏差。",
        """
center[:,0]+=gain*0.30*np.median(d[:,0])
center[:,1]+=gain*(0.20*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.30*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.80,0.85,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)])
""")

    submit(50,
        "DA晚块-10.14/-12.06/-12.33三天一致，日均-7.091/0.425/-4.738；RT日均-6.861/42.089/20.701反号，但上午0.39/129.19/48.20与下午1.91/56.31/23.70皆正。Q均差-0.336。"
        "Q全日0.15倍；DA全日0.25加逐日分块中位数系数0.15/0.15/0.15/0.65；RT全日0.25加分块中位数系数0.10/0.50/0.40/0.15。"
        "中心质量0.50，联合残差0.50/0.75/0.55；中位数避免上午129.19全量外推，连续晚段DA负误差只支持局部校准，未来效果未知。",
        """
robust_blocks=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.25*g[1]+robust_blocks[:,1]*np.repeat([0.15,0.15,0.15,0.65],6))
center[:,2]+=gain*(0.25*g[2]+robust_blocks[:,2]*np.repeat([0.10,0.50,0.40,0.15],6))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.55])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
""")


if __name__ == '__main__':
    main()
