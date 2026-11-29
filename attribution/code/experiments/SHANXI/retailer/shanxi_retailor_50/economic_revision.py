"""Economic attribution, coherent forecast scenarios and past-only acceptance.

No model-provider client or file access is used in the decision functions. The
agent-authored candidate family is fixed before replay; the code computes the
case-specific evidence and selection. It is not a simulation of LLM responses.
"""
from __future__ import annotations

from itertools import combinations
from math import factorial
import numpy as np

VARIABLES = ("load", "lt_price", "da_price")
COSTS = ("spread_cost", "deficit_cost", "excess_cost", "dev_neg_cost", "dev_pos_cost")
RULES = dict(window_days=7, proposal_days=3, validation_days=4,
             attribution_coverage=.80, mean_shrinkage_prior_days=7,
             acceptance_noninferior_days=3, monetary_tolerance_cny=.01,
             bid_price=2000., risk_objective="expected_original_settlement_cost",
             extra_cvar_weight=0., fallback="fixed")
FIXED = dict(name="fixed", family="point", columns=[])
ROLLING = dict(name="joint_saa", family="raw_joint", columns=[0, 1, 2])


def cost_components(q, outcomes):
    """Original settlement costs, broadcast over any leading dimensions."""
    load, lt, da = (outcomes[..., j] for j in range(3))
    clear = q * (lt <= RULES["bid_price"])
    spread = lt - da
    pos, neg = np.maximum(spread, 0), np.maximum(-spread, 0)
    return np.stack([spread * clear,
        1.5 * pos * np.maximum(.30 * load - q, 0),
        1.2 * neg * np.maximum(q - 1.08 * load, 0),
        1.1 * pos * np.maximum(.20 * load - clear, 0),
        .9 * neg * np.maximum(clear - .55 * load, 0)], axis=-1)


def solve_joint_outcomes(current, upper, outcomes):
    """Exact convex piecewise-linear solution for fixed-cap bid prices.

    A shared bid is evaluated against the SAME joint outcome in every revenue
    and penalty term. Enumerating all hinges plus both bounds is equivalent to
    the sample-average LP, including internal outcomes above the price cap.
    """
    outcomes = np.asarray(outcomes, dtype=float)
    assert outcomes.ndim == 3 and outcomes.shape[1:] == (24, 3)
    assert len(outcomes) > 0 and np.isfinite(outcomes).all()
    upper = np.asarray(upper, dtype=float)
    load = outcomes[:, :, 0]
    knots = np.concatenate([np.zeros((1, 24)), upper[None], .30 * load,
                            1.08 * load, .20 * load, .55 * load], axis=0)
    knots = np.clip(knots, 0., upper[None])
    # Candidate x outcome x hour x cost component.
    costs = cost_components(knots[:, None, :], outcomes[None]).sum(axis=-1).mean(axis=1)
    chosen = costs.argmin(axis=0)
    q = knots[chosen, np.arange(24)]
    return dict(Q_bid=q, Q_bid_segment=np.repeat((q / 2)[:, None], 2, axis=1),
        P_bid=np.full((24, 2), RULES["bid_price"]),
        Q_LT_clear=q * (np.asarray(current)[:, 1] <= RULES["bid_price"]),
        obj_value=float(costs[chosen, np.arange(24)].sum()), internal_scenarios=len(outcomes))


def original_point(current, upper=None):
    current = np.asarray(current, dtype=float)
    return solve_joint_outcomes(current, 1.2 * current[:, 0] if upper is None else upper,
                                current[None])


