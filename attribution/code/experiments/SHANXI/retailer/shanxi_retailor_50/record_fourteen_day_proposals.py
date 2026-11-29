"""Write an proposal generator's explicit case-specific proposal, without selecting one."""
from datetime import datetime
from zoneinfo import ZoneInfo
from audit_full_policy_replay import checked_policy, require, write_json
from run_fourteen_day_policy_experiment import folder


def record(branch,week,sid,evidence,edits=(),body=None,source_kind='previous_strategy.py'):
    dest=folder(branch,sid,week)
    require((dest/'authoring_ready.json').exists(),'Prepared six-day author packet required')
    require(source_kind in ('previous_strategy.py','previous_proposal.py'),'Explicit inherited source')
    if body is None:
        source=(dest/source_kind).read_text()
        for before,after in edits:
            require(before in source,f'Missing edit anchor: {sid}, {before}')
            source=source.replace(before,after)
    else:
        source='import numpy as np\nfrom full_replay_support import inputs, expected_cap, expected_two_price, fixed, safe_ratio\n\ndef solve_strategy(params):\n    current,hf,ha,upper=inputs(params)\n    if not len(hf): return fixed(params)\n'
        source+=''.join('    '+line+'\n' if line else '\n' for line in body.strip().splitlines())
    _,tree=checked_policy(source);_,prior=checked_policy((dest/source_kind).read_text())
    require(tree!=prior,'Proposal must change executable arithmetic, not only comments')
    target=dest/'proposal.py'
    if target.exists():
        require(target.read_text()==source,'No post-submission economic re-proposal')
        if (dest/'agent_decision.json').exists() and (dest/'strategy_modification.txt').exists():return
    target.write_text(source)
    write_json(dest/'agent_decision.json',dict(author='Submitted policy; case-specific historical packet',
        recorded_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),scenario_id=sid,branch=branch,week=week,
        title=evidence.split('；')[0],evidence_and_modification_summary=evidence,
        output_type='Explicit case-specific executable policy and concise justification',source='proposal.py',source_kind=source_kind,
        proposal_count=1,external_api_calls=0,context_is_blinded=False,
        explicit_design_history_days=6,author_context_reset_each_week=True,
        this_replay_validation_scores_seen_before_submission=False,this_replay_scoring_week_results_seen_before_submission=False))
    (dest/'strategy_modification.txt').write_text(evidence+'\n\n仅读取本案目标历史6天和截至推理截止日可知的自有前版代码（w−2）；后8天验收不通过回退固定策略。诊断与验收校准用本14天窗口内此前0—5、6—13天，部署用此前7天。不根据验收或未来利润重新提交。\n')
