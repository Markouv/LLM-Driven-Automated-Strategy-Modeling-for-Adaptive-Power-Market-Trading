"""Common Gurobi model and independently executable Fire market environment.

All five experimental methods use this module.  A policy supplies a probability
distribution over Q/DA/RT, never a settled dispatch or a realized marginal price.
The domain is ten all-day monotone bids on a 0.01 CNY price lattice, one daily
commitment, and the same fixed-participation frequency-response proxy.  The
user-confirmed normalization fixes reserve quantities to zero; this is NOT an
equivalence claim about the earlier reserve-clipped clearing model.

Full minimum up/down obligations must finish within the independent 24h day.
Given the initial on-state and UT=24, DT=8, a feasible schedule is an online
prefix of 1..16 or 24 hours.  There is no restart.  Immediately before shutdown
the physical down-ramp forces the DA dispatch to 90 MW; otherwise the accepted
price steps determine dispatch.  Thus every admissible quote clears feasibly
under any DA realization, with no RT-dependent market tie breaking.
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


import time
from functools import lru_cache
from typing import Any

import gurobipy as gp
from gurobipy import GRB
import numpy as np

MODEL_VERSION = 'fire_common_daily_v1'
P_RATED = 300.0
P_MIN = 90.0
P_INIT = 200.0
UT = 24
DT = 8
RU = RD = 270.0
SEGMENTS = 10
SEGMENT_WIDTH = 21.0
BID_MAX = 1500.0
PRICE_TICK = 0.01
CLEAR_EPS = 0.01
CLEAR_FP_TOL = 1e-9
P_BASE = 332.0
COMP_UP_CAP = 1.2 * P_BASE
COMP_DOWN_FLOOR = 0.85 * P_BASE
C_SU = 500_000.0
C_NL = 15_000.0
MC = np.array([225.,232.,239.,246.,253.,260.,267.,274.,281.,288.])
MC_INC = float(MC[1:].mean())
F_FR = np.array([9.,10.,13.,14.,9.])
D_R = np.array([45.,65.,80.,90.,55.])
K_S = np.array([1.25,1.30,1.35,1.35,1.25])
FR_PAYMENT = F_FR * D_R * K_S
PERIODS = ((0,6),(6,12),(12,16),(16,21),(21,24))
PERIOD_OF_HOUR = np.array([s for s,(a,b) in enumerate(PERIODS) for _ in range(a,b)])
ONLINE_LENGTHS = tuple(range(1,17)) + (24,)
COMPONENTS = ('Pi_DA','Pi_RT','Pi_FR','Pi_comp','C_gen','C_start','C_NL_total')


@lru_cache(maxsize=1)
def environment():
    env = gp.Env(empty=True)
    env.setParam('OutputFlag', 0)
    env.start()
    return env


def protocol() -> dict[str,Any]:
    return dict(model_version=MODEL_VERSION, units='MW, hourly MWh, CNY/MWh, CNY',
        initial_state=dict(u0=1,T_on_init=72,p_init=P_INIT), daily_horizon=24,
        terminal_convention='Complete every new minimum up/down obligation within the day; independent next-day reset',
        online_prefix_lengths=list(ONLINE_LENGTHS), P_rated=P_RATED, P_min=P_MIN,
        segments=SEGMENTS, segment_width=SEGMENT_WIDTH, bid_bounds=[0.,BID_MAX],
        bid_tick=PRICE_TICK, clearing_epsilon=CLEAR_EPS,
        floating_threshold='A floor supplies only an estimate; its cent and next cent are verified against the unchanged DA-bid+1e-9>=0.01 floating predicate. Clearing, exact representatives and native MILP therefore share the same accepted cent domain.',
        clearing='Accept complete price steps if DA-bid >=0.01; force 90 MW immediately before a scheduled shutdown; no free marginal segment quantity',
        marginal_quote='First price-unaccepted step; last step when all accepted; first step in the forced shutdown-precursor hour',
        reserve_quantities='Zero by explicit common model normalization confirmed by the user; not a weak-dominance reduction of reserve-clipped dispatch',
        frequency_response='Fixed participation income proxy; no capacity-service price; participation requires the whole period online',
        compensation='Original up/down price formula multiplied by committed frequency participation',
        frequency_participation_dominance='With zero reserves and nonnegative payments/compensation, choosing participation in every fully online period weakly increases every scenario profit; valid for expected profit and lower-tail profit CVaR',
        actual_RT_delivery='Common observed Q proxy when online, zero when offline; Q must be in [90,300]',
        fuel='225*90 plus mean(MC[1:])*(actual online Q-90)',
        optimizer='Gurobi MILP; exact flat-curve dominance reduction for expected profit and any single-outcome objective; full 10-dimensional lattice and exact PWL compensation for positive CVaR weight with multiple outcomes',
        expected_profit_reduction='For any ordered ten-step curve, the mean profit of its ten component-price flat curves is at least its profit in every outcome. Therefore at least one flat curve attains no smaller expected profit. This is an exact optimization dominance theorem on the full common action domain, not a fixed-price policy restriction.',
        reduced_price_domain='Exact integer-cent endpoints of every DA clearing cell and every compensation linearity cell; no coarse price grid',
        expected_profit_tie_break='A second Gurobi solve chooses the lowest common bid among internally optimal actions within 1e-7 CNY, then the longest online prefix; it never sees future actual outcomes',
        multi_outcome_CVaR_tie_break='Full ten-bid model: fixed variable/constraint insertion order, one thread, fixed seed; no actual-outcome tie selection',
        reduction_proof=_workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation/optimization_reduction_proof.txt; source and exhaustive verification: validate_model_reduction.py'),
        uncertainty_order=['Q','DA','RT'])


def _array(values, shape, label):
    x=np.asarray(values,dtype=float)
    if x.shape!=shape or not np.isfinite(x).all():
        raise ValueError(f'{label} must be finite with shape {shape}, got {x.shape}')
    return x


def normalize_outcomes(outcomes, weights=None):
    x=np.asarray(outcomes,dtype=float)
    if x.ndim==2:x=x[None]
    if x.ndim!=3 or x.shape[1:]!=(24,3) or len(x)<1 or not np.isfinite(x).all():
        raise ValueError('outcomes must be finite [K,24,3] in Q,DA,RT order')
    if np.any(x[:,:,0]<P_MIN-1e-8) or np.any(x[:,:,0]>P_RATED+1e-8):
        raise ValueError('Internal Q must use common [90,300] physical adaptation before optimization')
    w=np.ones(len(x)) if weights is None else np.asarray(weights,dtype=float)
    if w.shape!=(len(x),) or not np.isfinite(w).all() or np.any(w<0) or w.sum()<=0:
        raise ValueError('weights must be finite, nonnegative and have positive total mass')
    return x.copy(), w/w.sum()


def validate_decision(decision):
    c=_array(decision['c_E'],(10,),'c_E')
    if np.any(c<-.000001) or np.any(c>BID_MAX+.000001) or np.any(np.diff(c)<-1e-7):
        raise ValueError('Quotes violate common bounds or monotone order')
    if np.max(np.abs(c/PRICE_TICK-np.round(c/PRICE_TICK)))>1e-5:
        raise ValueError('Quotes must be on the common 0.01 CNY lattice')
    u=_array(decision['u'],(24,),'u')
    if np.max(abs(u-np.round(u)))>1e-7:raise ValueError('u must be binary')
    length=int(round(u.sum()))
    if length not in ONLINE_LENGTHS or not np.array_equal(u,np.r_[np.ones(length),np.zeros(24-length)]):
        raise ValueError('Invalid initial/terminal/minimum-duration commitment')
    for name in ('r_up','r_dn'):
        if np.max(np.abs(_array(decision.get(name,np.zeros(5)),(5,),name)))>1e-8:
            raise ValueError('Common fixed-participation proxy requires zero reserves')
    x=_array(decision['x'],(5,),'x')
    eligible=np.array([float(length>=b) for a,b in PERIODS])
    if np.max(abs(x-np.round(x)))>1e-7 or np.any(x<0) or np.any(x>eligible):
        raise ValueError('Frequency participation requires its complete period online')
    v=np.zeros(24);shutdown=np.zeros(24)
    if length<24:shutdown[length]=1
    if 'v' in decision and not np.allclose(decision['v'],v,atol=1e-8):raise ValueError('Invalid startup')
    if 'w' in decision and not np.allclose(decision['w'],shutdown,atol=1e-8):raise ValueError('Invalid shutdown')
    return c,u,x,length


def _price_accepted(da_price,bid_price):
    """The market's original floating-point predicate, with fixed order."""
    return np.asarray(da_price,dtype=float)-np.asarray(bid_price,dtype=float)+CLEAR_FP_TOL>=CLEAR_EPS


