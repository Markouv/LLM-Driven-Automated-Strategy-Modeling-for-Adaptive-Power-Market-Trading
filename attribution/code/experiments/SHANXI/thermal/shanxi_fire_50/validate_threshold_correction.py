"""Preserve and verify the numerical threshold correction; no formal runs."""
from __future__ import annotations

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


import importlib.util
import json
Path = _workspace.WorkspacePath

import numpy as np

try:
    from . import model
    from .validate_model_reduction import PROOF
except ImportError:
    import model
    from validate_model_reduction import PROOF


def main():
    target=Path(_workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation/threshold_correction'))
    target.mkdir(parents=True,exist_ok=True)
    before=target/'model_before_threshold_correction.py'
    if not before.exists():raise FileNotFoundError('Preserved pre-correction model is required')
    spec=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], 'fire_before_threshold_correction',before)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    actual=np.tile([200.,0.,0.],(24,1));actual[:6,1]=398.409999999;actual[:6,2]=100.
    old_result=old.optimize(actual)
    new_result=model.optimize(actual)
    native_result=model._optimize_full_curve(actual,options={'time_limit':30})
    brute_best=-np.inf
    for begin in range(0,150001,1000):
        prices=np.arange(begin,min(begin+1000,150001))*.01
        brute_best=max(brute_best,float(model._flat_profit_table(actual[None],prices).max()))
    expected=244701.04999841
    if abs(brute_best-expected)>1e-6:raise AssertionError('Hand-computed counterexample changed')
    if abs(new_result['internal_objective']-brute_best)>1e-6:raise AssertionError('New fast solver misses counterexample optimum')
    if abs(native_result['internal_objective']-brute_best)>1e-6:raise AssertionError('Native and executable clearing disagree')
    threshold=model.clearing_threshold_cents(actual[:6,1])
    if not np.all(threshold==39839):raise AssertionError('The corrected last accepted cent should be 39839')
    correction=dict(
        issue='Algebraically reordered floating-point floor can disagree with the original clearing predicate at an exact boundary',
        scope='Numerical consistency only; no change to price tick, epsilon, model, settlement, strategy budgets or real-outcome tie rules',
        unchanged_market_predicate='DA - bid + 1e-9 >= 0.01, evaluated in that order',
        corrected_algorithm='Estimate the last accepted cent, then verify and adjust it and its adjacent cent using the original predicate',
        affected_implementation=['exact_flat_price_cents','native MILP price book'],
        shared_predicate_users=['clear','flat profit coefficients','clearing_threshold_cents'],
        counterexample=dict(Q=200.,DA_first_6_hours=398.409999999,RT_first_6_hours=100.,DA_RT_remaining_hours=0.,
            old_candidates=old.exact_flat_price_cents(actual[None]).tolist(),
            corrected_candidates=model.exact_flat_price_cents(actual[None]).tolist(),
            old_fast_objective_cny=old_result['internal_objective'],
            corrected_fast_objective_cny=new_result['internal_objective'],
            native_full_curve_objective_cny=native_result['internal_objective'],
            exhaustive_150001_prices_17_commitments_objective_cny=brute_best,
            lost_profit_before_correction_cny=brute_best-old_result['internal_objective'],
            corrected_quote=new_result['c_E'],corrected_online_hours=new_result['online_hours']),
        old_fast_certificate=old_result['certificate'],corrected_fast_certificate=new_result['certificate'],
        corrected_native_certificate=native_result['certificate'],passed=True)
    (target/'technical_correction.json').write_text(json.dumps(correction,ensure_ascii=False,indent=2)+'\n')
    (target/'technical_correction.txt').write_text(
        'Numerical threshold correction, before formal restart\n\n'
        'The original real clearing expression DA-bid+1e-9>=0.01 remains unchanged. '
        'An algebraically reordered floor was not identical at some floating-point boundaries. '
        'At DA=398.409999999 the floor incorrectly classified 398.40 as accepted, while real clearing accepted at most 398.39. '
        'This omitted a complete-price representative and could also make the native MILP disagree with real clearing.\n\n'
        'The corrected helper first estimates an integer-cent threshold, then verifies and adjusts the threshold and its adjacent cent '
        'using the unchanged ordered predicate. Both exact representative generation and the native MILP use it. '
        'Real clearing and coefficient calculation call the same original predicate. No physical, financial, risk or market epsilon rule changed.\n\n'
        f'Preserved artificial counterexample: old fast profit {old_result["internal_objective"]:.8f} CNY; '
        f'corrected fast {new_result["internal_objective"]:.8f}; full native MILP {native_result["internal_objective"]:.8f}; '
        f'all 150001 cent prices and 17 commitments {brute_best:.8f}. '
        'Corrected optimum: six hours online, all ten bids 398.39.\n\n'
        'The pre-correction source is preserved beside this report. Partially executed formal work is archived by the controller; '
        'the corrected formal experiment must begin from zero and use a fresh source snapshot.\n')
    proof=target.parent/'optimization_reduction_proof.txt'
    old_proof=target/'optimization_reduction_proof_before_correction.txt'
    if proof.exists() and not old_proof.exists():old_proof.write_text(proof.read_text())
    proof.write_text(PROOF)
    print(json.dumps(correction,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
