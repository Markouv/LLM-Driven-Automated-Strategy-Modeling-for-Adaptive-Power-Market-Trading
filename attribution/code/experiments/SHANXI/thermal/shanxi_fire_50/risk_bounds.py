"""Auxiliary Gurobi risk bounds and warm starts for the complete Fire MILP.

This module never returns a final trading optimization result.  Its sole
integration contract is to supply (i) a redundant upper bound on the existing
mean/CVaR objective and (ii) a feasible first-stage MIP start.  The complete
ten-price MILP must still optimize and provide its own optimality certificate.

It accepts only the internal joint outcomes, their weights, and the existing
risk parameters.  It has no actual-data, policy-authoring or filesystem API.
It does not modify model.py, solve a different trading domain, or choose a
strategy using realized economic results.  A changed start/redundant cut can
change which of several equally optimal native solutions Gurobi finds; no
identity of individual bids with the previous native search is promised.
"""
from __future__ import annotations

import time

import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    from . import model as common
except ImportError:
    import model as common


MODULE_VERSION='risk_hull_auxiliary_v1'
PROFIT_SCALE=100000.


def _risk_values(profits,weights,risk,alpha):
    p=np.asarray(profits,dtype=float)
    if p.ndim==1:p=p[None,:]
    order=np.argsort(p,axis=1,kind='stable')
    sorted_profit=np.take_along_axis(p,order,axis=1)
    sorted_weight=np.broadcast_to(weights,p.shape)[np.arange(len(p))[:,None],order]
    previous=np.cumsum(sorted_weight,axis=1)-sorted_weight
    mass=np.minimum(sorted_weight,np.maximum(0.,1-alpha-previous))
    tail=(mass*sorted_profit).sum(axis=1)/(1-alpha)
    mean=p@weights
    return (1-risk)*mean+risk*tail,mean,tail


def _tail_start(profits,weights,alpha):
    order=np.argsort(profits,kind='stable')
    cumulative=np.cumsum(weights[order])
    index=min(int(np.searchsorted(cumulative,1-alpha,side='left')),len(order)-1)
    eta=float(profits[order[index]])
    return eta,np.maximum(eta-profits,0.)


def _feasible_tail_probability(raw,cap):
    """Repair LP numerical duals into the nonnegative capped simplex."""
    cap=np.minimum(1.,np.asarray(cap,dtype=float))
    q=np.clip(np.asarray(raw,dtype=float),0.,cap)
    if not np.isfinite(q).all() or cap.sum()<1.-1e-12:
        raise ValueError('Invalid CVaR probability envelope')
    missing=1.-float(q.sum())
    if missing>0:
        for i in np.argsort(-(cap-q),kind='stable'):
            change=min(missing,float(cap[i]-q[i]));q[i]+=change;missing-=change
            if missing<=0:break
    elif missing<0:
        for i in np.argsort(-q,kind='stable'):
            change=min(-missing,float(q[i]));q[i]-=change;missing+=change
            if missing>=0:break
    residual=1.-float(q.sum())
    if residual:
        eligible=np.flatnonzero((q+residual>=0)&(q+residual<=cap))
        if len(eligible):q[int(eligible[0])]+=residual
    if abs(q.sum()-1)>2e-14 or np.any(q<0) or np.any(q>cap+2e-14):
        raise AssertionError('The repaired tail probability is not feasible')
    return q


def _action_label(index,prices,lengths):
    price_index,length_index=divmod(int(index),len(lengths))
    return dict(flat_quote=float(prices[price_index]),online_hours=int(lengths[length_index]))


