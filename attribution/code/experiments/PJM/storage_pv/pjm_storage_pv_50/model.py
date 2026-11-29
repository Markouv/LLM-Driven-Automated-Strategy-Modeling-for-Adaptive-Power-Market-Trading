"""Shared Gurobi day-ahead planner, causal real-time executor and cash ledger.

Only current PV is observed during operation. Future PV and every RT price used
in an operational objective come from the frozen distribution. Scenario recourse
is planning information: only the common first action is executed. All physical
parameters and terminal conditions below are shared by every method.
"""
from __future__ import annotations

import copy
from functools import lru_cache
import json
import pickle
import time

import gurobipy as gp
from gurobipy import GRB
import numpy as np

MODEL_VERSION = 'pjm_common_daily_v1'
KEYS = ('da_price', 'rt_price', 'da_pv', 'rt_pv')
WIDTHS = dict(da_price=24, rt_price=48, da_pv=24, rt_pv=48)
PV_CAP = 150.0
POWER = 50.0
ENERGY = 200.0
ETA = float(np.sqrt(.85))
RAMP = 30.0
DEGRADATION = 2.5
MAX_SCENARIOS = 7
OPTION_KEYS = {'da_mode', 'risk_weight', 'risk_alpha', 'throughput_penalty',
               'soc_target', 'soc_penalty', 'charge_max', 'discharge_max', 'energy_max'}


@lru_cache(maxsize=1)
def environment():
    env = gp.Env(empty=True)
    env.setParam('OutputFlag', 0)
    env.start()
    return env


def protocol():
    return dict(version=MODEL_VERSION, PV_MW=PV_CAP, battery_MW=POWER,
        battery_MWh=ENERGY, eta_charge=ETA, eta_discharge=ETA,
        net_injection_MW=[-50, 100], da_commitment_MW=[-50, 100],
        initial_energy_MWh=0, terminal_energy_MWh=0, initial_charge_MW=0,
        initial_discharge_MW=0, terminal_power='No additional zero-power equality',
        RT_total_charge_and_discharge_ramp_MW=RAMP, RT_interval_hours=.5,
        DA_auxiliary_plan_ramp='No ramp restriction; actual RT ramp enforced',
        degradation_dollars_per_MWh_total_throughput=DEGRADATION,
        current_PV='Observed interval-average proxy, identical for all methods',
        RT_prices='Forecast only until the action has executed',
        terminal_rule='Independent day, energy zero at both endpoints',
        risk='Weighted expected utility and lower-tail CVaR; RT utility is operating cash, excluding frozen DA commitment constants',
        fixed_DA='Original sequential physical point-prediction plan without alpha forcing; auxiliary plan constraints are policy restrictions, not common market permissions',
        DA_spread='Common bounded financial commitment; optimizes forecast DA minus hourly mean RT price',
        simultaneous_charge_discharge='Forbidden by binary mode',
        stochastic_nonanticipativity='All DA commitments common; RT first charge/discharge/PV action common, future scenario recourse only a plan',
        max_internal_scenarios=MAX_SCENARIOS, solver='Gurobi', MIPGap=0,
        MIPGapAbs=1e-7, FeasibilityTol=1e-8, OptimalityTol=1e-9)


def _vec(value, n, name):
    v = np.asarray(value, dtype=float)
    if v.ndim == 0:
        v = np.full(n, float(v))
    if v.shape != (n,) or not np.isfinite(v).all():
        raise ValueError(f'{name}: expected finite shape {(n,)}, got {v.shape}')
    return v


def fixed_distribution(forecast):
    return dict(center={k: np.asarray(forecast[k], float).tolist() for k in KEYS},
        residuals={k: np.zeros((1, WIDTHS[k])).tolist() for k in KEYS},
        weights=[1.0], options={'da_mode': 'physical'})


