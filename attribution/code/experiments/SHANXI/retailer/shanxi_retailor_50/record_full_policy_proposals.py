"""Persist explicit submitted code changes; no data-driven authoring rules."""
import ast
from datetime import datetime
from zoneinfo import ZoneInfo
from run_full_policy_replay import folder,jwrite


def record(branch,week,sid,evidence,edits=(),body=None,source_kind='previous_strategy.py'):
    dest=folder(branch,sid,week)
    assert (dest/'agent_input.json').exists()
    if body is None:
        source=(dest/source_kind).read_text()
        for before,after in edits:
            assert before in source,(branch,week,sid,before)
            source=source.replace(before,after)
    else:
        source='import numpy as np\nfrom full_replay_support import inputs, expected_cap, expected_two_price, fixed, safe_ratio\n\ndef solve_strategy(params):\n    current,hf,ha,upper=inputs(params)\n    if not len(hf): return fixed(params)\n'
        source+=''.join('    '+line+'\n' if line else '\n' for line in body.strip().splitlines())
    ast.parse(source)
    assert source!=(dest/source_kind).read_text(),'Each proposed change must modify executable source'
    target=dest/'proposal.py'
    if target.exists():
        assert target.read_text()==source,'No economic re-proposal';return
    target.write_text(source)
    title=evidence.split('；')[0]
    jwrite(dest/'agent_decision.json',dict(author='Saved policy submission',
        recorded_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),scenario_id=sid,branch=branch,week=week,
        title=title,evidence_and_modification_summary=evidence,
        output_type='Concise evidence and code-change summary',source='proposal.py',source_kind=source_kind,
        proposal_count=1,external_api_calls=0,context_is_blinded=False,
        this_replay_validation_scores_seen_before_submission=False,this_replay_scoring_week_results_seen_before_submission=False))
    (dest/'strategy_modification.txt').write_text(evidence+'\n\n仅使用本周前3天历史信息提出这一份修改；后4天验收不通过回退固定策略，不依据验收或未来利润重新提案。\n')
