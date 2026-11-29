"""Gurobi backend for the frozen, manually authored proposal generator policies.

Only the numerical backend changes. Joint outcomes, weights, permitted price
levels, cost coefficients and bounds come from the archived policy unchanged.
Gurobi minimizes the physical piecewise-linear cost, not a table of costs
precomputed by the enumeration optimizer. Quantity hinge selectors reproduce
the old optimizer's finite optimal representative set and deterministic ties.
"""
from __future__ import annotations

import gurobipy as gp
from gurobipy import GRB
import numpy as np

from policy_replay_support import inputs, physical_cost, pack

_ENV = None
_OBSERVER = None


def environment():
    global _ENV
    if _ENV is None:
        _ENV = gp.Env(empty=True)
        _ENV.setParam('OutputFlag', 0)
        _ENV.start()
    return _ENV


def set_observer(callback):
    """Optional post-solve recorder; never supplies or modifies a decision."""
    global _OBSERVER
    _OBSERVER = callback


def _unique_first(values):
    seen = set(); kept = []; ranks = []
    for i, v in enumerate(values):
        v = float(v)
        if v not in seen:
            seen.add(v); kept.append(v); ranks.append(i)
    return np.array(kept), np.array(ranks)


def _hour(obs, upper, weights, price_grid, capped, hour):
    load, lt, da = obs.T
    if capped:
        pairs = np.array([[2000., 2000.]])
        raw = np.r_[0., upper, .30*load, 1.08*load, .20*load, .55*load]
    else:
        prices = np.unique(np.r_[0., 2000., lt[(lt >= 0) & (lt <= 2000)]]) if price_grid is None else np.unique(price_grid)
        assert np.all((prices >= 0) & (prices <= 2000))
        pairs = np.array(sorted([(a, b) for i, a in enumerate(prices) for b in prices[i:]], key=lambda p: (-sum(p), -p[1])))
        raw = np.r_[0., upper, .30*load, 1.08*load, .20*load, .55*load, .40*load, 1.10*load]
    knots, ranks = _unique_first(np.clip(raw, 0, upper))
    fractions = (pairs[:, :, None] >= lt[None, None, :]).mean(axis=1)
    m = gp.Model(f'agent_hour_{hour:02d}', env=environment())
    m.Params.Threads = 1
    m.Params.OutputFlag = 0
    m.Params.FeasibilityTol = 1e-9
    m.Params.IntFeasTol = 1e-9
    m.Params.OptimalityTol = 1e-9
    m.Params.MIPGap = 0.
    m.Params.MIPGapAbs = 1e-9
    m.Params.TimeLimit = 120.
    # On the locally installed 12.0.1 build, automatic presolve on a degenerate
    # multiobjective case returned a bound/constraint-violating solution despite
    # OPTIMAL status. Disable those reductions consistently for every case.
    m.Params.Presolve = 0
    m.Params.MultiObjPre = 0
    # A nearly flat hour in the full-period replay produced a false optimal
    # representative at the default numerical setting despite zero reported
    # primal violations. Higher numerical focus resolves the independently
    # reproduced case without changing its feasible bids or monetary objective.
    m.Params.NumericFocus = 3
    q = m.addVar(lb=0., ub=float(upper), name='Q_bid')
    choose_price = m.addVars(len(pairs), vtype=GRB.BINARY, name='price_pair')
    part = m.addVars(len(pairs), lb=0., ub=float(upper), name='quantity_by_pair')
    choose_q = m.addVars(len(knots), vtype=GRB.BINARY, name='quantity_hinge')
    m.addConstr(choose_price.sum() == 1, name='one_price_pair')
    m.addConstr(part.sum() == q, name='total_quantity')
    for j in range(len(pairs)):
        m.addConstr(part[j] <= float(upper)*choose_price[j])
    m.addConstr(choose_q.sum() == 1, name='one_optimal_representative')
    m.addConstr(q == gp.quicksum(float(v)*choose_q[j] for j, v in enumerate(knots)), name='quantity_representative')
    slack = m.addVars(len(obs), 4, lb=0., name='cost_hinge')
    cost = gp.LinExpr()
    for k, (demand, long_price, day_price) in enumerate(obs):
        clear = gp.quicksum(float(fractions[j, k])*part[j] for j in range(len(pairs)))
        m.addConstr(slack[k, 0] >= .30*float(demand)-q)
        m.addConstr(slack[k, 1] >= q-1.08*float(demand))
        m.addConstr(slack[k, 2] >= .20*float(demand)-clear)
        m.addConstr(slack[k, 3] >= clear-.55*float(demand))
        delta = float(long_price-day_price)
        cost += float(weights[k])*(delta*clear
            +1.5*max(delta, 0)*slack[k, 0]+1.2*max(-delta, 0)*slack[k, 1]
            +1.1*max(delta, 0)*slack[k, 2]+.9*max(-delta, 0)*slack[k, 3])
    # Same ordering as np.argmin over [ordered price pairs, original hinges].
    # Solve the monetary model first, then the deterministic tie rule. Fixing
    # the physical reconstruction (rather than an understated solver objective)
    # avoids excluding equivalent bids through floating-point slack residuals.
    tie = (len(raw)+1)*gp.quicksum(j*choose_price[j] for j in range(len(pairs)))
    tie += gp.quicksum(int(ranks[j])*choose_q[j] for j in range(len(knots)))
    m.setObjective(cost, GRB.MINIMIZE)
    m.optimize()
    if m.Status != GRB.OPTIMAL:
        status = m.Status; m.dispose()
        raise RuntimeError(f'Gurobi nonoptimal status {status}, hour {hour}')
    primary_quality = max(float(m.ConstrVio), float(m.BoundVio), float(m.IntVio))
    if primary_quality > 1e-6:
        raise RuntimeError(f'Gurobi infeasible primary solution: {primary_quality}')
    initial_pi = int(np.argmax([choose_price[j].X for j in range(len(pairs))]))
    initial_qi = int(np.argmax([choose_q[j].X for j in range(len(knots))]))
    initial_quantity = float(knots[initial_qi])
    primary_physical_cost = float(np.dot(weights, physical_cost(initial_quantity, initial_quantity*fractions[initial_pi], obs)))
    primary_runtime = float(m.Runtime); primary_nodes = float(m.NodeCount)
    primary_bound = float(m.ObjBound); primary_solver_cost = float(m.ObjVal)
    if abs(primary_physical_cost-primary_solver_cost) > 1e-4:
        raise RuntimeError('Primary physical/model cost mismatch')
    tie_tolerance = 1e-7  # CNY, far below the unchanged 0.01-CNY economic gate.
    m.addConstr(cost <= primary_physical_cost+tie_tolerance, name='preserve_primary_optimum')
    m.setObjective(tie, GRB.MINIMIZE)
    m.optimize()
    if m.Status != GRB.OPTIMAL:
        raise RuntimeError(f'Gurobi tie optimization status {m.Status}, hour {hour}')
    passes = [dict(objectives_completed=1, status=2, objective_cny=primary_solver_cost,
        bound_cny=primary_bound, reconstructed_cost_cny=primary_physical_cost),
        dict(objectives_completed=2, status=2, objective_tie_rank=float(m.ObjVal), bound_tie_rank=float(m.ObjBound))]
    quality = dict(max_constraint_violation=float(m.ConstrVio),
        max_bound_violation=float(m.BoundVio), max_integer_violation=float(m.IntVio))
    if max(quality.values()) > 1e-6:
        raise RuntimeError(f'Gurobi infeasible returned solution, hour {hour}: {quality}')
    pi = int(np.argmax([choose_price[j].X for j in range(len(pairs))]))
    qi = int(np.argmax([choose_q[j].X for j in range(len(knots))]))
    # Decode the exact coefficients of the selected binary variables; avoid
    # rounding a computed bid price across an empirical clearing threshold.
    quantity = float(knots[qi]); prices = pairs[pi].copy()
    actual_cost = float(np.dot(weights, physical_cost(quantity, quantity*fractions[pi], obs)))
    model_cost = float(cost.getValue())
    if actual_cost > primary_physical_cost+1e-5:
        raise RuntimeError('Tie selection materially degraded primary objective')
    if abs(model_cost-actual_cost) > 1e-4:
        raise RuntimeError(f'Gurobi cost reconstruction mismatch {model_cost-actual_cost}; '
            f'hour={hour}, q={q.X}, decoded_q={quantity}, pair={pi}, '
            f'price_choices={[v.X for v in choose_price.values()]}, '
            f'quantity_parts={[v.X for v in part.values()]}, '
            f'quantity_choices={[v.X for v in choose_q.values()]}, '
            f'constraint_violation={m.ConstrVio}, integer_violation={m.IntVio}')
    trace = dict(hour=hour, status=int(m.Status), status_name='OPTIMAL',
        objective_cny=actual_cost, linear_model_objective_cny=model_cost,
        selected_price_pair_index=pi, selected_quantity_original_index=int(ranks[qi]),
        price_pairs=len(pairs), quantity_representatives=len(knots), internal_scenarios=len(obs),
        runtime_seconds=primary_runtime+float(m.Runtime), node_count=primary_nodes+float(m.NodeCount),
        variables=int(m.NumVars), constraints=int(m.NumConstrs), objective_passes=passes,
        **quality, presolve=0, multiobjective_presolve=0, numeric_focus=3,
        primary_max_violation=primary_quality, tie_cost_tolerance_cny=tie_tolerance,
        feasibility_tolerance=1e-9, integrality_tolerance=1e-9,
        relative_mip_gap_target=0., absolute_mip_gap_target=1e-9)
    m.dispose()
    return quantity, prices, actual_cost, trace