def clearing_threshold_cents(da_price):
    """Last accepted cent price, exactly matching the clearing predicate.

    Algebraically rearranging ``DA-bid+tol>=epsilon`` into a floor can differ
    at a floating-point boundary.  A floor is only an initial estimate here;
    the original ordered predicate verifies the estimate and its neighbour.
    The sentinel -1 means no admissible price, and 150000 means all prices.
    Supports either a scalar DA price or an arbitrary finite NumPy array.
    """
    da=np.asarray(da_price,dtype=float)
    if not np.isfinite(da).all():raise ValueError('DA prices must be finite')
    max_cents=int(round(BID_MAX/PRICE_TICK))
    # Clipping only the estimate avoids integer overflow for finite prices
    # far outside the bid domain.  Every check still uses the original DA.
    estimate=np.floor((np.clip(da,-1.,BID_MAX+1.)-CLEAR_EPS+CLEAR_FP_TOL)/PRICE_TICK)
    threshold=np.clip(estimate,-1,max_cents).astype(np.int64)
    too_high=(threshold>=0)&~_price_accepted(da,threshold*PRICE_TICK)
    while np.any(too_high):
        threshold=np.where(too_high,threshold-1,threshold)
        too_high=(threshold>=0)&~_price_accepted(da,threshold*PRICE_TICK)
    next_accepted=(threshold<max_cents)&_price_accepted(da,(threshold+1)*PRICE_TICK)
    while np.any(next_accepted):
        threshold=np.where(next_accepted,threshold+1,threshold)
        next_accepted=(threshold<max_cents)&_price_accepted(da,(threshold+1)*PRICE_TICK)
    return int(threshold) if threshold.ndim==0 else threshold


