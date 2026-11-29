"""Kov: explicit, individually authored week-48 with-attribution proposals.

No optimizer, economic evaluation, automated choice rule, or external API.
All source edits and evidence below were chosen after reading each case's
three-day authorized packet and inherited source. Q/DA/RT array order.
"""
from record_proposals import record

LIMIT = (' 本案仅有2025-06-01至06-03三天证据，小时与尾部结构估计不稳；'
         '误差均为实际减预测。归因和当前策略敏感性为该三天货币反事实，'
         '负值不证明过度校准，数值不代表可兑现收益。目标是下一期实际利润，'
         '不保证改进或分支排名；无历史返回point，沿用公共投影、出清、结算及物理规则。')


def submit(sid, accepted, evidence, edits):
    inherited = ('此前提案已接受且与实际执行源码相同；本次以该源码为基础修改。' if accepted else
                 '此前提案未接受，实际执行为固定point；本次明确以previous_proposal.py作为数值结构起点重新修改，并非认为它此前已执行。')
    details = ' 明确源码修改：' + '；'.join(a + ' => ' + b for a,b in edits) + '。'
    record('with_attribution',48,sid,inherited+evidence+details+LIMIT,
           edits=edits,source_kind='previous_proposal.py')


submit(1, True,
 'Q日偏差-10.266/-11.028/-10.626且比例0.942至0.944，DA三日-39.208/-34.497/-36.390，保留两者强校准。RT三日均负，当前RT敏感性4928.057元，故提高RT水平增益至0.55并将RT块内差异增益降至0.20，避免将噪声解释成精确时段偏差。Q/DA当前敏感性为负仅提示联动不确定性，不据此反向校准。',[
 ('gain = np.array([0.98, 0.95, 0.40],float)','gain = np.array([0.98, 0.95, 0.55],float)'),
 ('np.array([0.08, 0.18, 0.32],float)*(block-pooled)','np.array([0.08, 0.18, 0.20],float)*(block-pooled)')])

submit(2, False,
 'Q日均从6.105转为-5.398，DA误差标准差仅5.337，RT日均变号而标准差81.766；RT归因60578.508远高于DA3956.627。将RT中心增益降至0.12、块差异增益升至0.32，联合RT幅度升至1.0并提高联合样本质量至0.60；保留DA小校准，Q中心不追逐不稳定符号。',[
 ('gain = np.array([0.03, 0.1, 0.45],float)','gain = np.array([0.0, 0.20, 0.12],float)'),
 ('np.array([0.06, 0.04, 0.2],float)*(block-pooled)','np.array([0.04, 0.04, 0.32],float)*(block-pooled)'),
 ('joint = joint*np.array([0.18, 0.12, 0.95],float)','joint = joint*np.array([0.12, 0.12, 1.0],float)'),
 ('np.array([0.25, 0.25],float),0.5*w','np.array([0.20, 0.20],float),0.60*w')])

submit(3, True,
 'DA三日均值-42.208/-38.490/-36.693稳定，保留增益1.0。RT日均0.405/-14.816/-40.828，末块-48.727，当前RT敏感性40495.375元；RT水平增益提高至0.60，近期权重衰减改0.93。Q误差小且归因0，保持小幅校准。',[
 ('gain = np.array([0.08, 1.0, 0.42],float)','gain = np.array([0.08, 1.0, 0.60],float)'),
 ('w = 0.98 **','w = 0.93 **')])

submit(4, False,
 'DA日均12.861/-48.267/-36.140，小时标准差179.596，原140元裁剪和0.30联合幅度不足以表示可见波动；DA归因215520.353元且第二日实际亏损200009.242元。将DA裁剪放宽650、联合幅度0.85、中心增益0.35，降低Q中心增益0.15，并把联合样本质量从0.10升0.40；RT误差较小，保持0.15中心。',[
 ('np.array([25, 140, 230],float)','np.array([80, 650, 230],float)'),
 ('gain = np.array([0.45, 0.12, 0.15],float)','gain = np.array([0.15, 0.35, 0.15],float)'),
 ('joint = joint*np.array([0.1, 0.3, 0.35],float)','joint = joint*np.array([0.18, 0.85, 0.35],float)'),
 ('np.array([0.6, 0.3],float),0.1*w','np.array([0.35, 0.25],float),0.40*w')])

submit(5, False,
 'DA三日均负-39.310/-20.569/-32.296且归因136155.115元，RT变号且归因57497.269元。提高DA中心增益0.55和联合幅度0.90；RT保留波动但水平增益降0.18。Q偏差-1.918至-7.488且标准差21.251，Q增益收缩0.15，不以Q负归因作为校准方向依据。',[
 ('gain = np.array([0.25, 0.25, 0.35],float)','gain = np.array([0.15, 0.55, 0.18],float)'),
 ('joint = joint*np.array([0.25, 0.80, 0.8],float)','joint = joint*np.array([0.18, 0.90, 0.85],float)')])

