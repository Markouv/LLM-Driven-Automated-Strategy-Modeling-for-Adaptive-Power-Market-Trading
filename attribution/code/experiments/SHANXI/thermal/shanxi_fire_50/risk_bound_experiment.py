"""Independent artificial-data prototype for full-domain mean/CVaR bounds.

This file does not change or replace the frozen common model.  Convex mixtures
are mathematical relaxations, never executable trading decisions.  Only the
flat lower-bound action is feasible.  No formal strategies, actual time-series
data, network service, or external model API are read by the CLI experiments.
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
import json
Path = _workspace.WorkspacePath
import time

import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    from . import model as common
except ImportError:
    import model as common


PROOF = """Independent technical prototype: valid risk-objective bounds

Scope.  This is a research prototype on artificial joint Q/DA/RT outcomes.  It
does not modify the frozen production solver or any formal experimental result.
Its convex mixtures are not submitted bids and are never settled as a policy.

Upper bound.  The established pointwise dominance proof states that each legal
ten-step curve, with commitment fixed, is dominated scenario by scenario by the
mean profit vector of its ten component-price flat curves.  Every integer-cent
flat profit vector is either retained at a complete physical breakpoint or is
an affine interpolation of the two adjacent retained endpoints.  Thus the
convex hull of all retained flat profit vectors contains a vector dominating
every legal original action.  Including several commitments in that hull only
enlarges this relaxation.  A mean/lower-tail-profit-CVaR objective is monotone
in every scenario profit, so maximizing it over this hull is a global upper
bound on the full ten-bid optimization.  Alternatively, maximizing a separate
hull LP for each legal commitment and taking the largest value is a tighter
valid upper bound because the original action has one fixed commitment.

Numerical upper certificate.  The LP's CVaR constraint duals supply a feasible
tail probability vector after projection to its nonnegative capped simplex.
It has total mass one and each scenario probability is at most its original
probability divided by the lower-tail mass.  Combining that vector with the
original probabilities using the requested risk weight yields nonnegative
effective probabilities.  For any profit vector, the requested CVaR objective
is no greater than its expectation under these effective probabilities.  The
largest such expectation over the retained flat vectors is therefore a valid
upper bound even if the LP probabilities require small numerical projection.
The prototype reports this directly recomputed dual-feasible bound, together
with the LP primal value, probabilities, primal mixture and residuals.  A small
floating summation allowance is added to the reported bound.

Lower bound.  Gurobi chooses a single flat action among the complete physical
breakpoints and legal commitments using its exact finite-distribution risk
objective.  The selected action is settled independently by the frozen common
environment, giving a feasible lower bound.  Physical breakpoints alone do
not necessarily contain the best flat CVaR action: scenario-profit crossings
may occur between them.  Nor does a flat action necessarily attain the full
ten-bid CVaR optimum.  Therefore this result is explicitly only a lower bound.

Closing the bounds.  If the certified upper minus independently settled lower
is at most the stated CNY tolerance, the feasible action is certified within
that tolerance of the full-domain risk optimum.  Otherwise these bounds cannot
replace the full MILP; they can only supply a feasible start and an upper bound.
In particular, a convex mixture itself is not a valid substitute for a quote.