def clear(decision, da_price):
    c,u,x,length=validate_decision(decision)
    da=_array(da_price,(24,),'DA')
    accepted=_price_accepted(da[:,None],c[None,:])
    k=accepted.sum(axis=1)
    p=(P_MIN+SEGMENT_WIDTH*k)*u
    marginal=c[np.minimum(k,SEGMENTS-1)]*u
    forced=np.zeros(24,dtype=bool)
    if length<24:
        forced[length-1]=True
        p[length-1]=P_MIN
        marginal[length-1]=c[0]
    # Physical availability takes precedence over the price-book acceptance.
    actual_segments=SEGMENT_WIDTH*accepted.astype(float)*u[:,None]
    actual_segments[forced]=0.
    prev=np.r_[P_INIT,p[:-1]];prev_u=np.r_[1.,u[:-1]]
    shutdown=np.maximum(prev_u-u,0.)
    up=p-prev-RU*prev_u
    down=prev-p-(RD*u+P_MIN*shutdown)
    violations=dict(lower=float(np.maximum(P_MIN*u-p,0).max()),
        upper=float(np.maximum(p-P_RATED*u,0).max()),
        up_ramp=float(np.maximum(up,0).max()),down_ramp=float(np.maximum(down,0).max()))
    if max(violations.values())>1e-6:raise AssertionError(f'Common clear not physically feasible: {violations}')
    return dict(p=p, p_seg=actual_segments, price_accepted=accepted.astype(int),
        c_marginal=marginal, forced_shutdown_precursor=forced, constraint_violations=violations)


def settle(decision, actual):
    a=_array(actual,(24,3),'actual')
    if np.any(a[:,0]<P_MIN-1e-8) or np.any(a[:,0]>P_RATED+1e-8):
        raise ValueError('Actual online delivery proxy outside common physical envelope')
    _,u,x,length=validate_decision(decision)
    clearing=clear(decision,a[:,1]);p=clearing['p'];marginal=clearing['c_marginal']
    q=a[:,0]*u;rt=a[:,2];participation=x[PERIOD_OF_HOUR]
    up=np.maximum(q-p,0)*np.maximum(np.minimum(marginal,COMP_UP_CAP)-rt,0)*participation
    down=np.maximum(p-q,0)*np.maximum(rt-np.maximum(marginal,COMP_DOWN_FLOOR),0)*participation
    hourly=dict(Pi_DA=a[:,1]*p,Pi_RT=rt*(q-p),Pi_comp=up+down,
        C_gen=(MC[0]*P_MIN+MC_INC*(a[:,0]-P_MIN))*u,C_NL_total=C_NL*u)
    values={k:float(v.sum()) for k,v in hourly.items()}
    values.update(Pi_FR=float(FR_PAYMENT@x),C_start=0.)
    values['profit']=values['Pi_DA']+values['Pi_RT']+values['Pi_FR']+values['Pi_comp']-values['C_gen']-values['C_start']-values['C_NL_total']
    values['total_profit']=values['profit']
    values['total_settlement']=-values['profit']
    values['online_hours']=length
    values['clearing']= {k:v.tolist() if isinstance(v,np.ndarray) else v for k,v in clearing.items()}
    values['p']=p.tolist();values['p_rt']=q.tolist();values['c_marginal']=marginal.tolist()
    values['hourly_components']={k:v.tolist() for k,v in hourly.items()}
    return values


def _compensation(price, q, p, rt):
    price=np.asarray(price,dtype=float)
    return np.maximum(q-p,0)*np.maximum(np.minimum(price,COMP_UP_CAP)-rt,0)+np.maximum(p-q,0)*np.maximum(rt-np.maximum(price,COMP_DOWN_FLOOR),0)


def _and(model, first, second, name):
    value=model.addVar(vtype=GRB.BINARY,name=name)
    model.addConstr(value<=first);model.addConstr(value<=second)
    model.addConstr(value>=first+second-1)
    return value


