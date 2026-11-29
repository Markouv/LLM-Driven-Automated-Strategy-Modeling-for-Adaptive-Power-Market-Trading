"""Persist one explicit, case-specific proposal generator proposal; no strategy generation."""

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace

from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np
from io_utils import folder,require,write_json,read_json
from policy_support import checked_policy,evaluate_source

def record(branch,week,sid,evidence,edits=(),body=None,source_kind='previous_strategy.py'):
    dest=folder(branch,sid,week)
    require((dest/'authoring_ready.json').exists(),'Prepared historical packet required')
    require(source_kind in ('previous_strategy.py','previous_proposal.py'),'Eligible inherited source only')
    prior=(dest/source_kind).read_text()
    if body is None:
        source=prior
        for before,after in edits:
            require(before in source,f'Missing edit anchor for scene {sid}')
            source=source.replace(before,after)
    else:
        source='import numpy as np\nfrom policy_support import inputs, point, safe_ratio\n\ndef make_distribution(params):\n    current,hf,ha=inputs(params)\n    if not len(hf): return point(params)\n'
        source+=''.join('    '+line+'\n' if line else '\n' for line in body.strip().splitlines())
    _,tree=checked_policy(source);_,old=checked_policy(prior)
    require(tree!=old,'Proposal must change executable numerical policy')
    require(bool(evidence.strip()),'Individual evidence and modification required')
    # Interface-only checks use repeated permitted historical inputs.  They do
    # not solve a trading model, expose validation days, or rank alternatives.
    with _workspace.mapped_call(np.load, [0], dest/'proposal_inputs.npz',allow_pickle=False) as z:
        hf=z['forecast'];ha=z['actual']
    require(len(hf)==len(ha)==3,'Only the three authorized design days may be read')
    for length in range(8):
        ix=np.arange(length)%3
        evaluate_source(source,hf[-1],hf[ix],ha[ix])
    target=dest/'proposal.py'
    if target.exists():
        require(target.read_text()==source,'No economic re-proposal after submission')
        if (dest/'agent_decision.json').exists():return
    target.write_text(source)
    packet=read_json(dest/'agent_input.json')
    write_json(dest/'agent_decision.json',dict(author='Submitted policy',recorded_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        scenario_id=sid,branch=branch,week=week,evidence_and_modification_summary=evidence,source_kind=source_kind,
        proposal_count=1,external_api_calls=0,information_end=packet['proposal_information_end'],
        technical_history_lengths_checked=list(range(8)),technical_checks_use='repeated design-day inputs only; no optimizer or economics',
        validation_seen_before_submission=False,deployment_seen_before_submission=False),frozen=True)
    (dest/'strategy_modification.txt').write_text(evidence+'\n\n依据本案前三天历史；一份提案冻结后以四天历史验收，未通过回退固定策略。公共报价、物理、出清及真实结算规则不改；不按验收或未来利润重提。\n')