def _options(options):
    x = dict(options or {})
    unknown = set(x)-OPTION_KEYS
    if unknown:
        raise ValueError(f'Unknown planner options: {sorted(unknown)}')
    o = dict(da_mode=x.get('da_mode', 'physical'), risk_weight=float(x.get('risk_weight', 0)),
        risk_alpha=float(x.get('risk_alpha', .9)),
        throughput_penalty=float(x.get('throughput_penalty', 0)),
        soc_penalty=float(x.get('soc_penalty', 0)))
    if o['da_mode'] not in ('physical', 'spread'):
        raise ValueError('da_mode must be physical or spread')
    if not (0 <= o['risk_weight'] <= 1 and 0 < o['risk_alpha'] < 1):
        raise ValueError('Invalid risk mixture/tail probability')
    if any(not np.isfinite(v) for k,v in o.items() if k!='da_mode'):
        raise ValueError('Nonfinite options')
    if min(o['throughput_penalty'], o['soc_penalty']) < 0:
        raise ValueError('Auxiliary cost penalties must be nonnegative')
    for name, limit in [('charge_max', POWER), ('discharge_max', POWER), ('energy_max', ENERGY)]:
        a = _vec(x.get(name, limit), 48, name)
        if np.any(a < 0) or np.any(a > limit):
            raise ValueError(f'{name} cannot relax physical bounds')
        o[name] = a.tolist()
    target = _vec(x.get('soc_target', 0), 48, 'soc_target')
    if np.any(target < 0) or np.any(target > ENERGY):
        raise ValueError('soc_target uses MWh in [0,200]')
    o['soc_target'] = target.tolist()
    return o


def prepare_distribution(distribution, overrides=None):
    center = {k: _vec(distribution['center'][k], WIDTHS[k], k) for k in KEYS}
    if overrides:
        if set(overrides)-set(KEYS):
            raise ValueError('Unknown counterfactual factor')
        center.update({k: _vec(v, WIDTHS[k], k) for k,v in overrides.items()})
    w = np.asarray(distribution['weights'], float)
    if w.ndim != 1 or not 1 <= len(w) <= MAX_SCENARIOS or not np.isfinite(w).all() or np.any(w < 0) or w.sum() <= 0:
        raise ValueError('Invalid internal scenario weights/count')
    w = w / w.sum()
    scenarios = {}
    for k in KEYS:
        residual = np.asarray(distribution['residuals'][k], float)
        if residual.shape != (len(w), WIDTHS[k]) or not np.isfinite(residual).all():
            raise ValueError(f'Invalid residual array: {k}')
        v = center[k][None,:] + residual
        scenarios[k] = np.clip(v, 0, 1) if k.endswith('pv') else v
    return scenarios, w, _options(distribution.get('options', {}))


def _model(name):
    m = gp.Model(name, env=environment())
    for k,v in dict(OutputFlag=0, Threads=1, Seed=0, MIPGap=0, MIPGapAbs=1e-7,
                    FeasibilityTol=1e-8, IntFeasTol=1e-8, OptimalityTol=1e-9).items():
        m.setParam(k,v)
    return m


def _optimize(m):
    m.optimize()
    if m.Status != GRB.OPTIMAL:
        raise RuntimeError(f'{m.ModelName}: Gurobi status {m.Status}')
    bound = float(m.ObjBound) if m.IsMIP else float(m.ObjVal)
    result = dict(status=int(m.Status), status_name='OPTIMAL', objective=float(m.ObjVal),
                  objective_bound=bound, absolute_gap=abs(float(m.ObjVal)-bound),
                  relative_gap=float(m.MIPGap) if m.IsMIP else 0., runtime=float(m.Runtime),
                  node_count=float(m.NodeCount) if m.IsMIP else 0., backend='Gurobi',
                  variables=int(m.NumVars), constraints=int(m.NumConstrs))
    if result['absolute_gap'] > 1e-5:
        # A numerical OPTIMAL status can coexist with a bound discrepancy larger
        # than the unchanged cash-comparison precision guard. Re-solve only that
        # same model: no strategy, objective, constraint or economic test changes.
        parameter_names = ('MIPGap', 'MIPGapAbs', 'FeasibilityTol', 'IntFeasTol',
                           'OptimalityTol', 'NumericFocus', 'IntegralityFocus')

        def attempt_record(evidence, changes):
            return dict(**evidence, model_name=m.ModelName,
                parameter_changes=changes,
                parameters={k: getattr(m.Params, k) for k in parameter_names},
                constraint_violation=float(m.ConstrVio),
                bound_violation=float(m.BoundVio), integrality_violation=float(m.IntVio))

        attempts = [attempt_record(result, {})]
        original_gap = result['absolute_gap']
        retry_settings = (
            {'IntegralityFocus': 1},
            {'IntegralityFocus': 1, 'FeasibilityTol': 1e-9,
             'IntFeasTol': 1e-9, 'NumericFocus': 3},
        )
        for changes in retry_settings:
            m.reset()
            for name, value in changes.items():
                m.setParam(name, value)
            m.optimize()
            if m.Status != GRB.OPTIMAL:
                attempts.append(dict(status=int(m.Status), model_name=m.ModelName,
                    parameter_changes=changes, runtime=float(m.Runtime)))
                continue
            bound = float(m.ObjBound) if m.IsMIP else float(m.ObjVal)
            result = dict(status=int(m.Status), status_name='OPTIMAL', objective=float(m.ObjVal),
                objective_bound=bound, absolute_gap=abs(float(m.ObjVal)-bound),
                relative_gap=float(m.MIPGap) if m.IsMIP else 0., runtime=float(m.Runtime),
                node_count=float(m.NodeCount) if m.IsMIP else 0., backend='Gurobi',
                variables=int(m.NumVars), constraints=int(m.NumConstrs))
            attempts.append(attempt_record(result, changes))
            if result['absolute_gap'] <= 1e-5:
                result['numerical_retry'] = dict(
                    retry_reason='OPTIMAL status with objective-bound gap above unchanged 1e-5 guard',
                    original_absolute_gap=original_gap, required_absolute_gap=1e-5,
                    retry_count=len(attempts)-1, attempts=attempts,
                    total_solver_runtime=sum(a['runtime'] for a in attempts),
                    objective_and_constraints_unchanged=True,
                    strategy_and_economic_rules_unchanged=True)
                return result
        raise RuntimeError('Unresolved optimizer objective gap after bounded numerical retries: '
                           + json.dumps(attempts))
    return result


