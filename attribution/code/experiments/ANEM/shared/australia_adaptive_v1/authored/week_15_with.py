from engine import record,folder
s=(folder('thermal','with_attribution',15)/'previous_strategy.py').read_text()
anchor='    old=baseline_scenarios.mean(0);'
assert anchor in s
s=s.replace(anchor,'    target[12:36]=np.clip(target[12:36],np.quantile(history_actuals[-3:,12:36],.1,axis=0),np.quantile(history_actuals[-3:,12:36],.9,axis=0))\n'+anchor)
record('thermal','with_attribution',15,s,'上午、下午净归因2.44万、2.77万，主要来自成本减少7.64万、2.87万；当前有效高估约8至9，夜间贡献仅1214。','保留既有模型，将06—18时历史估值范围进一步约束到最近3天，减少较早高价格状态的滞后；夜间不变。','更短范围可能忽略新峰值，只增加一条局部校准规则。')
s=(folder('battery','with_attribution',15)/'previous_strategy.py').read_text()
assert '[:,36:],.25' in s and '[.2,.4,.75,1.]' in s
s=s.replace('[:,36:],.25','[:,36:],.2').replace('[.2,.4,.75,1.]','[.2,.4,.85,1.]')
record('battery','with_attribution',15,s,'下午归因2407，能量、调频和循环成本均改善；夜间归因1388但平均已高估10.26。','提高下午校准权重到85%，夜间历史下端从25%轻降至20%分位，保留循环规划惩罚。','修改幅度有限，避免因一个周次过度改变已有效的夜间校准。')
