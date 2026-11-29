from engine import record,folder
s=(folder('thermal','with_attribution',20)/'previous_strategy.py').read_text()
s=s.replace('[.05,.05,.4,.5]','[.25,.45,.25,.05]').replace('[.05,.05,.75,1.]','[.7,.9,.8,1.]')
old='target=.75*(forecast+w@e)+.25*(w@history_actuals)';assert old in s
s=s.replace(old,'target=.85*(forecast+.6*(w@e)+.4*np.median(e[-3:],axis=0))+.15*(w@history_actuals)')
record('thermal','with_attribution',20,s,'归因重点转到上午10.35万、凌晨5.76万、下午6.92万；夜间仅1924。前半日收益主要来自减少过度出力成本。','更新预测相似度的经济时段权重，明显增强前半日校准，并将近期残差融入中心估计，降低旧价格轮廓滞后。','权重变化会影响整个历史分布，不能声称只改变单个出力时段。')
s=(folder('battery','with_attribution',20)/'previous_strategy.py').read_text()
s=s.replace('[.03,.03,.48,.46]','[.03,.2,.35,.42]').replace('[.1,.1,1.,1.]','[.1,.6,1.,1.]')
old='target=.6*(forecast+w@e)+.4*(w@history_actuals)';assert old in s
s=s.replace(old,'target=.75*(forecast+.6*(w@e)+.4*np.median(e[-3:],axis=0))+.25*(w@history_actuals)').replace("'throughput_premium':1.","'throughput_premium':1.5")
record('battery','with_attribution',20,s,'夜间4756、下午3676、上午1947，上午主要改善调频收入；凌晨为负559，夜间可节约1956循环成本。','保留凌晨弱改动，增加上午相似度及校准权重，融合近期误差，循环规划附加价由1增至1.5。','额外成本仅用于规划，不改变实际成本统计，负归因保留。')