def _solve(current, upper, outcomes, weights, price_grid, capped):
    x = np.asarray(outcomes, float)
    assert x.ndim == 3 and x.shape[1:] == (24, 3) and np.isfinite(x).all()
    w = np.ones(len(x))/len(x) if weights is None else np.asarray(weights, float)
    assert len(w) == len(x) and np.all(w >= 0) and w.sum() > 0
    w = w/w.sum()
    q = np.zeros(24); prices = np.zeros((24, 2)); objective = 0.; traces = []
    for h in range(24):
        q[h], prices[h], obj, trace = _hour(x[:, h], float(upper[h]), w, price_grid, capped, h)
        objective += obj; traces.append(trace)
    result = pack(current, q, prices, objective, len(x))
    result['solver'] = 'Gurobi'
    result['solver_trace'] = traces
    if _OBSERVER is not None:
        _OBSERVER(current, upper, x, weights, price_grid, capped, result)
    return result


def expected_cap(current, upper, outcomes, weights=None):
    return _solve(current, upper, outcomes, weights, None, True)


def expected_two_price(current, upper, outcomes, weights=None, price_grid=None):
    return _solve(current, upper, outcomes, weights, price_grid, False)


def fixed(params):
    current, hf, ha, upper = inputs(params)
    return expected_cap(current, upper, current[None])

# Module alias for imports in saved policy source.
import sys as _compat_sys
_compat_sys.modules.setdefault('gurobi_agent_replay_support', _compat_sys.modules[__name__])