def _hull_upper(profits,weights,risk,alpha,prices,lengths,options):
    """Maximize risk utility over flat profit-vector mixtures, then certify it.

    A feasible CVaR tail probability supplies an upper bound on risk utility
    for every payoff vector.  Nonnegative effective probabilities preserve the
    pointwise full-curve-to-flat-mixture dominance.  Recomputing the largest
    flat expectation under those probabilities yields the bound actually used
    by the caller; the LP objective alone is not trusted as a numeric bound.
    """
    started=time.perf_counter();p=np.asarray(profits,dtype=float);n,k=p.shape
    lp=gp.Model('fire_auxiliary_risk_hull',env=common.environment())
    lp.Params.OutputFlag=0;lp.Params.Threads=options['threads'];lp.Params.Method=1
    lp.Params.FeasibilityTol=1e-9;lp.Params.OptimalityTol=1e-9
    lp.Params.TimeLimit=options['lp_time_limit']
    mixture=lp.addVars(n,lb=0.,name='relaxation_probability')
    variables=list(mixture.values());lp.addConstr(gp.quicksum(variables)==1.)
    eta=lp.addVar(lb=-GRB.INFINITY,name='relaxation_eta')
    shortfall=lp.addVars(k,lb=0.,name='relaxation_shortfall')
    scaled=p/PROFIT_SCALE
    profits_expr=[gp.LinExpr(scaled[:,s].tolist(),variables) for s in range(k)]
    tail_constraints=[lp.addConstr(shortfall[s]>=eta-profits_expr[s]) for s in range(k)]
    mean=gp.quicksum(float(weights[s])*profits_expr[s] for s in range(k))
    tail=eta-gp.quicksum(float(weights[s])*shortfall[s] for s in range(k))/(1-alpha)
    lp.setObjective((1-risk)*mean+risk*tail,GRB.MAXIMIZE)
    lp.update();build_seconds=time.perf_counter()-started;lp.optimize()
    status=int(lp.Status)
    if status!=GRB.OPTIMAL:
        lp.dispose();raise RuntimeError(f'Auxiliary risk LP did not certify optimality: status={status}')
    raw=np.array([-constraint.Pi/risk for constraint in tail_constraints])
    q=_feasible_tail_probability(raw,weights/(1-alpha))
    effective=(1-risk)*weights+risk*q
    evaluations=p@effective
    rounding=1e-7+64*np.finfo(float).eps*max(1.,float(np.max(np.abs(p))))*(k+2)
    upper=float(evaluations.max())+float(rounding)
    maximum_index=int(np.argmax(evaluations))
    mass=np.array([v.X for v in variables]);support=np.flatnonzero(mass>1e-9)
    vector=mass@p;primal=float(_risk_values(vector,weights,risk,alpha)[0][0])
    if upper<primal-1e-5:
        lp.dispose();raise AssertionError('Dual-feasible upper bound is below the relaxation primal')
    report=dict(solver='Gurobi LP',status=status,optimal=True,
        scope='Upper bound on the existing risk objective only; not a bound on its mean-profit term',
        lp_objective_cny=float(lp.ObjVal)*PROFIT_SCALE,
        primal_mixture_objective_cny=primal,
        upper_bound_cny=upper,recomputed_dual_maximum_cny=float(evaluations.max()),
        evaluation_rounding_allowance_cny=float(rounding),
        original_weights=weights.tolist(),raw_tail_probability=raw.tolist(),
        feasible_tail_probability=q.tolist(),effective_probability=effective.tolist(),
        tail_probability_adjustment_l1=float(np.abs(q-raw).sum()),
        tail_mass_residual=float(q.sum()-1),
        tail_cap_violation=float(np.maximum(q-weights/(1-alpha),0).max()),
        tail_nonnegative_violation=float(np.maximum(-q,0).max()),
        upper_attaining_flat_action=_action_label(maximum_index,prices,lengths),
        relaxation_mixture=[dict(**_action_label(i,prices,lengths),weight=float(mass[i])) for i in support],
        relaxation_profit_vector_cny=vector.tolist(),relaxation_mass_residual=float(mass.sum()-1),
        relaxation_is_executable=False,action_count=n,scenario_count=k,
        variable_count=int(lp.NumVars),constraint_count=int(lp.NumConstrs),
        constraint_violation=float(lp.ConstrVio),bound_violation=float(lp.BoundVio),
        solver_runtime_seconds=float(lp.Runtime),build_seconds=build_seconds,total_seconds=time.perf_counter()-started)
    lp.dispose();return report


def _flat_start(arr,weights,prices,table,risk,alpha,options):
    started=time.perf_counter();p=table.reshape(-1,len(arr))
    values,means,tails=_risk_values(p,weights,risk,alpha)
    mip=gp.Model('fire_auxiliary_feasible_risk_start',env=common.environment())
    mip.Params.OutputFlag=0;mip.Params.Threads=options['threads'];mip.Params.Seed=options['seed']
    mip.Params.MIPGap=0.;mip.Params.MIPGapAbs=1e-7;mip.Params.TimeLimit=options['mip_time_limit']
    choice=mip.addVars(len(p),vtype=GRB.BINARY,name='feasible_flat_action')
    variables=list(choice.values());mip.addConstr(gp.quicksum(variables)==1.)
    mip.setObjective(gp.LinExpr(values.tolist(),variables),GRB.MAXIMIZE)
    mip.update();build_seconds=time.perf_counter()-started;mip.optimize()
    status=int(mip.Status)
    if mip.SolCount==0:
        mip.dispose();raise RuntimeError(f'No auxiliary feasible MIP start: status={status}')
    selected=max(range(len(variables)),key=lambda i:variables[i].X)
    label=_action_label(selected,prices,common.ONLINE_LENGTHS)
    decision=common._decision(np.repeat(label['flat_quote'],common.SEGMENTS),label['online_hours'])
    settled=np.array([common.settle(decision,day)['profit'] for day in arr])
    value,mean,tail=_risk_values(settled,weights,risk,alpha)
    error=float(value[0]-mip.ObjVal)
    if abs(error)>1e-6:
        mip.dispose();raise AssertionError('Auxiliary start and common settlement differ')
    eta,shortfall=_tail_start(settled,weights,alpha)
    reconstructed=(1-risk)*mean[0]+risk*(eta-float(weights@shortfall)/(1-alpha))
    if abs(reconstructed-value[0])>1e-6:
        mip.dispose();raise AssertionError('Auxiliary CVaR eta/shortfall are inconsistent')
    certificate=dict(solver='Gurobi MILP',status=status,optimal=status==GRB.OPTIMAL,
        feasible_risk_objective_cny=float(value[0]),expected_profit_cny=float(mean[0]),
        lower_tail_profit_cny=float(tail[0]),restricted_action_bound_cny=float(mip.ObjBound),
        mip_gap=float(mip.MIPGap),objective_reconstruction_difference_cny=error,
        scenario_profit_cny=settled.tolist(),flat_quote=label['flat_quote'],online_hours=label['online_hours'],
        eta_cny=eta,shortfall_cny=shortfall.tolist(),action_count=len(p),
        solver_runtime_seconds=float(mip.Runtime),build_seconds=build_seconds,total_seconds=time.perf_counter()-started,
        role='Feasible MIP start only; complete ten-bid native optimization must still return the final action and certificate',
        scope='Physical endpoints need not contain the best flat CVaR action, so this is only a full-domain lower bound')
    mip.dispose()
    return decision,certificate


