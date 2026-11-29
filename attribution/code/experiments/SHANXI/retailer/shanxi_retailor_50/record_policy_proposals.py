"""Persist explicitly written proposal generator responses; never infer a policy from data."""
import ast
from datetime import datetime
from zoneinfo import ZoneInfo
from run_policy_replay import folder,jwrite

HEADER='import numpy as np\nfrom policy_replay_support import inputs, expected_cap, expected_two_price, fixed\n\n'


def record(branch,week,sid,title,evidence,body):
    dest=folder(branch,sid,week)
    assert (dest/'agent_input.json').exists()
    target=dest/'proposal.py'
    source=HEADER+'def solve_strategy(params):\n    current,hf,ha,upper=inputs(params)\n    if not len(hf): return fixed(params)\n'+''.join('    '+line+'\n' if line else '\n' for line in body.strip().splitlines())
    ast.parse(source)
    if target.exists():
        assert target.read_text()==source,'A submitted strategy cannot be economically revised'
        return
    target.write_text(source)
    jwrite(dest/'agent_decision.json',dict(author='Saved policy submission',recorded_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        scenario_id=sid,week=week,branch=branch,title=title,
        evidence_and_modification_summary=evidence,
        output_type='Concise decision justification and authored source, not a private reasoning transcript',
        source='proposal.py',proposal_count=1,external_api_calls=0,
        this_replay_validation_scores_seen_before_submission=False,this_replay_scoring_week_results_seen_before_submission=False,
        context_is_blinded=False))
    (dest/'strategy_modification.txt').write_text(title+'\n'+evidence+'\n\n'+
        '每日参数只根据当时已经结算的最近7天重新估计。原始负荷预测决定申报上限，真实结算规则不变。\n'+
        '本次只提交上述一份代码。后4天历史验证不通过即回退固定策略，不按利润重新提案。\n')
    print(f'recorded {branch} week {week} scenario {sid:03d}')


def amend(branch,week,sid,title,evidence,edits):
    """Apply explicitly submitted edits to this branch's deployed source."""
    source=(folder(branch,sid,week)/'previous_strategy.py').read_text()
    for before,after in edits:
        assert before in source,(sid,week,before)
        source=source.replace(before,after)
    preamble='def solve_strategy(params):\n    current,hf,ha,upper=inputs(params)\n    if not len(hf): return fixed(params)\n'
    assert preamble in source,'A fallback-fixed case requires a fresh authored body'
    body='\n'.join(line[4:] if line.startswith('    ') else line for line in source.split(preamble,1)[1].splitlines())
    record(branch,week,sid,title,evidence,body)
