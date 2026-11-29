"""Record one explicit proposal-based proposal; never search or evaluate profits."""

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

import ast
Path = _workspace.WorkspacePath
import numpy as np

from policy_support import load_policy, construct
from run_experiment import (BRANCHES, OUT, folder, data, day_values, history_values,
                            week_bounds, jwrite, now, read)


def record(branch,week,sid,evidence,source,*,expected_effect,uncertainty,
           source_kind='previous_strategy.py',author='Saved policy submission',
           source_kind_reason=None):
    if branch not in BRANCHES or not 1<=sid<=50: raise ValueError('Invalid case')
    dest=folder(branch,sid,week)
    if not (dest/'agent_input.json').exists(): raise RuntimeError('Prepare past-only author packet first')
    if source_kind not in ('previous_strategy.py','previous_proposal.py'): raise ValueError('Unknown parent')
    if source_kind=='previous_proposal.py' and not source_kind_reason:
        raise ValueError('Continuing a rejected proposal needs an explicit reason')
    tree=ast.parse(source)
    if not any(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name=='build_distribution' for n in tree.body):
        raise ValueError('Complete executable build_distribution function required')
    previous=(dest/source_kind).read_text()
    if ast.dump(ast.parse(previous),include_attributes=False)==ast.dump(tree,include_attributes=False):
        raise ValueError('A strategy modification must change executable code, not only comments')
    target=dest/'proposal.py'
    if target.exists():
        if target.read_text()!=source: raise RuntimeError('One proposal only: economic re-proposals are not allowed')
        if (dest/'agent_decision.json').exists(): return target
    if (OUT/'frozen_weeks'/f'week_{week:02d}.json').exists():
        raise RuntimeError('Week already frozen')
    for name,value in [('evidence',evidence),('expected_effect',expected_effect),('uncertainty',uncertainty)]:
        if not isinstance(value,str) or not value.strip(): raise ValueError(f'{name} must be stated')
    # The preflight only constructs distributions for the three already-known days.
    # It does not solve a market model, reveal validation or calculate candidate profit.
    tmp=dest/'proposal_preflight.py';tmp.write_text(source)
    try:
        policy=load_policy(tmp);f,a,_=data(sid);start,_=week_bounds(week)
        counts=[]
        for d in range(start-7,start-4):
            dist=construct(policy,day_values(f,d),history_values(f,d),history_values(a,d))
            counts.append(len(dist['weights']))
    except Exception:
        # Keep failed source as a technical trace; it was not an evaluated candidate.
        errors=dest/'technical_preflight';errors.mkdir(exist_ok=True)
        tmp.replace(errors/f'attempt_{len(list(errors.glob("*.py")))+1:02d}.py')
        raise
    tmp.replace(target)
    packet=read(dest/'agent_input.json')
    jwrite(dest/'agent_decision.json',dict(author=author,recorded_at=now(),scenario_id=sid,
        branch=branch,week=week,source_kind=source_kind,source_kind_reason=source_kind_reason,
        evidence=evidence,expected_effect=expected_effect,uncertainty=uncertainty,
        source='proposal.py',proposal_count=1,external_api_calls=0,
        information_end=packet['proposal_information_end'],
        validation_scores_seen_before_submission=False,scoring_results_seen_before_submission=False,
        opposite_branch_results_seen=False,preflight_internal_scenario_counts=counts,
        context_note='Separate branch author instructed to read only assigned reasoning packets; not an OS-enforced blind sandbox'))
    (dest/'strategy_modification.txt').write_text(
        f'场景{sid:03d} 第{week}周 {branch}\n证据与修改：{evidence}\n'
        f'预期作用：{expected_effect}\n不确定性：{uncertainty}\n'
        '每场景每周每分支仅这一份提案；后4天验收失败则回退固定策略，不依据收益重新提案。\n')
    return target
