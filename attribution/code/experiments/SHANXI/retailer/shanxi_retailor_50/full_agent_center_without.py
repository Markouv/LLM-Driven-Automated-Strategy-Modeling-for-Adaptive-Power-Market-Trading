"""Text-only recorder for explicit Agent-authored center expressions.
No observations are loaded, no methods or coefficients are selected here.
Joint outcome deviations, weights and price controls are retained unless an
explicit per-case source edit is supplied by the Agent.
"""
import re
from record_full_agent_proposals import record
from run_full_agent_replay import folder

def center(week,sid,evidence,fields,edits=(),source_kind='previous_strategy.py'):
    original=(folder('without_attribution',sid,week)/source_kind).read_text()
    # Reject a mere reordering of unchanged independent center assignments.
    targets={field:(f'current[None,:,0]*({expr})' if field==0 else f'current[None,:,{field}]+({expr})') for field,expr in fields.items()}
    assert edits or any(f'x[:,:,{field}]=x[:,:,{field}]-x[:,:,{field}].mean(0)+{target}' not in original for field,target in targets.items()), 'At least one explicit center or joint-model expression must change'
    source=original
    for before,after in edits:
        assert before in source
        source=source.replace(before,after)
    anchor='    return expected_two_price'
    assert anchor in source
    if '    # Explicit center statistics\n' not in source:
        stat='''    # Explicit center statistics
    cr=safe_ratio(ha[:,:,0],hf[:,:,0]);ce=ha-hf
    L=cr.mean();LD=cr.mean(1);LB=np.repeat(cr.reshape(len(hf),4,6).mean((0,2)),6)
    P=ce.mean((0,1));PD=ce.mean(1);PB=np.repeat(ce.reshape(len(hf),4,6,3).mean((0,2)),6,axis=0)
    LR=np.average(LD,weights=np.arange(1,len(hf)+1));PR=np.average(PD,axis=0,weights=np.arange(1,len(hf)+1))
'''
        source=source.replace(anchor,stat+anchor)
    for field,expr in fields.items():
        source=re.sub(r'    # Center '+str(field)+r' begin\n.*?    # Center '+str(field)+r' end\n','',source,flags=re.S)
        target=f'current[None,:,0]*({expr})' if field==0 else f'current[None,:,{field}]+({expr})'
        block=f'    # Center {field} begin\n    x[:,:,{field}]=x[:,:,{field}]-x[:,:,{field}].mean(0)+{target}\n    # Center {field} end\n'
        source=source.replace(anchor,block+anchor)
    record('without_attribution',week,sid,evidence+'；以明确中心赋值替换该变量的累积均值校正，其余设计按本案明示代码修改或保留。',edits=((original,source),),source_kind=source_kind)