submit(6, False,
 'Q日偏差-11.429/-11.129/-11.257非常稳定，比例0.937至0.942，增加Q水平增益至0.95。DA标准差134.441且日均变号、归因19217.894元，保留联合DA幅度1.0但中心降0.15。RT三日负且幅度减弱，中心0.20保留，RT块差异减0.08。',[
 ('gain = np.array([0.85, 0.30, 0.20],float)','gain = np.array([0.95, 0.15, 0.20],float)'),
 ('np.array([0.1, 0.35, 0.12],float)*(block-pooled)','np.array([0.08, 0.25, 0.08],float)*(block-pooled)')])

submit(7, True,
 'Q三日日均7.993/12.923/8.807但比例标准差较大，现有0.9比例混合容易受低预测值影响；Q归因8622.077元。保持0.85增益而将比例混合降0.25、Q块增益升0.18。DA三日稳定-4左右，将DA中心增益升0.60；RT日均变号保持小中心及联合波动。',[
 ('gain = np.array([0.85, 0.35, 0.05],float)','gain = np.array([0.85, 0.60, 0.05],float)'),
 ('delta[:,0] = delta[:,0] + 0.9*gain[0]','delta[:,0] = delta[:,0] + 0.25*gain[0]'),
 ('np.array([0.1, 0.15, 0.18],float)*(block-pooled)','np.array([0.18, 0.10, 0.18],float)*(block-pooled)')])

submit(8, False,
 'Q稳定约-14且比例0.925至0.928，DA三日24至39为正，保留两者0.95校准。RT日均-14.138/-1.896/12.488变号，归因21546.922元提示需表示联动但不足以支持强中心；RT增益从0.60降0.08、块增益从0.35降0.22，联合样本质量提高0.55。',[
 ('gain = np.array([0.95, 0.95, 0.60],float)','gain = np.array([0.95, 0.95, 0.08],float)'),
 ('np.array([0.1, 0.18, 0.35],float)*(block-pooled)','np.array([0.1, 0.18, 0.22],float)*(block-pooled)'),
 ('np.array([0.1, 0.45],float),0.45*w','np.array([0.10, 0.35],float),0.55*w')])

submit(9, False,
 'RT三日均值-66.121/-68.215/-47.676、第三块-122.666，RT归因67618.784元；强于DA8997.512元。把RT中心增益升0.70、块差异增益0.30及联合幅度0.90，原预测质量0.30降0.15。Q仅约0.7MW偏差，保留小校准。',[
 ('gain = np.array([0.08, 0.55, 0.35],float)','gain = np.array([0.08, 0.55, 0.70],float)'),
 ('np.array([0.02, 0.1, 0.15],float)*(block-pooled)','np.array([0.02, 0.1, 0.30],float)*(block-pooled)'),
 ('joint = joint*np.array([0.04, 0.25, 0.7],float)','joint = joint*np.array([0.04, 0.25, 0.90],float)'),
 ('np.array([0.3, 0.3],float),0.4*w','np.array([0.15, 0.35],float),0.50*w')])

submit(10, True,
 'DA三日-36.376/-32.752/-40.461，当前DA敏感性13122.714元，保留0.98增益。RT当前敏感性13534.197元，三日-5.344/-10.281/0.310且时段先负后正；将RT水平增益0.25、块增益0.22及联合幅度0.65，Q日均变号不加强。',[
 ('gain = np.array([0.08, 0.98, 0.15],float)','gain = np.array([0.08, 0.98, 0.25],float)'),
 ('np.array([0.05, 0.18, 0.1],float)*(block-pooled)','np.array([0.05, 0.18, 0.22],float)*(block-pooled)'),
 ('joint = joint*np.array([0.06, 0.28, 0.45],float)','joint = joint*np.array([0.06, 0.28, 0.65],float)')])

submit(11, False,
 'RT标准差142.665、日均18.848/38.461/-15.555，RT归因141587.515元；Q约-0.9、DA约-0.9且误差小。RT中心降0.10、样本幅度升1.0及联合质量0.60，权重衰减从0.9改0.98以免单个负日主导。',[
 ('gain = np.array([0.1, 0.15, 0.2],float)','gain = np.array([0.10, 0.20, 0.10],float)'),
 ('w = 0.9 **','w = 0.98 **'),
 ('joint = joint*np.array([0.08, 0.20, 0.8],float)','joint = joint*np.array([0.03, 0.15, 1.0],float)'),
 ('np.array([0.15, 0.5],float),0.35*w','np.array([0.15, 0.25],float),0.60*w')])