def _risk_objective(m, profit, weights, options):
    expected = gp.quicksum(float(w)*p for w,p in zip(weights, profit))
    risk = options['risk_weight']
    if risk == 0 or len(profit)==1:
        return expected
    eta = m.addVar(lb=-GRB.INFINITY, name='lower_tail_threshold')
    short = m.addVars(len(profit), lb=0, name='lower_tail_shortfall')
    m.addConstrs((short[s] >= eta-profit[s] for s in range(len(profit))))
    lower = eta - gp.quicksum(float(w)*short[s] for s,w in enumerate(weights))/(1-options['risk_alpha'])
    return (1-risk)*expected + risk*lower


def _physics(m, pv, dt, energy0, charge0, discharge0, options, indices, ramp=True):
    """PV in MW, shape (S,T); total charge aggregates solar and grid sources."""
    S,T = pv.shape
    c = m.addVars(S,T,lb=0,ub=POWER,name='charge')
    d = m.addVars(S,T,lb=0,ub=POWER,name='discharge')
    u = m.addVars(S,T,lb=0,name='pv_used')
    e = m.addVars(S,T,lb=0,ub=ENERGY,name='energy')
    n = m.addVars(S,T,lb=-50,ub=100,name='net')
    b = m.addVars(S,T,vtype=GRB.BINARY,name='discharging')
    deviations = m.addVars(S,T,lb=0,name='soc_target_deviation') if options['soc_penalty'] else None
    for s in range(S):
        for t,idx in enumerate(indices):
            # Internal planning limits remain hard. An author cannot evade common
            # physics, and must choose limits preserving recursive feasibility.
            m.addConstr(c[s,t] <= options['charge_max'][idx]*(1-b[s,t]))
            m.addConstr(d[s,t] <= options['discharge_max'][idx]*b[s,t])
            m.addConstr(e[s,t] <= options['energy_max'][idx])
            m.addConstr(u[s,t] <= float(pv[s,t]))
            m.addConstr(n[s,t] == u[s,t]+d[s,t]-c[s,t])
            prior_e = energy0 if t==0 else e[s,t-1]
            m.addConstr(e[s,t] == prior_e+dt*(ETA*c[s,t]-d[s,t]/ETA))
            if ramp:
                prior_c = charge0 if t==0 else c[s,t-1]
                prior_d = discharge0 if t==0 else d[s,t-1]
                m.addConstr(c[s,t]-prior_c <= RAMP)
                m.addConstr(prior_c-c[s,t] <= RAMP)
                m.addConstr(d[s,t]-prior_d <= RAMP)
                m.addConstr(prior_d-d[s,t] <= RAMP)
            if deviations is not None:
                target = options['soc_target'][idx]
                m.addConstr(deviations[s,t] >= e[s,t]-target)
                m.addConstr(deviations[s,t] >= target-e[s,t])
        m.addConstr(e[s,T-1] == 0)
    return dict(charge=c,discharge=d,pv_used=u,energy=e,net_injection=n,dev=deviations)