Artificial counterexample.  Two opposite first-hour RT prices, and an otherwise
unprofitable day, make a ten-step hedge strictly better than all flat endpoint
actions.  Separate-commitment hulls close around the full MILP optimum but the
flat lower bound remains below it.  This tests that the prototype correctly
declines to skip the full solver when an executable action does not close the
bound.  Other cases test closure, uneven scenario weights, and seven joint
outcomes without inspecting any actual experimental path.
"""


def utilities(profits,weights,risk,alpha):
    """Exact weighted mean/lower-tail objective; profits are [actions,K]."""
    p=np.asarray(profits,dtype=float)
    if p.ndim==1:p=p[None,:]
    w=np.asarray(weights,dtype=float)
    order=np.argsort(p,axis=1,kind='stable')
    sorted_profit=np.take_along_axis(p,order,axis=1)
    sorted_weight=np.broadcast_to(w,p.shape)[np.arange(len(p))[:,None],order]
    previous=np.cumsum(sorted_weight,axis=1)-sorted_weight
    tail_mass=np.minimum(sorted_weight,np.maximum(0.,(1-alpha)-previous))
    lower=(tail_mass*sorted_profit).sum(axis=1)/(1-alpha)
    mean=p@w
    return (1-risk)*mean+risk*lower


def _project_tail_probability(raw,cap):
    """Project numerical duals into the CVaR envelope by mass adjustment."""
    cap=np.minimum(1.,np.asarray(cap,dtype=float))
    q=np.clip(np.asarray(raw,dtype=float),0.,cap)
    if not np.isfinite(q).all() or cap.sum()<1.-1e-12:
        raise ValueError('Invalid dual probability or CVaR envelope')
    missing=1.-float(q.sum())
    if missing>0:
        for i in np.argsort(-(cap-q),kind='stable'):
            added=min(missing,float(cap[i]-q[i]));q[i]+=added;missing-=added
            if missing<=0:break
    elif missing<0:
        for i in np.argsort(-q,kind='stable'):
            removed=min(-missing,float(q[i]));q[i]-=removed;missing+=removed
            if missing>=0:break
    residual=1.-float(q.sum())
    if residual:
        eligible=np.flatnonzero((q+residual>=0)&(q+residual<=cap))
        if len(eligible):q[int(eligible[0])]+=residual
    if abs(q.sum()-1)>2e-14 or np.any(q<0) or np.any(q>cap+2e-14):
        raise AssertionError('Cannot construct a feasible CVaR tail probability')
    return q


def convex_hull_upper(profits,weights,risk,alpha,label='all_commitments'):
    """Gurobi convex-hull LP plus a recomputed dual-feasible upper bound."""
    started=time.perf_counter();p=np.asarray(profits,dtype=float)
    w=np.asarray(weights,dtype=float);n,k=p.shape
    if not (0<risk<=1 and 0<alpha<1):raise ValueError('This prototype expects positive risk weight')
    scale=100000.;scaled=p/scale
    lp=gp.Model('fire_risk_hull_'+label,env=common.environment())
    lp.Params.OutputFlag=0;lp.Params.Threads=1;lp.Params.Method=1
    lp.Params.FeasibilityTol=1e-9;lp.Params.OptimalityTol=1e-9
    mixture=lp.addVars(n,lb=0.,name='convex_probability')
    variables=list(mixture.values())
    lp.addConstr(gp.quicksum(variables)==1.,name='mixture_total')
    eta=lp.addVar(lb=-GRB.INFINITY,name='tail_eta')
    shortfall=lp.addVars(k,lb=0.,name='tail_shortfall')
    profit=[gp.LinExpr(scaled[:,s].tolist(),variables) for s in range(k)]
    cvar_constraints=[lp.addConstr(shortfall[s]>=eta-profit[s],name=f'tail_{s}') for s in range(k)]
    mean=gp.quicksum(float(w[s])*profit[s] for s in range(k))
    tail=eta-gp.quicksum(float(w[s])*shortfall[s] for s in range(k))/(1-alpha)
    lp.setObjective((1-risk)*mean+risk*tail,GRB.MAXIMIZE)
    lp.update();build_seconds=time.perf_counter()-started;lp.optimize()
    if lp.Status!=GRB.OPTIMAL:
        status=int(lp.Status);lp.dispose();raise RuntimeError(f'Risk hull LP not optimal: {status}')
    raw_q=np.array([-constraint.Pi/risk for constraint in cvar_constraints])
    q=_project_tail_probability(raw_q,w/(1-alpha))
    effective=(1-risk)*w+risk*q
    exact_evaluations=p@effective
    # Covers ordinary double summation/probability residuals; this is a
    # numerical certificate with explicit residuals, not interval arithmetic.
    allowance=1e-7+64*np.finfo(float).eps*max(1.,float(np.max(np.abs(p))))*(k+2)
    upper=float(exact_evaluations.max())+allowance
    mass=np.array([v.X for v in variables])
    active=np.flatnonzero(mass>1e-9)
    vector=mass@p
    primal_utility=float(utilities(vector,w,risk,alpha)[0])
    report=dict(label=label,solver='Gurobi LP',status=int(lp.Status),optimal=True,
        lp_objective_cny=float(lp.ObjVal)*scale,
        primal_mixture_objective_cny=primal_utility,
        certified_upper_cny=upper,rounding_allowance_cny=allowance,
        raw_tail_probability=raw_q.tolist(),feasible_tail_probability=q.tolist(),
        effective_probability=effective.tolist(),dual_probability_adjustment_l1=float(np.abs(q-raw_q).sum()),
        tail_mass_residual=float(q.sum()-1),tail_cap_violation=float(np.maximum(q-w/(1-alpha),0).max()),
        probability_nonnegativity_violation=float(np.maximum(-q,0).max()),
        convex_mixture=[dict(action_index=int(i),weight=float(mass[i])) for i in active],
        mixture_scenario_profit_cny=vector.tolist(),mixture_mass_residual=float(mass.sum()-1),
        action_count=n,scenario_count=k,variable_count=int(lp.NumVars),constraint_count=int(lp.NumConstrs),
        constraint_violation=float(lp.ConstrVio),bound_violation=float(lp.BoundVio),
        solver_runtime_seconds=float(lp.Runtime),build_seconds=build_seconds,
        total_seconds=time.perf_counter()-started,
        decision_status='Convex mixture is only a mathematical relaxation and is never executed')
    if upper<primal_utility-1e-5:
        lp.dispose();raise AssertionError('Dual upper bound falls below LP feasible primal value')
    lp.dispose();return report


def flat_feasible_lower(arr,weights,prices,profit_table,risk,alpha):
    """Gurobi selects one actual flat curve; full ten-price optimum not claimed."""
    started=time.perf_counter();p=profit_table.reshape(-1,len(arr))
    coefficients=utilities(p,weights,risk,alpha)
    mip=gp.Model('fire_risk_flat_feasible',env=common.environment())
    mip.Params.OutputFlag=0;mip.Params.Threads=1;mip.Params.Seed=0
    mip.Params.MIPGap=0.;mip.Params.MIPGapAbs=1e-7
    choice=mip.addVars(len(p),vtype=GRB.BINARY,name='one_flat_action')
    variables=list(choice.values());mip.addConstr(gp.quicksum(variables)==1.)
    mip.setObjective(gp.LinExpr(coefficients.tolist(),variables),GRB.MAXIMIZE)
    mip.update();build_seconds=time.perf_counter()-started;mip.optimize()
    if mip.Status!=GRB.OPTIMAL:
        status=int(mip.Status);mip.dispose();raise RuntimeError(f'Flat lower model not optimal: {status}')
    selected=max(range(len(variables)),key=lambda i:variables[i].X)
    price_index,length_index=divmod(selected,len(common.ONLINE_LENGTHS))
    decision=common._decision(np.repeat(prices[price_index],10),common.ONLINE_LENGTHS[length_index])
    settled=np.array([common.settle(decision,day)['profit'] for day in arr])
    lower=float(utilities(settled,weights,risk,alpha)[0])
    error=lower-float(mip.ObjVal)
    if abs(error)>1e-6:
        mip.dispose();raise AssertionError('Selected lower-bound objective differs from settlement')
    certificate=dict(solver='Gurobi MILP',status=int(mip.Status),optimal=True,
        feasible_lower_cny=lower,restricted_flat_objective_bound_cny=float(mip.ObjBound),
        mip_gap=float(mip.MIPGap),objective_reconstruction_difference_cny=error,
        selected_action_index=selected,flat_quote=float(prices[price_index]),online_hours=decision['online_hours'],
        scenario_profit_cny=settled.tolist(),action_count=len(p),
        solver_runtime_seconds=float(mip.Runtime),build_seconds=build_seconds,total_seconds=time.perf_counter()-started,
        scope='Feasible lower bound only; neither best arbitrary flat CVaR nor full ten-bid CVaR optimality is asserted')
    mip.dispose();return decision,certificate


def compute_bounds(outcomes,weights,risk,alpha,separate_commitments=True,tolerance_cny=.01):
    started=time.perf_counter();arr,w=common.normalize_outcomes(outcomes,weights)
    cents=common.exact_flat_price_cents(arr);prices=cents*common.PRICE_TICK
    table=common._flat_profit_table(arr,prices)
    build_table_seconds=time.perf_counter()-started
    decision,lower=flat_feasible_lower(arr,w,prices,table,risk,alpha)
    global_upper=convex_hull_upper(table.reshape(-1,len(arr)),w,risk,alpha)
    separate=[]
    if separate_commitments:
        for j,length in enumerate(common.ONLINE_LENGTHS):
            bound=convex_hull_upper(table[:,j,:],w,risk,alpha,label=f'prefix_{length}')
            bound['online_hours']=length;separate.append(bound)
    upper=global_upper['certified_upper_cny']
    if separate:upper=min(upper,max(x['certified_upper_cny'] for x in separate))
    gap=upper-lower['feasible_lower_cny']
    if gap < -1e-5:raise AssertionError('Global upper below executable lower')
    return dict(risk_aversion=risk,risk_alpha=alpha,scenario_weights=w.tolist(),
        exact_physical_price_representatives=len(cents),total_flat_actions=len(cents)*17,
        lower_certificate=lower,global_convex_hull_upper=global_upper,
        fixed_commitment_upper_certificates=separate,
        certified_upper_cny=upper,feasible_lower_cny=lower['feasible_lower_cny'],
        absolute_bound_gap_cny=max(0.,gap),closure_tolerance_cny=tolerance_cny,
        closes_full_domain_gap=bool(gap<=tolerance_cny),
        can_replace_full_milp_for_this_artificial_input=bool(gap<=tolerance_cny),
        lower_action=decision,table_build_seconds=build_table_seconds,total_seconds=time.perf_counter()-started)


def artificial_cases():
    good=np.tile([200.,500.,100.],(24,1))
    yield 'identical_two',np.stack([good,good]),[.3,.7],.8,.9,True
    spreads=np.array([np.tile([200.,100.,450.],(24,1)),np.tile([200.,500.,100.],(24,1))])
    yield 'opposite_spreads',spreads,[.5,.5],.5,.5,True
    hedge=np.tile([195.,0.,0.],(2,24,1))
    hedge[:,0,1]=500.;hedge[:,0,2]=[100.,900.]
    hedge[:,1,1:]=300.
    yield 'full_curve_hedge',hedge,[.5,.5],1.,.5,True
    rng=np.random.default_rng(2026112414)
    joint=np.empty((7,24,3));hour=np.arange(24)
    joint[:,:,0]=np.clip(190.+15*np.sin(hour[None,:]/24*2*np.pi)+rng.normal(0,8,(7,24)),90,300)
    base=300.+110*np.sin((hour-5)/24*2*np.pi)
    joint[:,:,1]=base[None,:]+rng.normal(0,45,(7,24))
    joint[:,:,2]=base[None,:]+rng.normal(0,95,(7,24))
    yield 'synthetic_joint_K7',joint,np.array([1,2,3,4,3,2,1])/16,.4,.85,False


def main(output_dir:Path):
    output_dir.mkdir(parents=True,exist_ok=True)
    results=[]
    for name,arr,weights,risk,alpha,full_check in artificial_cases():
        result=compute_bounds(arr,weights,risk,alpha)
        result['case']=name;result['source']='Artificial distribution created in this script'
        if full_check:
            oracle=common._optimize_full_curve(arr,weights,dict(risk_aversion=risk,risk_alpha=alpha,time_limit=30,allow_suboptimal=True))
            certificate=oracle['certificate'];value=oracle['internal_objective']
            if value<result['feasible_lower_cny']-.02 or value>result['certified_upper_cny']+.02:
                raise AssertionError(f'{name}: full-MILP value outside certified bounds')
            if certificate['optimal'] and result['closes_full_domain_gap'] and abs(value-result['feasible_lower_cny'])>.02:
                raise AssertionError(f'{name}: claimed closure disagrees with full MILP optimum')
            result['full_milp_check']=dict(certificate=certificate,decision=oracle,
                upper_minus_full_cny=result['certified_upper_cny']-value,
                full_minus_feasible_lower_cny=value-result['feasible_lower_cny'])
        results.append(result)
        _workspace.mapped_call(np.savez_compressed, [0], output_dir/(name+'_artificial.npz'),outcomes=arr,weights=np.asarray(weights))
        (output_dir/(name+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        print(json.dumps(dict(case=name,upper=result['certified_upper_cny'],lower=result['feasible_lower_cny'],
            gap=result['absolute_bound_gap_cny'],closed=result['closes_full_domain_gap'],seconds=result['total_seconds'],
            full_milp_value=result.get('full_milp_check',{}).get('certificate',{}).get('objective_cny'))),flush=True)
    summary=dict(prototype_only=True,frozen_model_modified=False,formal_data_read=False,
        external_api_calls=0,model_version=common.MODEL_VERSION,
        cases=[dict(case=r['case'],scenario_count=len(r['scenario_weights']),risk_aversion=r['risk_aversion'],risk_alpha=r['risk_alpha'],
            lower_cny=r['feasible_lower_cny'],upper_cny=r['certified_upper_cny'],gap_cny=r['absolute_bound_gap_cny'],
            closed=r['closes_full_domain_gap'],bounds_seconds=r['total_seconds'],
            global_hull_seconds=r['global_convex_hull_upper']['total_seconds'],
            separate_commitment_seconds=sum(b['total_seconds'] for b in r['fixed_commitment_upper_certificates']),
            full_milp_optimal=r.get('full_milp_check',{}).get('certificate',{}).get('optimal'),
            full_milp_seconds=r.get('full_milp_check',{}).get('certificate',{}).get('total_seconds')) for r in results],
        conclusion='Bounds certify some artificial inputs quickly, but open bounds cannot replace the complete MILP. No production integration has been performed.')
    (output_dir/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    (output_dir/'risk_bound_proof.txt').write_text(PROOF)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output-dir',type=Path,
        default=Path(_workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation/risk_bound_prototype')))
    main(parser.parse_args().output_dir)
