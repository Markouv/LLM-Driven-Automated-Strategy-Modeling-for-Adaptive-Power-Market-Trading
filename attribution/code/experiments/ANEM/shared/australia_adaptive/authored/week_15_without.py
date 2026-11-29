from engine import record,folder
s=(folder('thermal','without_attribution',15)/'previous_strategy.py').read_text()
assert '.85,axis=0' in s
s=s.replace('.85,axis=0','.95,axis=0').replace('[.5,.5,.65,.95]','[.5,.5,.75,.95]')
record('thermal','without_attribution',15,s,'夜间原始低估736.65但历史轮廓后仅高估9.71，修正有效；下午转为低估21.86，MAE42.37，第三日原始偏差85.42。','保持夜间及前半日规则，下午上限从历史85%分位放宽到95%，新校准权重提高至75%。','下午变化由单日贡献较多，放宽幅度受历史范围约束。')
s=(folder('battery','without_attribution',15)/'previous_strategy.py').read_text()
assert '.85,axis=0' in s
s=s.replace('.85,axis=0','.95,axis=0').replace('[.5,.5,.65,.9]','[.5,.5,.75,.9]')
record('battery','without_attribution',15,s,'夜间有效均值误差4.64，下午低估22.51且第三日利润910；能量收入1.52万约等于循环成本1.55万。','保留风险/循环偏好及夜间轮廓，放宽下午预测上尾并提高局部校准权重。','单日利润较低未证明原因，修改主要依据观察到的下午误差。')