def _selected_pwl(model, price, selector, q, p, rt, name):
    points=np.unique(np.clip([0.,COMP_DOWN_FLOOR,COMP_UP_CAP,rt,BID_MAX],0.,BID_MAX))
    vals=_compensation(points,q,p,rt)
    maximum=float(vals.max())
    if maximum<1e-10:return 0.
    if float(np.ptp(vals))<1e-10:return float(vals[0])*selector
    g=model.addVar(lb=0.,ub=maximum,name=name+'_value')
    model.addGenConstrPWL(price,g,points.tolist(),vals.tolist(),name=name+'_function')
    selected=model.addVar(lb=0.,ub=maximum,name=name+'_selected')
    model.addConstr(selected<=g)
    model.addConstr(selected<=maximum*selector)
    model.addConstr(selected>=g-maximum*(1-selector))
    return selected


def _options(options):
    options=dict(options or {})
    allowed={'risk_aversion','risk_alpha','time_limit','threads','mip_gap','absolute_gap_cny','log_file','allow_suboptimal','seed'}
    unknown=set(options)-allowed
    if unknown:raise ValueError(f'Unsupported common solver options: {sorted(unknown)}')
    risk=float(options.get('risk_aversion',0.));alpha=float(options.get('risk_alpha',.9))
    if not 0<=risk<=1 or not 0<alpha<1:raise ValueError('Invalid CVaR parameters')
    return options,risk,alpha


def _new_model(name,options):
    model=gp.Model(name,env=environment())
    model.Params.OutputFlag=0
    model.Params.Threads=int(options.get('threads',1));model.Params.Seed=int(options.get('seed',0))
    model.Params.TimeLimit=float(options.get('time_limit',120.))
    model.Params.MIPGap=float(options.get('mip_gap',0.))
    model.Params.MIPGapAbs=float(options.get('absolute_gap_cny',.01))
    model.Params.FeasibilityTol=1e-8;model.Params.IntFeasTol=1e-8
    if options.get('log_file'):model.Params.LogFile=str(options['log_file'])
    return model


def _decision(quote,length):
    online=np.r_[np.ones(length,dtype=int),np.zeros(24-length,dtype=int)]
    stop=np.zeros(24,dtype=int)
    if length<24:stop[length]=1
    return dict(model_version=MODEL_VERSION,c_E=np.asarray(quote).tolist(),u=online.tolist(),v=[0]*24,w=stop.tolist(),
        x=[int(length>=end) for begin,end in PERIODS],r_up=[0.]*5,r_dn=[0.]*5,online_hours=length,
        W=[SEGMENT_WIDTH]*10,P_min_s=[P_MIN]*5,P_max_s=[P_RATED]*5)


def exact_flat_price_cents(outcomes):
    """Complete integer-lattice endpoints, not an approximate price grid.

    Between consecutive DA thresholds, and between RT/compensation-cap knots,
    every scenario's flat-curve payoff is affine in the common bid.  On an
    integer lattice an affine objective attains its maximum at an endpoint.
    Retain both sides of every clearing jump (verified using the original
    floating predicate) and floor/ceil of every continuous knot.  Their union
    represents the expected-profit optimum exactly, even
    when prices are negative or exceed the permitted bid ceiling.
    """
    arr=np.asarray(outcomes,dtype=float)
    max_cents=int(round(BID_MAX/PRICE_TICK))
    thresholds=clearing_threshold_cents(arr[:,:,1].ravel())
    knots=np.r_[arr[:,:,2].ravel(),COMP_DOWN_FLOOR,COMP_UP_CAP]/PRICE_TICK
    values=np.r_[0,max_cents,thresholds,thresholds+1,np.floor(knots),np.ceil(knots)]
    return np.unique(np.clip(values,0,max_cents).astype(np.int64))


def _flat_profit_table(arr,prices):
    """Return each flat price / legal commitment / scenario's exact profit."""
    q=arr[None,:,:,0];da=arr[None,:,:,1];rt=arr[None,:,:,2]
    prices=np.asarray(prices,dtype=float)[:,None,None]
    accepted=_price_accepted(da,prices)
    p=P_MIN+(P_RATED-P_MIN)*accepted
    fuel=MC[0]*P_MIN+MC_INC*(q-P_MIN)
    energy=da*p+rt*(q-p)-fuel-C_NL
    comp=_compensation(prices,q,p,rt)
    energy_prefix=np.cumsum(energy,axis=2);comp_prefix=np.cumsum(comp,axis=2)
    result=np.empty((len(prices),len(ONLINE_LENGTHS),len(arr)))
    for j,length in enumerate(ONLINE_LENGTHS):
        value=energy_prefix[:,:,length-1].copy()
        complete=[s for s,(_,end) in enumerate(PERIODS) if length>=end]
        if complete:
            last=PERIODS[complete[-1]][1]
            value+=comp_prefix[:,:,last-1]+float(FR_PAYMENT[complete].sum())
        if length<24:
            # The physical shutdown ramp overrides the price-book dispatch.
            value-=(p[:,:,length-1]-P_MIN)*(da[:,:,length-1]-rt[:,:,length-1])
            if complete and last==length:
                value+=_compensation(prices[:,:,0],q[:,:,length-1],P_MIN,rt[:,:,length-1])-comp[:,:,length-1]
        result[:,j,:]=value
    return result