submit(12, True,
 'DA三日均负-10.493/-50.262/-11.374，当前敏感性47940.155元；RT三日均负-52.722/-61.377/-20.913，敏感性15069.739元。中心DA从0.10升0.35、RT0.40升0.60；Q日均0.124至10.9不稳定，仅将增益小幅升0.15。保留联合大波动并把历史收缩分母1.4减1.0。',[
 ('gain = np.array([0.04, 0.1, 0.40],float)','gain = np.array([0.15, 0.35, 0.60],float)'),
 ('center = current + n/(n+1.4)*delta','center = current + n/(n+1.0)*delta')])

submit(13, False,
 'DA日均34.123/29.355/27.631、标准差10.925，保留0.98校准。RT后两日-54.480/-69.844，归因41925.409元；提高RT水平至0.40、块增益0.28并使用0.94近期衰减。Q小误差归因0，不加强Q。',[
 ('gain = np.array([0.1, 0.98, 0.15],float)','gain = np.array([0.1, 0.98, 0.40],float)'),
 ('np.array([0.03, 0.08, 0.15],float)*(block-pooled)','np.array([0.03, 0.08, 0.28],float)*(block-pooled)'),
 ('w = 0.98 **','w = 0.94 **')])

submit(14, False,
 'Q三日2.840至3.448稳定、DA三日正且归因12009.954元，增加Q中心0.80、DA0.90。RT三日日均负而第三块-98.461，虽货币归因-2874.026，仍将RT水平小幅升0.20而保留较大原预测质量；不将负归因当作反向偏差证据。',[
 ('gain = np.array([0.60, 0.8, 0.05],float)','gain = np.array([0.80, 0.90, 0.20],float)'),
 ('np.array([0.05, 0.15, 0.15],float)*(block-pooled)','np.array([0.05, 0.15, 0.25],float)*(block-pooled)')])

submit(15, False,
 'Q约-15且比例0.919至0.923稳定，改为0.95增益并加入0.75比例混合。DA日均变号、标准差138.476且归因115121.011元，保留0.30中心，把联合DA幅度0.85升1.0、联合质量0.40升0.50。RT日均小且变号，维持小中心。',[
 ('gain = np.array([0.85, 0.30, 0.1],float)','gain = np.array([0.95, 0.30, 0.1],float)'),
 ('delta[:,0] = delta[:,0] + 0*gain[0]','delta[:,0] = delta[:,0] + 0.75*gain[0]'),
 ('joint = joint*np.array([0.06, 0.85, 0.45],float)','joint = joint*np.array([0.06, 1.0, 0.45],float)'),
 ('np.array([0.3, 0.3],float),0.4*w','np.array([0.25, 0.25],float),0.50*w')])

submit(16, False,
 'DA三日26.966/30.239/23.737，DA归因22379.088元，增益从0.80升0.95。RT三日变号且第一块24.906、第二块-25.077，归因45293.767元；小中心0.10保留，块增益升0.28、联合RT幅度0.95，原预测质量降0.15。',[
 ('gain = np.array([0.08, 0.8, 0.10],float)','gain = np.array([0.08, 0.95, 0.10],float)'),
 ('np.array([0.03, 0.16, 0.16],float)*(block-pooled)','np.array([0.03, 0.16, 0.28],float)*(block-pooled)'),
 ('joint = joint*np.array([0.06, 0.32, 0.85],float)','joint = joint*np.array([0.06, 0.32, 0.95],float)'),
 ('np.array([0.25, 0.30],float),0.45*w','np.array([0.15, 0.30],float),0.55*w')])

submit(17, False,
 'DA日均-0.492/21.507/-65.604且标准差171.060，DA归因196740.792元，第三日亏损238271.734元。日均符号不稳，将DA中心0.70降0.25、块增益升0.35，保留联合DA1.0；联合质量升0.65。RT同样变号，保持小中心与联合波动。',[
 ('gain = np.array([0.05, 0.70, 0.1],float)','gain = np.array([0.05, 0.25, 0.1],float)'),
 ('np.array([0.04, 0.25, 0.18],float)*(block-pooled)','np.array([0.04, 0.35, 0.22],float)*(block-pooled)'),
 ('np.array([0.2, 0.3],float),0.5*w','np.array([0.15, 0.20],float),0.65*w')])

submit(18, False,
 'Q三日-11.396/-20.691/-8.241及归因64740.978元，保持较强0.8校准。DA标准差183.725、RT136.309，归因110998.010与73551.391元；RT后两日负，将RT中心0.10升0.35、联合幅度0.65升0.90，DA保持低中心。将0.90近期衰减放缓0.96以免过分忽略第二日联动。',[
 ('gain = np.array([0.8, 0.15, 0.10],float)','gain = np.array([0.8, 0.15, 0.35],float)'),
 ('joint = joint*np.array([0.3, 0.9, 0.65],float)','joint = joint*np.array([0.3, 1.0, 0.90],float)'),
 ('w = 0.90 **','w = 0.96 **')])