def prepare_risk_bounds(outcomes,weights,risk_aversion,risk_alpha,*,normalized=False,options=None):
    """Return a valid redundant risk cut and a feasible native-MILP start.

    ``normalized=True`` is intended for the already normalized native outcomes
    and weights, preserving their floating representation without a second
    normalization.  The default normalizes via the unchanged common routine.

    No direct-return shortcut is provided, even if auxiliary bounds close.
    Only the existing complete native model may certify and return its result.
    The returned cut must constrain the *risk objective*, never the mean term.
    """
    started=time.perf_counter();arr,w=common.normalize_outcomes(outcomes,weights)
    if normalized:
        if weights is None:raise ValueError('normalized=True requires explicit weights')
        supplied=np.asarray(weights,dtype=float)
        if abs(float(supplied.sum())-1.)>2e-14:
            raise ValueError('normalized=True requires the existing normalized weights')
        w=supplied.copy()
    risk=float(risk_aversion);alpha=float(risk_alpha)
    if len(arr)<=1 or not 0<risk<=1 or not 0<alpha<1:
        raise ValueError('Auxiliary module is for multiple internal outcomes and positive risk only')
    opts=dict(threads=1,seed=0,lp_time_limit=60.,mip_time_limit=60.,
        refine_by_commitment=True,closure_tolerance_cny=.01,cut_margin_cny=.001)
    unknown=set(options or {})-set(opts)
    if unknown:raise ValueError(f'Unsupported risk-bound options: {sorted(unknown)}')
    opts.update(options or {})
    if opts['cut_margin_cny']<0 or opts['closure_tolerance_cny']<0:
        raise ValueError('Numeric margins must be nonnegative')
    cents=common.exact_flat_price_cents(arr);prices=cents*common.PRICE_TICK
    table=common._flat_profit_table(arr,prices);table_seconds=time.perf_counter()-started
    decision,start_certificate=_flat_start(arr,w,prices,table,risk,alpha,opts)
    global_certificate=_hull_upper(table.reshape(-1,len(arr)),w,risk,alpha,prices,common.ONLINE_LENGTHS,opts)
    upper=global_certificate['upper_bound_cny'];lower=start_certificate['feasible_risk_objective_cny']
    per_commitment=[]
    if opts['refine_by_commitment'] and upper-lower>opts['closure_tolerance_cny']:
        for j,length in enumerate(common.ONLINE_LENGTHS):
            certificate=_hull_upper(table[:,j,:],w,risk,alpha,prices,(length,),opts)
            certificate['online_hours']=length;per_commitment.append(certificate)
        upper=min(upper,max(c['upper_bound_cny'] for c in per_commitment))
    if upper<lower-1e-5:raise AssertionError('Risk upper below common-settled feasible start')
    numeric_margin=float(opts['cut_margin_cny'])
    result=dict(module_version=MODULE_VERSION,model_version=common.MODEL_VERSION,
        risk_aversion=risk,risk_alpha=alpha,scenario_weights=w.tolist(),internal_scenarios=len(arr),
        original_normalized_weights_preserved=bool(normalized),
        upper_bound_cny=float(upper),additional_cut_margin_cny=numeric_margin,
        risk_objective_cut_rhs_cny=float(upper+numeric_margin),
        feasible_start_objective_cny=lower,auxiliary_gap_cny=max(0.,float(upper-lower)),
        auxiliary_bounds_closed=bool(upper-lower<=opts['closure_tolerance_cny']),
        closure_tolerance_cny=float(opts['closure_tolerance_cny']),
        start_decision=decision,start_certificate=start_certificate,
        global_upper_certificate=global_certificate,commitment_upper_certificates=per_commitment,
        exact_physical_price_representatives=len(cents),complete_flat_endpoint_actions=len(cents)*len(common.ONLINE_LENGTHS),
        table_build_seconds=table_seconds,total_seconds=time.perf_counter()-started,
        permitted_use='Only a redundant upper bound on the unchanged risk objective and a feasible start for the complete native MILP',
        final_native_solve_required=True,direct_action_return_permitted=False,
        full_native_domain_and_objective_change=False,
        tie_limitation='A changed start or redundant constraint can change Gurobi search among equal optima; individual bid identity with the former native search is not promised',
        actual_data_consumed=False)
    return result