def model_outcomes(spec, current, history_forecast, history_actual):
    """Joint daily residual blocks; no independently combined price quantiles.

    Calibrated families use historical actual/forecast load ratios and additive
    price errors. Hour-specific means shrink toward their pooled 24-hour mean
    with weight D/(D+7); deviations around those means retain joint dependence.
    """
    current = np.asarray(current, dtype=float)
    hf, ha = np.asarray(history_forecast), np.asarray(history_actual)
    assert hf.shape == ha.shape and len(hf) <= RULES["window_days"]
    family = spec["family"]
    if family == "point" or not len(hf):
        return current[None].copy()
    if family == "raw_joint":
        return np.maximum(current[None] - (hf - ha), 0.)
    assert family in ("calibrated_joint", "calibrated_point")
    d = len(hf)
    adjustments = ha - hf
    # A zero load forecast has no identifiable multiplicative correction;
    # retain neutral ratio for that observation rather than divide by zero.
    adjustments[:, :, 0] = np.divide(ha[:, :, 0], hf[:, :, 0],
        out=np.ones_like(ha[:, :, 0]), where=hf[:, :, 0] > 1e-9)
    hourly_mean = adjustments.mean(axis=0)
    pooled_mean = adjustments.mean(axis=(0, 1))
    weight = d / (d + RULES["mean_shrinkage_prior_days"])
    shrunk_mean = weight * hourly_mean + (1 - weight) * pooled_mean
    calibrated = adjustments - hourly_mean[None] + shrunk_mean[None]
    result = np.broadcast_to(current, (d, 24, 3)).copy()
    for j in spec["columns"]:
        result[:, :, j] = (current[None, :, j] * calibrated[:, :, j] if j == 0
                           else current[None, :, j] + calibrated[:, :, j])
    if family == "calibrated_point":
        result = result.mean(axis=0, keepdims=True)
    return np.maximum(result, 0.)


def solve_policy(spec, current, history_forecast, history_actual, upper=None):
    current = np.asarray(current, dtype=float)
    outcomes = model_outcomes(spec, current, history_forecast, history_actual)
    return solve_joint_outcomes(current, 1.2 * current[:, 0] if upper is None else upper, outcomes)


def monetary_attribution(forecast, actual, dates):
    """Shapley input-error effects in CNY under the fixed physical reference.

    All eight decisions retain the factual forecast's common quantity bound.
    All are independently valued in the SAME observed market. The benchmark
    permits perfect input information, but retains the original fixed bid price;
    it must not be confused with the unrestricted-price Groundtruth reference.
    """
    forecast, actual = np.asarray(forecast), np.asarray(actual)
    assert forecast.shape == actual.shape and len(forecast) == len(dates)
    rows, coalitions = [], []
    for day in range(len(forecast)):
        values, by_component = {}, {}
        upper = 1.2 * forecast[day, :, 0]
        for mask in range(8):
            inputs = forecast[day].copy()
            for j in range(3):
                if mask & (1 << j):
                    inputs[:, j] = actual[day, :, j]
            result = original_point(inputs, upper)
            comp = cost_components(result["Q_bid"], actual[day]).sum(axis=0)
            values[mask] = -float(comp.sum())
            by_component[mask] = comp
            coalitions.append(dict(date=str(dates[day]), corrected_mask=mask,
                corrected_variables=[VARIABLES[j] for j in range(3) if mask & (1 << j)],
                realized_profit_cny=values[mask]))
        contributions = np.zeros((3, 5))
        for j in range(3):
            others = [k for k in range(3) if k != j]
            for size in range(3):
                for subset in combinations(others, size):
                    mask = sum(1 << k for k in subset)
                    weight = factorial(size) * factorial(2 - size) / factorial(3)
                    contributions[j] += weight * (by_component[mask] - by_component[mask | (1 << j)])
        regret = values[7] - values[0]
        assert regret >= -1e-6
        assert abs(contributions.sum() - regret) < 1e-5
        spread_pred = forecast[day, :, 1] - forecast[day, :, 2]
        spread_true = actual[day, :, 1] - actual[day, :, 2]
        sign_equal = np.sign(spread_pred) == np.sign(spread_true)
        scale = np.maximum(np.mean(np.abs(actual[day]), axis=0), 1e-9)
        nmae = np.mean(np.abs(forecast[day] - actual[day]), axis=0) / scale
        rows.append(dict(date=str(dates[day]), factual_profit_cny=values[0],
            same_price_oracle_profit_cny=values[7], decision_regret_cny=regret,
            monetary_contributions_cny={name:float(contributions[j].sum()) for j,name in enumerate(VARIABLES)},
            contribution_by_cost_cny={name:{cost:float(contributions[j,k]) for k,cost in enumerate(COSTS)}
                                      for j,name in enumerate(VARIABLES)},
            normalized_mae={name:float(nmae[j]) for j,name in enumerate(VARIABLES)},
            spread_direction_accuracy=float(sign_equal.mean()),
            spread_direction_error_hours=int((~sign_equal).sum())))
    totals = {name:sum(r["monetary_contributions_cny"][name] for r in rows) for name in VARIABLES}
    return dict(metric_version="monetary_counterfactual_v1", information_end=str(dates[-1]),
        historical_days=len(rows), reference_model="original_fixed_price_original_settlement",
        interpretation="Forecast-error contributions under a controlled physical reference; signed contributions include interactions, not raw MAE or dual sensitivity",
        total_decision_regret_cny=sum(r["decision_regret_cny"] for r in rows),
        monetary_contributions_cny=totals, daily=rows, coalitions=coalitions)