submit(19, False,
 'Q约-4稳定，保留0.90及比例混合。RT三日-78.316/-13.904/-36.224且归因65401.480元，RT裁剪300放宽700、水平增益0.55、联合幅度0.85。DA日均变号且标准差150.618，将DA中心0.65降0.25，保留DA样本波动。',[
 ('np.array([20, 850, 300],float)','np.array([20, 850, 700],float)'),
 ('gain = np.array([0.9, 0.65, 0.35],float)','gain = np.array([0.9, 0.25, 0.55],float)'),
 ('joint = joint*np.array([0.04, 0.95, 0.45],float)','joint = joint*np.array([0.04, 0.95, 0.85],float)')])

submit(20, False,
 'Q三日7.251/14.030/5.852均正，Q归因13815.156元大于两类价格。将原0.05的Q中心增益升0.65、块增益0.18并减小整体收缩分母1.2；Q预测比例噪声较大仍采用加性。DA与RT日均变号保留小中心，原预测质量0.40降0.25。',[
 ('gain = np.array([0.05, 0.15, 0.05],float)','gain = np.array([0.65, 0.15, 0.05],float)'),
 ('np.array([0.12, 0.10, 0.15],float)*(block-pooled)','np.array([0.18, 0.10, 0.15],float)*(block-pooled)'),
 ('center = current + n/(n+1.8)*delta','center = current + n/(n+1.2)*delta'),
 ('np.array([0.4, 0.25],float),0.35*w','np.array([0.25, 0.35],float),0.40*w')])

submit(21, False,
 'DA日均24.109/-59.635/-27.245，标准差147.846且归因216720.838元，保留0.50中心并提高联合DA幅度1.0。RT三日均负、第三块-87.058且归因28314.963元，将RT裁剪260放宽650、中心0.45、块增益0.25。Q日均变号保持弱中心。',[
 ('np.array([110, 600, 260],float)','np.array([110, 600, 650],float)'),
 ('gain = np.array([0.02, 0.50, 0.25],float)','gain = np.array([0.02, 0.50, 0.45],float)'),
 ('np.array([0.06, 0.25, 0.12],float)*(block-pooled)','np.array([0.06, 0.30, 0.25],float)*(block-pooled)'),
 ('joint = joint*np.array([0.25, 0.8, 0.65],float)','joint = joint*np.array([0.20, 1.0, 0.80],float)')])

submit(22, False,
 'Q日均-18.279/-7.543/8.281方向不稳，但归因27466.559元；保留小中心、将Q联合幅度0.35升0.50。DA日均也变号且归因21932.649元，保留0.90联合幅度，中心降0.10。RT归因-6131.147且日均变号，中心降0.05并保留0.60波动；联合质量升0.55。',[
 ('gain = np.array([0.05, 0.25, 0.10],float)','gain = np.array([0.05, 0.10, 0.05],float)'),
 ('joint = joint*np.array([0.35, 0.9, 0.70],float)','joint = joint*np.array([0.50, 0.9, 0.60],float)'),
 ('np.array([0.3, 0.25],float),0.45*w','np.array([0.25, 0.20],float),0.55*w')])

submit(23, False,
 'DA标准差203.578且后两日均值-35.891/-29.499，归因241612.967元；现有0.85近期衰减过依赖末日，将其改0.96、DA联合幅度升1.0。Q与RT日均变号，归因为负但不能证明应反向修正；维持小中心、收缩Q样本至0.15和RT0.30，联合质量0.60。',[
 ('w = 0.85 **','w = 0.96 **'),
 ('joint = joint*np.array([0.3, 0.85, 0.4],float)','joint = joint*np.array([0.15, 1.0, 0.30],float)'),
 ('np.array([0.15, 0.35],float),0.5*w','np.array([0.15, 0.25],float),0.60*w')])

submit(24, False,
 'DA日均11.459/-12.678/-10.064、标准差132.133且归因19671.763元，维持低中心0.10及联合DA0.95，块差异增益从0.30降0.20。RT三日日均均负但仅35.415标准差，归因-2777.935；保留正确负校准方向而把增益0.45降0.30，原预测质量提高0.40控制三天外推。',[
 ('gain = np.array([0.1, 0.10, 0.45],float)','gain = np.array([0.1, 0.10, 0.30],float)'),
 ('np.array([0.04, 0.30, 0.15],float)*(block-pooled)','np.array([0.04, 0.20, 0.15],float)*(block-pooled)'),
 ('np.array([0.3, 0.25],float),0.45*w','np.array([0.40, 0.20],float),0.40*w')])