def _optimize_expected(outcomes,weights=None,options=None):
    """Exact Gurobi expected-profit optimum over the full ten-step domain.

    Fix commitment.  Replace any ordered curve by its ten component-price flat
    curves.  At an ordinary hour with k accepted segments their average output
    is (k*300+(10-k)*90)/10, equal to the original output.  Accepted flat quotes
    do not exceed the original marginal quote and have no smaller downward
    compensation spread.  Unaccepted flat quotes do not fall below it and have
    no smaller upward spread.  Because Q is in [90,300], their mean positive
    deviations dominate the corresponding original positive deviation.  All
    other energy terms are affine in dispatch.  At a forced 90 MW precursor,
    every flat quote is at least the original first quote, so its upward
    compensation also cannot fall.  Therefore mean flat profit dominates the
    original profit pointwise, and one flat curve has at least its expectation.

    This argument applies only to the expectation, NOT to CVaR of the profit.
    Positive CVaR weights use the full ten-price integer model below.
    """
    started=time.perf_counter();arr,weight=normalize_outcomes(outcomes,weights)
    options,risk,alpha=_options(options)
    if risk and len(arr)>1:raise ValueError('Flat dominance is valid only for expected profit or a single outcome, whose CVaR equals its profit')
    cents=exact_flat_price_cents(arr);prices=cents*PRICE_TICK
    table=_flat_profit_table(arr,prices)
    coefficients=np.asarray(table@weight).ravel()
    model=_new_model('shanxi_fire_exact_expected',options)
    choice=model.addVars(len(coefficients),vtype=GRB.BINARY,name='exact_price_commitment')
    variables=list(choice.values())
    model.addConstr(gp.quicksum(variables)==1,name='one_common_action')
    objective=gp.LinExpr(coefficients.tolist(),variables)
    model.setObjective(objective,GRB.MAXIMIZE)
    model.update();build_seconds=time.perf_counter()-started
    model.optimize()
    status=int(model.Status)
    if model.SolCount==0:
        model.dispose();raise RuntimeError(f'Fire Gurobi has no feasible solution; status={status}')
    primary=float(model.ObjVal);bound=float(model.ObjBound)
    primary_runtime=float(model.Runtime);primary_nodes=float(model.NodeCount)
    if status!=GRB.OPTIMAL and not options.get('allow_suboptimal',False):
        gap=float(model.MIPGap);model.dispose()
        raise RuntimeError(f'Fire Gurobi did not close required gap: status={status}, objective={primary}, bound={bound}, gap={gap}')
    # Exact ties are common for capped compensation.  Resolve them using only
    # internal outcomes.  The primary optimum remains within 1e-7 CNY.
    tie_tolerance=1e-7
    tie_count=int(np.count_nonzero(np.abs(coefficients-primary)<=tie_tolerance))
    tie_runtime=0.
    if status==GRB.OPTIMAL and tie_count>1:
        for i,var in enumerate(variables):
            if coefficients[i]<primary-tie_tolerance:var.UB=0.
        # Lower price first; at equal price prefer the longer online prefix.
        rank=[int(cents[i//len(ONLINE_LENGTHS)])*25+24-ONLINE_LENGTHS[i%len(ONLINE_LENGTHS)] for i in range(len(coefficients))]
        model.setObjective(gp.LinExpr(rank,variables),GRB.MINIMIZE)
        model.optimize();tie_runtime=float(model.Runtime)
        if model.Status!=GRB.OPTIMAL:
            model.dispose();raise RuntimeError('Gurobi did not certify the deterministic tie solve')
    selected=max(range(len(variables)),key=lambda i:variables[i].X)
    price_index,length_index=divmod(selected,len(ONLINE_LENGTHS))
    decision=_decision(np.repeat(prices[price_index],SEGMENTS),ONLINE_LENGTHS[length_index])
    realized=np.array([settle(decision,o)['profit'] for o in arr]);expected=float(weight@realized)
    error=float(expected-primary)
    if abs(error)>.001:
        model.dispose();raise AssertionError(f'Exact reduction/environment objective mismatch: {error} CNY')
    certificate=dict(solver='Gurobi',version='.'.join(map(str,gp.gurobi.version())),status=status,
        optimal=status==GRB.OPTIMAL,objective_cny=expected,objective_bound_cny=bound,
        mip_gap=max(0.,bound-expected)/max(abs(expected),1e-12),
        objective_reconstruction_difference_cny=error,expected_profit_cny=expected,lower_tail_profit_cny=expected,
        risk_aversion=risk,risk_alpha=alpha,internal_scenarios=len(arr),
        runtime_seconds=primary_runtime+tie_runtime,build_seconds=build_seconds,total_seconds=time.perf_counter()-started,
        variable_count=int(model.NumVars),binary_count=int(model.NumBinVars),integer_count=int(model.NumIntVars),
        constraint_count=int(model.NumConstrs),general_constraint_count=int(model.NumGenConstrs),
        solution_count=int(model.SolCount),node_count=primary_nodes,
        constraint_violation=float(model.ConstrVio),bound_violation=float(model.BoundVio),integer_violation=float(model.IntVio),
        threads=int(options.get('threads',1)),seed=int(options.get('seed',0)),
        requested_relative_gap=float(options.get('mip_gap',0.)),requested_absolute_gap_cny=float(options.get('absolute_gap_cny',.01)),
        formulation='Exact flat-curve dominance reduction of the complete monotone ten-bid expected-profit problem'+('; single-outcome CVaR equals its profit' if risk else ''),
        full_action_domain='Ten monotone bids, each of the 150001 permitted cent prices, and 17 legal commitments',
        exact_price_representatives=len(cents),action_count=len(coefficients),
        primary_objective_cny=primary,tie_tolerance_cny=tie_tolerance,tie_candidates=tie_count,
        deterministic_tie_rule='Among internally optimal actions within 1e-7 CNY, lower common bid first, then longer online prefix; second Gurobi solve')
    decision.update(certificate=certificate,internal_objective=expected,obj_value=expected,internal_expected_profit=expected)
    model.dispose()
    return decision


def optimize(outcomes, weights=None, options=None):
    """Optimize a shared executable action using the same complete action domain.

    Risk neutrality admits a proved exact expectation-dominance reduction.
    Positive downside-CVaR weight retains the original full ten-bid MILP.
    """
    options,risk,alpha=_options(options)
    shape=np.asarray(outcomes).shape
    if risk==0 or len(shape)==2 or (len(shape)==3 and shape[0]==1):
        return _optimize_expected(outcomes,weights,options)
    return _optimize_full_curve(outcomes,weights,options)


def _optimize_full_curve(outcomes, weights=None, options=None):
    """Optimize one shared quote/commitment against joint daily Q/DA/RT outcomes.

    options: risk_aversion in [0,1], risk_alpha in (0,1), time_limit (default
    120 s), threads (default 1), mip_gap (default 0), absolute_gap_cny (0.01),
    and optional log_file.  Unsupported keys raise rather than silently changing
    the objective.  Nonoptimal solves are returned only when explicitly allowed.
    """
    started=time.perf_counter();arr,weight=normalize_outcomes(outcomes,weights)
    options,risk,alpha=_options(options)
    model=_new_model('shanxi_fire_common',options)
    b=model.addVars(SEGMENTS,vtype=GRB.INTEGER,lb=0,ub=150000,name='bid_cents')
    c=model.addVars(SEGMENTS,lb=0.,ub=BID_MAX,name='bid_price')
    for j in range(SEGMENTS):model.addConstr(c[j]==PRICE_TICK*b[j])
    for j in range(SEGMENTS-1):model.addConstr(b[j]<=b[j+1])
    on_choice=model.addVars(ONLINE_LENGTHS,vtype=GRB.BINARY,name='online_length')
    model.addConstr(on_choice.sum()==1)
    u=model.addVars(24,vtype=GRB.BINARY,name='online')
    for t in range(24):model.addConstr(u[t]==gp.quicksum(on_choice[L] for L in ONLINE_LENGTHS if L>t))
    # Weak dominance: participation has no cost or effect on energy feasibility
    # under the user-confirmed zero-reserve proxy and nonnegative transfers.
    x=[u[end-1] for begin,end in PERIODS]
    normal=[u[t+1] if t<23 else u[23] for t in range(24)]
    comp_normal=[u[max(PERIODS[int(PERIOD_OF_HOUR[t])][1]-1,min(t+1,23))] for t in range(24)]
    comp_pre=[on_choice[t+1] if t+1 in ONLINE_LENGTHS and t<23 and t+1==PERIODS[int(PERIOD_OF_HOUR[t])][1] else 0. for t in range(24)]
    price_book={}
    def book(da):
        threshold=clearing_threshold_cents(da)
        if threshold in price_book:return price_book[threshold]
        if threshold<0:
            z=[0.]*SEGMENTS;d=[1.]+[0.]*SEGMENTS
        elif threshold>=150000:
            z=[1.]*SEGMENTS;d=[0.]*SEGMENTS+[1.]
        else:
            z=model.addVars(SEGMENTS,vtype=GRB.BINARY,name=f'accept_{threshold}')
            for j in range(SEGMENTS):
                model.addConstr(b[j]<=threshold+(150000-threshold)*(1-z[j]))
                model.addConstr(b[j]>=threshold+1-(threshold+1)*z[j])
            d=model.addVars(SEGMENTS+1,vtype=GRB.BINARY,name=f'count_{threshold}')
            model.addConstr(d[0]==1-z[0])
            for k in range(1,SEGMENTS):model.addConstr(d[k]==z[k-1]-z[k])
            model.addConstr(d[SEGMENTS]==z[SEGMENTS-1])
        price_book[threshold]=(z,d)
        return z,d
    profits=[]
    for s,outcome in enumerate(arr):
        objective=gp.LinExpr()
        for t,(q,da,rt) in enumerate(outcome):
            z,d=book(da)
            fuel=MC[0]*P_MIN+MC_INC*(q-P_MIN)
            objective+=(da*P_MIN+rt*(q-P_MIN)-fuel-C_NL)*u[t]
            for j in range(SEGMENTS):
                if isinstance(z[j],(float,int)):
                    accepted_normal=z[j]*normal[t]
                else:accepted_normal=_and(model,normal[t],z[j],f'normal_accept_{s}_{t}_{j}')
                objective+=SEGMENT_WIDTH*(da-rt)*accepted_normal
            for k in range(SEGMENTS+1):
                if isinstance(d[k],(float,int)):
                    if not d[k]:continue
                    selector=comp_normal[t]
                else:selector=_and(model,comp_normal[t],d[k],f'comp_count_{s}_{t}_{k}')
                objective+=_selected_pwl(model,c[min(k,9)],selector,q,P_MIN+SEGMENT_WIDTH*k,rt,f'comp_{s}_{t}_{k}')
            if not isinstance(comp_pre[t],(float,int)):
                objective+=_selected_pwl(model,c[0],comp_pre[t],q,P_MIN,rt,f'comp_pre_{s}_{t}')
        objective+=gp.quicksum(float(FR_PAYMENT[j])*x[j] for j in range(5))
        profits.append(objective)
    mean=gp.quicksum(float(weight[s])*profits[s] for s in range(len(arr)))
    objective=mean
    if risk>0:
        eta=model.addVar(lb=-GRB.INFINITY,name='lower_tail_eta')
        shortfall=model.addVars(len(arr),lb=0.,name='lower_tail_shortfall')
        for s in range(len(arr)):model.addConstr(shortfall[s]>=eta-profits[s])
        lower=eta-gp.quicksum(float(weight[s])*shortfall[s] for s in range(len(arr)))/(1-alpha)
        objective=(1-risk)*mean+risk*lower
        # The exact expectation optimum supplies a valid global upper bound
        # and a feasible first-stage warm start, without pruning risk-feasible
        # multistep curves.  Lower-tail profit CVaR never exceeds the mean.
        warm_options=dict(options,risk_aversion=0.)
        warm_options.pop('log_file',None)
        warm=_optimize_expected(arr,weight,warm_options)
        mean_upper=float(warm['certificate']['objective_bound_cny'])+1e-6
        model.addConstr(mean<=mean_upper,name='exact_mean_upper_bound')
        model.addConstr(objective<=mean_upper,name='risk_objective_upper_bound')
        for j in range(SEGMENTS):
            b[j].Start=round(warm['c_E'][j]/PRICE_TICK);c[j].Start=warm['c_E'][j]
        for length in ONLINE_LENGTHS:on_choice[length].Start=int(length==warm['online_hours'])
        for t in range(24):u[t].Start=warm['u'][t]
        # Auxiliary LP duals certify a redundant bound on this risk objective,
        # not on its mean component.  The complete native model still solves
        # and returns the final action; there is no flat-action early return.
        try:
            from .risk_bounds import prepare_risk_bounds
        except ImportError:
            from risk_bounds import prepare_risk_bounds
        risk_auxiliary=prepare_risk_bounds(arr,weight,risk,alpha,normalized=True,
            options=dict(threads=int(options.get('threads',1)),seed=int(options.get('seed',0)),
                cut_margin_cny=.001))
        model.addConstr(objective<=risk_auxiliary['risk_objective_cut_rhs_cny'],
            name='certified_risk_hull_upper_bound')
        risk_start=risk_auxiliary['start_decision']
        for j in range(SEGMENTS):
            b[j].Start=round(risk_start['c_E'][j]/PRICE_TICK);c[j].Start=risk_start['c_E'][j]
        for length in ONLINE_LENGTHS:on_choice[length].Start=int(length==risk_start['online_hours'])
        for t in range(24):u[t].Start=risk_start['u'][t]
        eta.Start=risk_auxiliary['start_certificate']['eta_cny']
        for s in range(len(arr)):
            shortfall[s].Start=risk_auxiliary['start_certificate']['shortfall_cny'][s]
    model.setObjective(objective,GRB.MAXIMIZE)
    model.update();build_seconds=time.perf_counter()-started
    model.optimize()
    status=int(model.Status)
    if model.SolCount==0:
        model.dispose();raise RuntimeError(f'Fire Gurobi has no feasible solution; status={status}')
    primary_obj=float(model.ObjVal);bound=float(model.ObjBound);gap=float(model.MIPGap)
    if status!=GRB.OPTIMAL and not options.get('allow_suboptimal',False):
        model.dispose();raise RuntimeError(f'Fire Gurobi did not close the required gap: status={status}, objective={primary_obj}, bound={bound}, gap={gap}')
    length=max(ONLINE_LENGTHS,key=lambda L:on_choice[L].X)
    quote=np.array([round(b[j].X)*PRICE_TICK for j in range(SEGMENTS)])
    decision=_decision(quote,length)
    realized=np.array([settle(decision,o)['profit'] for o in arr])
    expected=float(weight@realized)
    if risk>0:
        # Exact weighted lower-tail average of the finite scenario distribution.
        order=np.argsort(realized,kind='stable');remaining=1-alpha;tail=0.
        for idx in order:
            mass=min(remaining,float(weight[idx]));tail+=mass*realized[idx];remaining-=mass
            if remaining<=1e-14:break
        tail/=(1-alpha);reconstructed=(1-risk)*expected+risk*tail
    else:tail=expected;reconstructed=expected
    error=float(reconstructed-primary_obj)
    if abs(error)>.1:
        model.dispose();raise AssertionError(f'Model/environment objective mismatch: {error} CNY')
    certificate=dict(solver='Gurobi',version='.'.join(map(str,gp.gurobi.version())),status=status,
        optimal=status==GRB.OPTIMAL,objective_cny=primary_obj,objective_bound_cny=bound,mip_gap=gap,
        objective_reconstruction_difference_cny=error,expected_profit_cny=expected,lower_tail_profit_cny=tail,
        risk_aversion=risk,risk_alpha=alpha,internal_scenarios=len(arr),
        runtime_seconds=float(model.Runtime),build_seconds=build_seconds,total_seconds=time.perf_counter()-started,
        variable_count=int(model.NumVars),binary_count=int(model.NumBinVars),integer_count=int(model.NumIntVars),
        constraint_count=int(model.NumConstrs),general_constraint_count=int(model.NumGenConstrs),
        solution_count=int(model.SolCount),node_count=float(model.NodeCount),
        constraint_violation=float(model.ConstrVio),bound_violation=float(model.BoundVio),integer_violation=float(model.IntVio),
        threads=int(options.get('threads',1)),seed=int(options.get('seed',0)),
        requested_relative_gap=float(options.get('mip_gap',0.)),requested_absolute_gap_cny=float(options.get('absolute_gap_cny',.01)),
        formulation='Complete ten-bid integer-cent MILP with exact piecewise linear compensation',
        deterministic_tie_rule='Fixed variable/constraint insertion order, one thread and fixed seed; no realized data used to choose an objective tie')
    if risk>0:
        certificate.update(warm_start='Risk-feasible flat endpoint optimum supplies a start only; the complete native ten-bid model still optimizes and returns the final action',
            expected_profit_global_upper_bound_cny=mean_upper,
            warm_start_seconds=warm['certificate']['total_seconds']+risk_auxiliary['total_seconds'],
            expectation_bound_preparation_seconds=warm['certificate']['total_seconds'],
            risk_acceleration_version=risk_auxiliary['module_version'],
            risk_objective_global_upper_bound_cny=risk_auxiliary['upper_bound_cny'],
            risk_objective_cut_margin_cny=risk_auxiliary['additional_cut_margin_cny'],
            risk_objective_cut_rhs_cny=risk_auxiliary['risk_objective_cut_rhs_cny'],
            risk_bound_certificate=risk_auxiliary,
            complete_native_solver_executed=True,
            native_domain_and_objective_unchanged=True,
            tied_optimum_search_note='The additional redundant constraint and changed MIPStart can alter which equal optimum Gurobi finds; identical individual bids with the previous native search are not promised. No realized outcomes are used to choose a tie.',
            solver_subproblems=dict(complete_native_milp=1,
                expectation_bound_primary=1,
                expectation_bound_tie=int(warm['certificate'].get('tie_candidates',1)>1),
                risk_feasible_start_milp=1,global_risk_hull_lp=1,
                fixed_commitment_risk_hull_lps=len(risk_auxiliary['commitment_upper_certificates'])))
    decision.update(certificate=certificate,internal_objective=primary_obj,obj_value=primary_obj,internal_expected_profit=expected)
    model.dispose()
    return decision