def propose_candidates(proposal_attribution):
    contribution = proposal_attribution["monetary_contributions_cny"]
    positive = np.array([max(0., contribution[k]) for k in VARIABLES])
    order = sorted(range(3), key=lambda j:(-positive[j], j))
    selected, cumulative = [], 0.
    if positive.sum() > RULES["monetary_tolerance_cny"]:
        for j in order:
            if positive[j] <= 0:
                continue
            selected.append(j); cumulative += positive[j]
            if cumulative >= RULES["attribution_coverage"] * positive.sum():
                break
    candidates = [ROLLING.copy(), dict(name="pooled_joint_saa", family="calibrated_joint", columns=[0, 1, 2])]
    if selected:
        selected.sort()
        if selected != [0, 1, 2]:
            candidates.append(dict(name="attribution_joint_saa", family="calibrated_joint", columns=selected))
        candidates.append(dict(name="attribution_point", family="calibrated_point", columns=selected))
    return candidates, [VARIABLES[j] for j in selected]


def economic_acceptance(candidates, forecast, actual, dates):
    """Four chronological validation days, each with only earlier observations.

    Candidate STRUCTURES/variable sets must already be fixed using the first
    three days. Error estimates may update as each validation day is settled.
    Selection is a historical deployment criterion, not a significance test or
    a guarantee of future outperformance.
    """
    from trading import settle
    assert len(forecast) == len(actual) == len(dates) == RULES["window_days"]
    scored = []
    for i in range(RULES["proposal_days"], RULES["window_days"]):
        for spec in [FIXED] + candidates:
            result = solve_policy(spec, forecast[i], forecast[:i], actual[:i])
            realized = settle(result, actual[i])
            scored.append(dict(date=str(dates[i]), last_history_date=str(dates[i-1]),
                history_days=i, candidate=spec["name"], profit=realized["profit"]))
    fixed = {r["date"]:r["profit"] for r in scored if r["candidate"] == "fixed"}
    rolling = {r["date"]:r["profit"] for r in scored if r["candidate"] == "joint_saa"}
    details = []
    tol = RULES["monetary_tolerance_cny"]
    for spec in candidates:
        own = [r for r in scored if r["candidate"] == spec["name"]]
        delta = np.array([r["profit"] - fixed[r["date"]] for r in own])
        n_noninferior = int((delta >= -tol).sum())
        accepted = bool(delta.sum() > tol and n_noninferior >= RULES["acceptance_noninferior_days"])
        details.append(dict(spec=spec, passed=accepted, profit=sum(r["profit"] for r in own),
            gain_vs_fixed_cny=float(delta.sum()), noninferior_days_vs_fixed=n_noninferior,
            worst_day_gain_vs_fixed_cny=float(delta.min()),
            gain_vs_rolling_cny=sum(r["profit"] - rolling[r["date"]] for r in own),
            reason="positive cumulative gain and at least 3 of 4 noninferior days" if accepted
                else "failed the predeclared historical economic criterion"))
    eligible = [d for d in details if d["passed"]]
    selected = max(eligible, key=lambda d:d["profit"])["spec"] if eligible else FIXED.copy()
    return dict(accepted_new_policy=selected["name"] != "fixed", selected_spec=selected,
        selection="maximum historical validation profit among passing candidates; fixed fallback",
        proposal_end=str(dates[RULES["proposal_days"]-1]), validation_start=str(dates[RULES["proposal_days"]]),
        information_end=str(dates[-1]), candidates=details, daily_validation=scored)


def build_week(forecast, actual, dates):
    """No test-period inputs are accepted by the weekly design interface."""
    assert np.asarray(forecast).shape == np.asarray(actual).shape == (7, 24, 3)
    training = monetary_attribution(forecast[:3], actual[:3], dates[:3])
    candidates, focus = propose_candidates(training)
    acceptance = economic_acceptance(candidates, forecast, actual, dates)
    full = monetary_attribution(forecast, actual, dates)
    return dict(proposal_attribution=training, historical_attribution=full,
        attribution_focus=focus, candidates=candidates, acceptance=acceptance)