submit(25, False,
 'RT日均15.234/-0.821/-47.534且第二块-105.684，标准差165.970、归因142021.262元。RT中心0.55降0.30以免把变号噪声全当偏差，块增益保留0.40，联合幅度升1.05及质量0.65。Q误差约-0.65且DA稳定约3.76，保留小幅Q并将DA中心0.65降0.50，不因DA负归因反向修正。',[
 ('gain = np.array([0.3, 0.65, 0.55],float)','gain = np.array([0.10, 0.50, 0.30],float)'),
 ('joint = joint*np.array([0.25, 0.3, 0.9],float)','joint = joint*np.array([0.03, 0.20, 1.05],float)'),
 ('np.array([0.15, 0.3],float),0.55*w','np.array([0.15, 0.20],float),0.65*w')])

submit(26, True,
 'Q约-10.7且比例0.942至0.943稳定，保留0.95校准。DA三日7.882/0.766/4.776且当前敏感性7007.557元，将DA中心从0.02升0.35。RT三日均负约-20，但当前敏感性-4037.854，保持负方向而将增益0.50减0.35、联合幅度0.50减0.40，留出不确定性。',[
 ('gain = np.array([0.95, 0.02, 0.50],float)','gain = np.array([0.95, 0.35, 0.35],float)'),
 ('joint = joint*np.array([0.05, 0.35, 0.5],float)','joint = joint*np.array([0.05, 0.30, 0.40],float)')])

submit(27, False,
 'DA日均-22.991/3.757/7.701变号、标准差122.487且归因44849.772元，DA中心0.35降0.15并把近期衰减0.85改0.98；保留联合DA1.0。RT三日-16.254/-25.490/-17.911稳定负，归因14557.188元，将RT中心升0.55、块增益0.25。',[
 ('gain = np.array([0.05, 0.35, 0.25],float)','gain = np.array([0.05, 0.15, 0.55],float)'),
 ('w = 0.85 **','w = 0.98 **'),
 ('np.array([0.03, 0.30, 0.20],float)*(block-pooled)','np.array([0.03, 0.25, 0.25],float)*(block-pooled)')])

submit(28, True,
 'Q三日约-14.4且比例0.924至0.925稳定，保留0.95增益并把历史收缩分母1.2降0.6。DA日均78.094/-37.892/17.854，当前敏感性98572.926元，强波动不支持大中心，DA增益0.40降0.20、联合质量升0.55。RT日均变号但敏感性21072.906元，将联合RT幅度0.30升0.50。',[
 ('gain = np.array([0.95, 0.40, 0.1],float)','gain = np.array([0.95, 0.20, 0.1],float)'),
 ('center = current + n/(n+1.2)*delta','center = current + n/(n+0.6)*delta'),
 ('joint = joint*np.array([0.04, 0.95, 0.3],float)','joint = joint*np.array([0.04, 0.95, 0.50],float)'),
 ('np.array([0.20, 0.35],float),0.45*w','np.array([0.15, 0.30],float),0.55*w')])

submit(29, True,
 'DA日均稳定约-10.8，保留0.95增益。Q三日10.162/8.908/2.104全正但标准差33.709，当前Q敏感性8705.007元，将Q中心仅升0.25。RT第二块-69.977、末块42.036且当前敏感性37397.066元，块增益0.20升0.35、联合RT幅度0.90，中心仍弱0.15。',[
 ('gain = np.array([0.03, 0.95, 0.15],float)','gain = np.array([0.25, 0.95, 0.15],float)'),
 ('np.array([0.06, 0.08, 0.20],float)*(block-pooled)','np.array([0.10, 0.08, 0.35],float)*(block-pooled)'),
 ('joint = joint*np.array([0.35, 0.18, 0.75],float)','joint = joint*np.array([0.35, 0.18, 0.90],float)')])

submit(30, False,
 'DA三日日均1.600/1.929/0.497且归因7027.084元，价格误差虽小仍有决策价值，将DA中心0.10升0.55。Q稳定约-2.8保留0.85；RT三日负负正、归因0，仅将RT中心0.35降0.15、样本幅度0.30降0.20。',[
 ('gain = np.array([0.85, 0.10, 0.35],float)','gain = np.array([0.85, 0.55, 0.15],float)'),
 ('joint = joint*np.array([0.04, 0.18, 0.3],float)','joint = joint*np.array([0.04, 0.20, 0.20],float)')])

submit(31, True,
 'DA日均60.677/-49.266/0.622且标准差150.095；当前DA敏感性166935.451元，原DA裁剪100和联合幅度0.16隐藏大量不确定性。放宽DA裁剪650，中心1.0降0.20，联合幅度升0.85及质量0.50。Q三日均正而当前Q敏感性负，保留0.15中心并适度放宽Q裁剪80，不据负敏感性反转。',[
 ('np.array([25, 100, 280],float)','np.array([80, 650, 280],float)'),
 ('gain = np.array([0.15, 1.0, 0.05],float)','gain = np.array([0.15, 0.20, 0.05],float)'),
 ('joint = joint*np.array([0.04, 0.16, 0.45],float)','joint = joint*np.array([0.15, 0.85, 0.35],float)'),
 ('np.array([0.12, 0.63],float),0.25*w','np.array([0.25, 0.25],float),0.50*w')])

