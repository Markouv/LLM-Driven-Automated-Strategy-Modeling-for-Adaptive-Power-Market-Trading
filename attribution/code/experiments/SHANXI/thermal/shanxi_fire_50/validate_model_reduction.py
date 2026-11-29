"""Technical verification only: exact optimization reductions, no experiment.

Run from the repository root with Python 3.11 and the local Gurobi license.
This never calls a network or a model API.  It writes a separate technical
review artifact and leaves previous experimental results untouched.
"""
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


import argparse
import itertools
import json
Path = _workspace.WorkspacePath
import time

import numpy as np

try:
    from . import model
except ImportError:
    import model


PROOF = """Exact expected-profit optimization reduction for the common Fire model

The complete allowed action domain has ten nondecreasing all-day bids, each on
the 0.01 CNY lattice from 0 to 1500, and any legal online prefix 1..16 or 24.
Reserve capacities are fixed to zero by the user-confirmed model convention.
This convention is separate from the following mathematical reductions.

1. Frequency participation.  For every fully online frequency period, choosing
participation adds nonnegative participation and compensation income, with no
cost or change to dispatch under the zero-reserve convention.  Thus it weakly
increases every scenario profit.  It is valid for both the mean and lower-tail
profit CVaR objective.  A period not fully online cannot participate.

2. Expected-profit curve dominance.  Fix one legal commitment.  From any ordered
ten-step curve, construct ten flat curves, one at each of its component bids.
At an ordinary hour let k be the number of accepted original steps and a=k/10.
The flat curves have k outputs of 300 and 10-k outputs of 90.  Their mean output
is the original output, 90+210a.  DA and RT energy revenues are affine in that
output, so their mean is unchanged.  Fuel and no-load cost do not depend on the
quote because online delivery Q is an observed/forecast proxy, with 90<=Q<=300.

If Q exceeds original dispatch, the unaccepted flat quotes are no lower than
the original first unaccepted quote.  Their upward compensation unit price is
therefore no smaller.  Mean upward deviation exceeds the original deviation
by a*(300-Q), which is nonnegative.  If original dispatch exceeds Q, accepted
flat quotes are no higher than the original marginal quote, so their downward
compensation unit price is no smaller.  Mean downward deviation exceeds the
original deviation by (1-a)*(Q-90), also nonnegative.  At k=0 or k=10 the same
ordering applies.  A zero participation multiplier preserves each inequality.

At the mandatory pre-shutdown hour, all dispatch is 90 and the original
marginal quote is the first bid.  Every flat quote is at least that bid; only
an upward deviation is possible, so its compensation does not decrease.
All other hours are offline or obey the preceding ordinary-hour argument.
Hence mean profit of the ten flat curves dominates the original curve profit
for every joint Q/DA/RT realization.  Taking scenario expectations shows that
at least one flat curve has expected profit no lower than the original curve.
Because flat curves are themselves allowed ten-step curves, optimizing them
and the 17 commitments yields the full-domain expected-profit optimum exactly.
This is not a fixed top-bid or fixed commitment policy approximation.

3. Exact cent-price representatives.  A flat quote changes its accepted status
only between its last accepted cent and the next cent.  The floor of
(DA-0.01+1e-9)/0.01 is only a numerical estimate: the common helper checks that
cent and the adjacent cent using the unchanged ordered floating expression
DA-bid+1e-9>=0.01 and adjusts the estimate until both sides agree.  This avoids
rearrangement errors at IEEE floating-point boundaries.  Between these
jumps compensation is piecewise affine, with possible knots RT, 0.85*332 and
1.2*332 CNY/MWh.  Retain both integer sides of each jump, floor and ceil cents
of each knot, and 0 and 150000 cents.  In each remaining integer interval the
expected payoff is affine, whose maximum occurs at an endpoint.  The union
therefore represents the optimum over every one of the 150001 cent prices.
This remains valid for negative or above-ceiling DA/RT outcome prices.

4. Gurobi and ties.  Each exact representative and commitment has a calculated
profit coefficient.  Gurobi maximizes the linear objective with one binary
action selected.  It reports OPTIMAL, objective bound and gap.  For primary
ties within 1e-7 CNY a second Gurobi solve chooses the lowest common quote,
then the longest online prefix; it does not inspect actual future outcomes.
Independent settlement reconstructs the chosen objective after optimization.

5. Scope restriction.  A concave lower-tail profit CVaR can reward a diversified
payoff across scenarios.  The mean of ten profits dominating the original
profit does not imply that one flat curve dominates its CVaR.  Therefore any
positive risk weight and multiple outcomes use the full ten-dimensional cent
MILP.  Its warm start is the mean-profit optimum, and the mean-optimal bound
is a valid CVaR-objective upper bound, but its action domain is not restricted.
For a single outcome CVaR equals that outcome's profit, so the exact flat
reduction is again valid for any risk weight.
"""