def _utility(v, price, s, T, dt, cash_degradation, options):
    obj = gp.quicksum(float(price[s,t])*v['net_injection'][s,t]*dt
        -(cash_degradation+options['throughput_penalty'])*(v['charge'][s,t]+v['discharge'][s,t])*dt for t in range(T))
    if v['dev'] is not None:
        obj -= options['soc_penalty']*gp.quicksum(v['dev'][s,t]*dt for t in range(T))
    return obj


@lru_cache(maxsize=256)
def _da_cached(blob):
    x,w,o = pickle.loads(blob)
    S=len(w)
    m=_model('PJM_DA_'+o['da_mode'])
    q=m.addVars(24,lb=-50,ub=100,name='da_commitment')
    if o['da_mode']=='physical':
        v=_physics(m, x['da_pv']*PV_CAP, 1., 0., 0., 0.,o,list(range(1,48,2)),ramp=False)
        for s in range(S):
            m.addConstrs(q[t]==v['net_injection'][s,t] for t in range(24))
        utility=[_utility(v,x['da_price'],s,24,1.,0.,o) for s in range(S)]
    else:
        spread=x['da_price']-x['rt_price'].reshape(S,24,2).mean(2)
        utility=[gp.quicksum(float(spread[s,t])*q[t] for t in range(24)) for s in range(S)]
    m.setObjective(_risk_objective(m,utility,w,o),GRB.MAXIMIZE)
    evidence=_optimize(m)
    result=dict(q=[float(q[t].X) for t in range(24)],solver=evidence)
    m.dispose()
    return result


@lru_cache(maxsize=128)
def _rt_cached(blob):
    price,pv,w,o,observed_pv = pickle.loads(blob)
    S=len(w);energy=0.;prev_c=prev_d=0.
    actions={k:[] for k in ['charge','discharge','pv_used','net_injection','curtailment']}
    actions['energy']=[0.]; evidence=[]
    for start in range(48):
        horizon=48-start
        pv_plan=pv[:,start:].copy()*PV_CAP
        pv_plan[:,0]=float(observed_pv[start])*PV_CAP
        m=_model(f'PJM_RT_{start:02d}')
        v=_physics(m,pv_plan,.5,energy,prev_c,prev_d,o,list(range(start,48)))
        for s in range(1,S):
            for key in ('charge','discharge','pv_used'):
                m.addConstr(v[key][s,0]==v[key][0,0])
        utility=[_utility(v,price[:,start:],s,horizon,.5,DEGRADATION,o) for s in range(S)]
        m.setObjective(_risk_objective(m,utility,w,o),GRB.MAXIMIZE)
        ev=_optimize(m);ev['time_index']=start;evidence.append(ev)
        for key in ('charge','discharge','pv_used','net_injection'):
            actions[key].append(float(v[key][0,0].X))
        energy=float(v['energy'][0,0].X)
        actions['energy'].append(energy)
        actions['curtailment'].append(float(observed_pv[start]*PV_CAP-actions['pv_used'][-1]))
        prev_c=actions['charge'][-1];prev_d=actions['discharge'][-1]
        m.dispose()
    actions['soc']=(np.array(actions['energy'])/ENERGY).tolist()
    return dict(actions=actions,solver=evidence)


def settle(actions, actual):
    q=np.asarray(actions['da_commitment'])
    net=np.asarray(actions['net_injection'])
    da=float(np.dot(np.asarray(actual['da_price']),q))
    rt=float(.5*np.dot(np.asarray(actual['rt_price']),net-np.repeat(q,2)))
    deg=float(DEGRADATION*.5*(np.sum(actions['charge'])+np.sum(actions['discharge'])))
    return dict(da_revenue=da,rt_deviation_revenue=rt,degradation_cost=deg,
                curtailment_cost=0.,net_profit=da+rt-deg)