submit(32, False,
 'Q三日2.665/3.245/3.602稳定且归因18205.246元，将Q增益0.85。DA三日均负、归因75080.619元，DA增益0.80。RT前两日-81.317/-47.996、末日13.146且标准差142.910，RT中心仅从0.10升0.30，块增益0.30，保留1.0联合波动。',[
 ('gain = np.array([0.75, 0.65, 0.10],float)','gain = np.array([0.85, 0.80, 0.30],float)'),
 ('np.array([0.05, 0.18, 0.20],float)*(block-pooled)','np.array([0.05, 0.18, 0.30],float)*(block-pooled)')])

submit(33, False,
 'Q日均5.091/5.608/4.880稳定为正而小时标准差26.089，Q归因3838.569元，中心从0.30升0.55并保留加性。DA三日正且归因9328.110元，保持0.90。RT日均变号且归因0，降低联合RT幅度0.50至0.30，维持小中心；共同收缩分母0.6改0.8以约束新Q调整。',[
 ('gain = np.array([0.30, 0.9, 0.05],float)','gain = np.array([0.55, 0.9, 0.05],float)'),
 ('joint = joint*np.array([0.35, 0.3, 0.50],float)','joint = joint*np.array([0.30, 0.3, 0.30],float)'),
 ('center = current + n/(n+0.6)*delta','center = current + n/(n+0.8)*delta')])

submit(34, False,
 'DA三日-41.183/-39.378/-38.080且标准差5.609，归因50747.273元，保留1.0校准并把共同收缩分母0.35降0.20。RT三日负正负、第二块-39.452，归因49268.878元，将RT中心0.05升0.20、块增益0.28。Q约-1.2且负归因不代表反校准，Q中心降0.10限制幅度。',[
 ('gain = np.array([0.25, 1.0, 0.05],float)','gain = np.array([0.10, 1.0, 0.20],float)'),
 ('np.array([0.03, 0.04, 0.15],float)*(block-pooled)','np.array([0.03, 0.04, 0.28],float)*(block-pooled)'),
 ('center = current + n/(n+0.35)*delta','center = current + n/(n+0.20)*delta')])

submit(35, True,
 'RT日均-80.005/-23.739/17.805、第二块-133.752和末块56.056，当前RT敏感性144221.452元，归因152344.132元；将RT中心0.10升0.30、块增益0.40，联合质量0.60。DA三日约-4.4且当前敏感性21982.788元，将DA中心0.10升0.60；Q三日正保持0.40。',[
 ('gain = np.array([0.4, 0.1, 0.10],float)','gain = np.array([0.4, 0.60, 0.30],float)'),
 ('np.array([0.06, 0.08, 0.20],float)*(block-pooled)','np.array([0.06, 0.08, 0.40],float)*(block-pooled)'),
 ('np.array([0.2, 0.3],float),0.5*w','np.array([0.15, 0.25],float),0.60*w')])

submit(36, True,
 'Q三日14.374/14.717/16.523、比例1.091至1.102稳定，当前Q敏感性18624.945元，提高Q增益0.95和比例混合0.70。DA三日负且当前敏感性11434.684元，增益0.65；RT三日负且敏感性13841.437元，增益0.40。原预测质量0.25降0.15，联合质量维持0.30。',[
 ('gain = np.array([0.85, 0.45, 0.30],float)','gain = np.array([0.95, 0.65, 0.40],float)'),
 ('delta[:,0] = delta[:,0] + 0.5*gain[0]','delta[:,0] = delta[:,0] + 0.70*gain[0]'),
 ('np.array([0.25, 0.45],float),0.3*w','np.array([0.15, 0.55],float),0.30*w')])

submit(37, True,
 'Q约3.0稳定，保留0.65中心；DA日均近0，中心0.15降0.05。RT第一块-47.859至末块59.683、当前敏感性26678.915元，RT中心仍0.10而块增益0.15升0.30、联合幅度0.95；三日RT日均变号，衰减0.90放缓0.98。',[
 ('gain = np.array([0.65, 0.15, 0.1],float)','gain = np.array([0.65, 0.05, 0.1],float)'),
 ('np.array([0.05, 0.08, 0.15],float)*(block-pooled)','np.array([0.05, 0.08, 0.30],float)*(block-pooled)'),
 ('joint = joint*np.array([0.06, 0.15, 0.8],float)','joint = joint*np.array([0.06, 0.15, 0.95],float)'),
 ('w = 0.9 **','w = 0.98 **')])