def run(output_dir: Path):
    output_dir.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(20261124)
    started=time.perf_counter();max_table_error=0.;dominance_min=np.inf
    checked=0
    for repeat in range(80):
        q=rng.uniform(90,300,(24,));q[:2]=[90,300]
        da=rng.uniform(-100,1800,(24,));rt=rng.uniform(-100,1800,(24,))
        actual=np.column_stack([q,da,rt])
        quotes=np.sort(rng.integers(0,150001,size=10))*.01
        length=model.ONLINE_LENGTHS[repeat%17]
        mixed=model._decision(quotes,length)
        original=model.settle(mixed,actual)['profit']
        flats=[model.settle(model._decision(np.repeat(c,10),length),actual)['profit'] for c in quotes]
        dominance_min=min(dominance_min,float(np.mean(flats)-original))
        if np.mean(flats)<original-1e-7:raise AssertionError('Flat mean dominance counterexample')
        table=model._flat_profit_table(actual[None],quotes)
        for j,c in enumerate(quotes):
            for h,online in enumerate(model.ONLINE_LENGTHS):
                independent=model.settle(model._decision(np.repeat(c,10),online),actual)['profit']
                max_table_error=max(max_table_error,abs(independent-table[j,h,0]));checked+=1
    if max_table_error>1e-7:raise AssertionError('Coefficient table differs from executable settlement')

    # Exhaust all 150001 allowed prices on non-grid, negative and above-ceiling
    # synthetic outcomes; brute force is a validation oracle, not the solver.
    grid_outcomes=np.stack([
        np.column_stack([rng.uniform(90,300,24),rng.uniform(-50,1700,24),rng.uniform(-50,1700,24)])
        for _ in range(3)])
    grid_outcomes[0,0]=[90,282.205,398.405]
    grid_outcomes[1,1]=[300,1500.01,-.005]
    grid_outcomes[2,2]=[200,-.005,1500.005]
    weights=np.array([.2,.3,.5]);exhaustive_best=-np.inf
    for begin in range(0,150001,1000):
        prices=np.arange(begin,min(begin+1000,150001))*.01
        exhaustive_best=max(exhaustive_best,float((model._flat_profit_table(grid_outcomes,prices)@weights).max()))
    result=model.optimize(grid_outcomes,weights)
    lattice_error=float(result['internal_objective']-exhaustive_best)
    if abs(lattice_error)>1e-6:raise AssertionError('Representative set misses full-lattice optimum')

    # Small complete curve domain: all ordered ten-step curves on four prices.
    small_prices=np.array([0.,282.2,398.4,1500.])
    exhaustive_curve_best=-np.inf;curves=0
    for idx in itertools.combinations_with_replacement(range(len(small_prices)),10):
        quote=small_prices[list(idx)]
        for length in (1,6,12,16,24):
            decision=model._decision(quote,length)
            profit=sum(w*model.settle(decision,a)['profit'] for w,a in zip(weights,grid_outcomes))
            exhaustive_curve_best=max(exhaustive_curve_best,profit);curves+=1
    flat_on_small=float((model._flat_profit_table(grid_outcomes,small_prices)@weights).max())
    if exhaustive_curve_best>flat_on_small+1e-7:raise AssertionError('A stepped curve beats all flat curves in expectation')

    # Multi-outcome CVaR goes through the complete native MILP.  A one-outcome
    # CVaR request may safely use the exact reduction but keeps its risk record.
    risk_outcomes=np.array([np.tile([200,100,450],(24,1)),np.tile([200,500,100],(24,1))],float)
    risk_result=model.optimize(risk_outcomes,[.5,.5],dict(risk_aversion=.5,risk_alpha=.5,time_limit=30))
    one_risk=model.optimize(risk_outcomes[:1],options=dict(risk_aversion=.8,risk_alpha=.95))
    if 'Complete ten-bid' not in risk_result['certificate']['formulation']:
        raise AssertionError('Multiscenario CVaR incorrectly used expectation-only reduction')
    if one_risk['certificate']['risk_aversion']!=.8:raise AssertionError('Risk request was not retained')
    if abs(risk_result['internal_objective']-365675.)>1e-6:raise AssertionError('CVaR hand-check changed')

    report=dict(model_version=model.MODEL_VERSION,seed=20261124,
        coefficient_settlement_cases=checked,max_coefficient_settlement_error_cny=max_table_error,
        random_dominance_cases=80,minimum_average_flat_profit_minus_curve_cny=dominance_min,
        exhaustive_flat_prices=150001,exhaustive_flat_commitments=17,
        exact_representative_lattice_difference_cny=lattice_error,
        exhaustive_small_domain_curve_commitments=curves,
        small_domain_curve_best_cny=exhaustive_curve_best,small_domain_flat_best_cny=flat_on_small,
        full_lattice_certificate=result['certificate'],multi_outcome_cvar_certificate=risk_result['certificate'],
        single_outcome_cvar_certificate=one_risk['certificate'],
        runtime_seconds=time.perf_counter()-started,passed=True)
    (output_dir/'optimization_reduction_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    (output_dir/'optimization_reduction_proof.txt').write_text(PROOF)
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output-dir',type=Path,
        default=Path(_workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation')))
    run(parser.parse_args().output_dir)