def run_day(forecast, actual, distribution, overrides=None):
    started=time.perf_counter()
    x,w,o=prepare_distribution(distribution,overrides)
    # forecast is retained in the public API as the author's original input; only
    # the explicitly prepared effective distribution enters decision objectives.
    actual={k:_vec(actual[k],WIDTHS[k],f'actual.{k}') for k in KEYS}
    if np.any(actual['rt_pv']<0) or np.any(actual['rt_pv']>1):
        raise ValueError('Actual PV must satisfy the common capacity boundary')
    da_x={k:x[k] for k in ('da_price','da_pv')}
    if o['da_mode']=='spread':da_x['rt_price']=x['rt_price']
    da=_da_cached(pickle.dumps((da_x,w,o),protocol=5))
    rt_o={**o,'da_mode':'physical'} # DA mode does not alter real-time operating utility.
    rt=_rt_cached(pickle.dumps((x['rt_price'],x['rt_pv'],w,rt_o,actual['rt_pv']),protocol=5))
    actions=copy.deepcopy(rt['actions']);actions['da_commitment']=list(da['q'])
    cash=settle(actions,actual)
    result=dict(profit=cash['net_profit'],cash_components=cash,actions=actions,
        solver=dict(da=copy.deepcopy(da['solver']),rt=copy.deepcopy(rt['solver']),
            solve_count=49, backend='Gurobi', elapsed_seconds=time.perf_counter()-started,
            note='solve_count is logical solves; exact cached identical optimization inputs reuse stored Gurobi decisions'),
        calibration=dict(source='Supplied policy distribution; model does not read history'),
        model_version=MODEL_VERSION)
    result['physical_check']=validate_result(result,actual)
    return result


def run_groundtruth(actual):
    started=time.perf_counter();o=_options({})
    a={k:_vec(actual[k],WIDTHS[k],k) for k in KEYS}
    m=_model('PJM_common_groundtruth')
    q=m.addVars(24,lb=-50,ub=100,name='da_commitment')
    v=_physics(m,a['rt_pv'][None,:]*PV_CAP,.5,0.,0.,0.,o,list(range(48)))
    op=_utility(v,a['rt_price'][None,:],0,48,.5,DEGRADATION,o)
    spread=a['da_price']-a['rt_price'].reshape(24,2).mean(1)
    m.setObjective(op+gp.quicksum(float(spread[t])*q[t] for t in range(24)),GRB.MAXIMIZE)
    ev=_optimize(m)
    actions={k:[float(v[k][0,t].X) for t in range(48)] for k in ('charge','discharge','pv_used','net_injection')}
    actions['energy']=[0.]+[float(v['energy'][0,t].X) for t in range(48)]
    actions['soc']=(np.array(actions['energy'])/ENERGY).tolist()
    actions['curtailment']=(a['rt_pv']*PV_CAP-np.array(actions['pv_used'])).tolist()
    actions['da_commitment']=[float(q[t].X) for t in range(24)]
    cash=settle(actions,a)
    result=dict(profit=cash['net_profit'],cash_components=cash,actions=actions,
        solver=dict(joint=ev,solve_count=1,backend='Gurobi',elapsed_seconds=time.perf_counter()-started),
        model_version=MODEL_VERSION)
    if abs(result['profit']-ev['objective'])>1e-5:raise AssertionError('Oracle cash mismatch')
    result['physical_check']=validate_result(result,a)
    m.dispose();return result


solve_groundtruth=run_groundtruth


def validate_result(result, actual, tolerance=2e-5):
    a={k:np.asarray(v,float) for k,v in result['actions'].items()}
    c,d,e,n,u=a['charge'],a['discharge'],a['energy'],a['net_injection'],a['pv_used']
    pv=np.asarray(actual['rt_pv'])*PV_CAP
    violations=dict(energy_balance=float(np.max(abs(np.diff(e)-.5*(ETA*c-d/ETA)))),
        bus_balance=float(np.max(abs(n-u-d+c))), initial_energy=abs(float(e[0])),
        terminal_energy=abs(float(e[-1])),charge_upper=max(0.,float(c.max()-50)),
        discharge_upper=max(0.,float(d.max()-50)),energy_upper=max(0.,float(e.max()-200)),
        nonnegative=max(0.,float(-min(c.min(),d.min(),e.min(),u.min()))),
        pv_upper=max(0.,float(np.max(u-pv))), import_limit=max(0.,float(-50-n.min())),
        export_limit=max(0.,float(n.max()-100)),
        charge_ramp=max(0.,float(np.max(abs(np.diff(np.r_[0.,c])))-30)),
        discharge_ramp=max(0.,float(np.max(abs(np.diff(np.r_[0.,d])))-30)),
        simultaneous=max(0.,float(np.minimum(c,d).max())),
        commitment=max(0.,float(a['da_commitment'].max()-100),float(-50-a['da_commitment'].min())),
        curtailment_balance=float(np.max(abs(a['curtailment']+u-pv))),
        settlement=abs(float(result['profit'])-settle(result['actions'],actual)['net_profit']))
    worst=max(violations.values())
    if worst>tolerance:raise AssertionError(f'Physical/cash violation {violations}')
    return dict(passed=True,max_violation=worst,residuals=violations)


def clear_caches():
    _da_cached.cache_clear();_rt_cached.cache_clear()