submit(38, False,
 'DA日均2.717/-13.453/4.722变号且标准差154.369，但归因仅7952.496元；保持联合DA表达而中心降0.05、块增益0.20、联合幅度0.80。RT日均变号、归因-2147.976，保留小中心并把联合RT0.70降0.50。原预测质量升0.40，减少三天结构外推强度。',[
 ('gain = np.array([0.25, 0.15, 0.05],float)','gain = np.array([0.25, 0.05, 0.05],float)'),
 ('np.array([0.03, 0.30, 0.15],float)*(block-pooled)','np.array([0.03, 0.20, 0.12],float)*(block-pooled)'),
 ('joint = joint*np.array([0.04, 0.95, 0.7],float)','joint = joint*np.array([0.04, 0.80, 0.50],float)'),
 ('np.array([0.3, 0.25],float),0.45*w','np.array([0.40, 0.25],float),0.35*w')])

submit(39, False,
 'DA三日-13.055/-9.825/-12.803虽稳定但归因-2700.718元，仍沿负方向并将中心0.30小幅升0.45。RT日均14.933/7.310/-2.808，归因11541.272元，中心0.25降0.10，保留联合0.75；末块28.992支持块增益0.25。',[
 ('gain = np.array([0.08, 0.30, 0.25],float)','gain = np.array([0.08, 0.45, 0.10],float)'),
 ('np.array([0.03, 0.15, 0.2],float)*(block-pooled)','np.array([0.03, 0.12, 0.25],float)*(block-pooled)')])

submit(40, False,
 'Q日均-8.427/2.532/2.006不稳且归因27347.312元，保持0.05中心、联合幅度升0.40。RT日均22.857/-14.888/7.659且归因68206.468元，将RT中心0.20降0.08、联合幅度升1.0及样本质量0.60。DA后两日均负，将其中心小幅升0.30。',[
 ('gain = np.array([0.05, 0.20, 0.20],float)','gain = np.array([0.05, 0.30, 0.08],float)'),
 ('joint = joint*np.array([0.25, 0.35, 0.9],float)','joint = joint*np.array([0.40, 0.35, 1.0],float)'),
 ('np.array([0.25, 0.25],float),0.5*w','np.array([0.20, 0.20],float),0.60*w')])

submit(41, False,
 'DA三日32.744/26.251/25.094且标准差9.584，归因8559.970元，保留1.0校准并把原预测质量0.18降0.10、中心质量升0.40。RT三日-37.413/-59.474/17.023，虽标准差140.554但归因3657.913元；中心升0.20、联合幅度降0.75，避免把大统计误差直接当大收益。',[
 ('gain = np.array([0.1, 1.0, 0.05],float)','gain = np.array([0.1, 1.0, 0.20],float)'),
 ('joint = joint*np.array([0.03, 0.2, 0.9],float)','joint = joint*np.array([0.03, 0.2, 0.75],float)'),
 ('np.array([0.18, 0.32],float),0.50*w','np.array([0.10, 0.40],float),0.50*w')])

submit(42, False,
 'Q三日-3.059/-2.918/-5.465稳定负，保留0.60中心并把Q块增益0.05升0.15以表达前12小时更负。DA日均-0.011/1.255/2.138、归因5012.883元，保留0.55；RT日均变号、归因1513.479元，将联合RT0.55降0.40且原预测质量升0.25，限制不足三天证据下的波动外推。',[
 ('np.array([0.05, 0.1, 0.10],float)*(block-pooled)','np.array([0.15, 0.1, 0.10],float)*(block-pooled)'),
 ('joint = joint*np.array([0.12, 0.25, 0.55],float)','joint = joint*np.array([0.12, 0.25, 0.40],float)'),
 ('np.array([0.12, 0.43],float),0.45*w','np.array([0.25, 0.40],float),0.35*w')])

submit(43, False,
 'Q三日3.308/3.132/3.427稳定且归因3189.005元，增益0.65升0.85。DA日均5.006/2.936/2.749、归因10216.090元，保留1.0。RT日均3.798/-10.964/-29.813，第二块-28.856，中心0.35升0.45、块增益0.22并用0.94近期衰减，但保留三日联合样本。',[
 ('gain = np.array([0.65, 1.0, 0.35],float)','gain = np.array([0.85, 1.0, 0.45],float)'),
 ('np.array([0.03, 0.08, 0.12],float)*(block-pooled)','np.array([0.03, 0.08, 0.22],float)*(block-pooled)'),
 ('w = 0.98 **','w = 0.94 **')])

submit(44, False,
 'DA三日-6.000/-18.557/-51.024且归因120313.857元，提高DA中心0.10至0.55、块增益0.35。RT三日日均均负且第三块-118.366，归因11493.622元，中心0.10至0.45、块增益0.30。Q三日稳定负，保留0.60；把共同收缩分母1.3降1.0，维持联合样本质量0.55。',[
 ('gain = np.array([0.60, 0.1, 0.1],float)','gain = np.array([0.60, 0.55, 0.45],float)'),
 ('np.array([0.08, 0.25, 0.20],float)*(block-pooled)','np.array([0.08, 0.35, 0.30],float)*(block-pooled)'),
 ('center = current + n/(n+1.3)*delta','center = current + n/(n+1.0)*delta')])

