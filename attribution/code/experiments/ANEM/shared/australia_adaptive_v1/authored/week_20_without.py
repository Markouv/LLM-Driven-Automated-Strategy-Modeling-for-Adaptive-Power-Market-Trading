from engine import record,folder
s=(folder('thermal','without_attribution',20)/'previous_strategy.py').read_text()
assert 'forecast+w@e' in s and '[.2,.4,.5,.9]' in s
s=s.replace('forecast+w@e','forecast+.6*(w@e)+.4*np.median(e[-3:],axis=0)').replace('[.2,.4,.5,.9]','[.65,.75,.8,1.]')
record('thermal','without_attribution',20,s,'相似度加权策略已通过，但四时段仍全为高估，均值15.41、20.52、43.47、63.17；此前3天误差方向较一致。','保留相似度历史权重，校准中心加入40%最近3天中位残差，并提高向校准中心移动的比例。','增强修正可能在状态反转时过度调整，只有一次验收机会。')
s=(folder('battery','without_attribution',20)/'previous_strategy.py').read_text()
assert 'target=.6*(forecast+w@e)+.4*(w@history_actuals)' in s
s=s.replace('target=.6*(forecast+w@e)+.4*(w@history_actuals)','target=.8*(forecast+.5*(w@e)+.5*np.median(e[-3:],axis=0))+.2*(w@history_actuals)')
s=s.replace('[.2,.4,.65,1.]','[.6,.75,.85,1.]')
record('battery','without_attribution',20,s,'四时段均高估16至40，已部署相似度方案保留了过多旧价格水平；凌晨和上午方向三日稳定。','降低直接历史价格轮廓占比，融合近期残差并加强前半日校准，风险及循环偏好保持。','减少历史轮廓可能增加原预测噪声，保留范围限制。')