submit(45, False,
 'DA三日-72.000/-35.567/-91.302且各块均负，归因344178.564元，第二三日分别亏损134993.159和233928.127元；提高DA中心0.20至0.75、共同收缩分母1.1降0.7。RT日均58.547/-17.808/-47.357变号，归因65793.489元，中心0.05至0.18但保留联合1.0。Q稳定约-4.2，维持0.65，不依据负归因反转。',[
 ('gain = np.array([0.65, 0.20, 0.05],float)','gain = np.array([0.65, 0.75, 0.18],float)'),
 ('center = current + n/(n+1.1)*delta','center = current + n/(n+0.7)*delta'),
 ('np.array([0.07, 0.30, 0.25],float)*(block-pooled)','np.array([0.07, 0.20, 0.30],float)*(block-pooled)')])

submit(46, False,
 'Q三日-16.708/-14.722/-17.634、比例0.911至0.925，保留0.85增益并采用0.60比例混合；Q负归因不是反向校准理由。RT日均65.906/-10.412/27.751，第一块65.623、末块40.185且归因26310.126元，中心0.10至0.30、块增益0.25。DA小正偏差而归因1315.428元，维持0.50。',[
 ('gain = np.array([0.85, 0.50, 0.10],float)','gain = np.array([0.85, 0.50, 0.30],float)'),
 ('delta[:,0] = delta[:,0] + 0*gain[0]','delta[:,0] = delta[:,0] + 0.60*gain[0]'),
 ('np.array([0.03, 0.15, 0.1],float)*(block-pooled)','np.array([0.08, 0.15, 0.25],float)*(block-pooled)')])

submit(47, False,
 'RT三日24.822/-50.365/19.355变号且标准差176.938、归因48668.385元，保持0.05中心，将块差异0.15升0.25、联合幅度1.05及质量0.60。Q日均变号且归因1279.523元，中心0.20降0.05。DA三日小正偏差保留0.40。',[
 ('gain = np.array([0.20, 0.40, 0.05],float)','gain = np.array([0.05, 0.40, 0.05],float)'),
 ('np.array([0.05, 0.12, 0.15],float)*(block-pooled)','np.array([0.05, 0.12, 0.25],float)*(block-pooled)'),
 ('joint = joint*np.array([0.30, 0.3, 0.95],float)','joint = joint*np.array([0.20, 0.3, 1.05],float)'),
 ('np.array([0.3, 0.2],float),0.5*w','np.array([0.20, 0.20],float),0.60*w')])

submit(48, True,
 'RT日均26.299/-30.188/-69.883且第二块-68.226，但当前敏感性仅1204.402元；保留原预测质量0.45，仅把RT中心0.15升0.25、块增益0.20升0.30。DA三日均正且敏感性3025.220元，DA中心0.50升0.65。Q日均近0保持0.03。',[
 ('gain = np.array([0.03, 0.50, 0.15],float)','gain = np.array([0.03, 0.65, 0.25],float)'),
 ('np.array([0.03, 0.08, 0.20],float)*(block-pooled)','np.array([0.03, 0.08, 0.30],float)*(block-pooled)')])

submit(49, False,
 'DA三日8.887/6.128/7.365稳定且归因7017.527元，保留0.95。RT三日-11.630/-29.032/-9.184均负且归因4683.905元，将RT中心0.25升0.45、样本幅度0.50降0.40，偏向稳定水平估计。Q日均不稳且归因-424.630元，保持弱中心并将Q样本0.25降0.15。',[
 ('gain = np.array([0.01, 0.95, 0.25],float)','gain = np.array([0.01, 0.95, 0.45],float)'),
 ('joint = joint*np.array([0.25, 0.2, 0.50],float)','joint = joint*np.array([0.15, 0.2, 0.40],float)')])

submit(50, False,
 'RT三日-53.854/-53.521/-101.226且末块-127.050，归因84412.084元，中心0.55升0.80、块增益0.35、共同收缩分母1.3降0.8。DA三日正但递减且归因-3843.826元，保持正校准方向而增益0.40降0.25。Q日均变号，中心0.20降0.05；联合RT0.95保留。',[
 ('gain = np.array([0.20, 0.40, 0.55],float)','gain = np.array([0.05, 0.25, 0.80],float)'),
 ('np.array([0.12, 0.15, 0.25],float)*(block-pooled)','np.array([0.08, 0.10, 0.35],float)*(block-pooled)'),
 ('center = current + n/(n+1.3)*delta','center = current + n/(n+0.8)*delta')])
