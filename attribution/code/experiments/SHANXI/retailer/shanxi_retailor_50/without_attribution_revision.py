"""No-attribution counterpart of the saved offline revision.

The active proposal generator fixes one controller before evaluation. Each case uses general
forecast-error feedback; no counterfactual, oracle, constraint sensitivity or
saved attribution decision enters this module. Candidate templates, their order,
calibration, settlement, and chronological acceptance match economic_revision.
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


import ast
Path = _workspace.WorkspacePath
import numpy as np

from economic_revision import RULES, VARIABLES, ROLLING, economic_acceptance

PROPOSAL_PROTOCOL = dict(
    information="historical forecasts, actual observations, and ordinary realized trading feedback",
    excluded_information=["monetary counterfactual contributions", "oracle profits",
                          "constraint sensitivity", "attribution rankings", "other branch priority masks"],
    priority_score="mean absolute forecast error divided by mean absolute actual value, over the first three historical days",
    priority_coverage=RULES["attribution_coverage"],
    candidate_template_order=["raw_joint", "calibrated_joint_all", "calibrated_joint_focus", "calibrated_point_focus"],
    duplicate_rule="omit the focused joint template if its variables already include all three inputs",
    selection_parameters_tuned_on_evaluation_profit=False,
    backend="proposal-based fixed controller, case evidence computed offline",
    external_api_calls=0,
)


def general_forecast_feedback(forecast, actual, dates):
    forecast, actual = np.asarray(forecast), np.asarray(actual)
    assert forecast.shape == actual.shape and forecast.shape[1:] == (24, 3)
    assert len(forecast) == len(dates)
    errors = forecast - actual
    flat_error = errors.reshape(-1, 3)
    scale = np.mean(np.abs(actual), axis=(0, 1))
    normalized_mae = np.mean(np.abs(errors), axis=(0, 1)) / np.maximum(scale, 1e-9)
    stats = {}
    for j, name in enumerate(VARIABLES):
        column = flat_error[:, j]
        stats[name] = dict(bias=float(column.mean()), mae=float(abs(column).mean()),
            standard_deviation=float(column.std(ddof=1)),
            mean_absolute_actual=float(scale[j]), normalized_mae=float(normalized_mae[j]),
            q05=float(np.quantile(column,.05)), median=float(np.median(column)),
            q95=float(np.quantile(column,.95)),
            unit="MW" if j == 0 else "CNY/MWh")
    return dict(information_end=str(dates[-1]), historical_days=len(dates),
        error_sign="forecast minus actual", forecast_error_statistics=stats,
        included_attribution_information=False)


def propose_without_attribution(feedback):
    # The same coverage, ordering and duplicate rule as the saved attribution
    # controller. Only the information used to prioritize inputs is replaced.
    scores=np.array([feedback["forecast_error_statistics"][name]["normalized_mae"] for name in VARIABLES])
    order=sorted(range(3), key=lambda j:(-scores[j],j))
    selected=[];cumulative=0.
    if scores.sum()>0:
        for j in order:
            if scores[j]<=0:continue
            selected.append(j);cumulative+=scores[j]
            if cumulative>=RULES["attribution_coverage"]*scores.sum():break
    candidates=[ROLLING.copy(),dict(name="pooled_joint_saa",family="calibrated_joint",columns=[0,1,2])]
    if selected:
        selected.sort()
        if selected != [0,1,2]:
            candidates.append(dict(name="error_priority_joint_saa",family="calibrated_joint",columns=selected))
        candidates.append(dict(name="error_priority_point",family="calibrated_point",columns=selected))
    return candidates,[VARIABLES[j] for j in selected]


def build_week_without(forecast,actual,dates):
    """Only the already observed seven-day window is accepted by this API."""
    assert np.asarray(forecast).shape == np.asarray(actual).shape == (7,24,3)
    proposal=general_forecast_feedback(forecast[:3],actual[:3],dates[:3])
    candidates,focus=propose_without_attribution(proposal)
    acceptance=economic_acceptance(candidates,forecast,actual,dates)
    return dict(proposal_feedback=proposal, general_feedback=general_forecast_feedback(forecast,actual,dates),
        error_priority_variables=focus,candidates=candidates,acceptance=acceptance)


def policy_source_without(spec):
    """Export the identical decision mathematics without unused attribution code."""
    source=(Path(__file__).with_name("economic_revision.py")).read_text()
    tree=ast.parse(source)
    functions={"cost_components","solve_joint_outcomes","model_outcomes","solve_policy"}
    constants={"RULES"}
    keep=[]
    for node in tree.body:
        if isinstance(node,(ast.Import,ast.ImportFrom)):
            if isinstance(node,ast.Import) and any(a.name=="numpy" for a in node.names):keep.append(node)
        elif isinstance(node,ast.FunctionDef) and node.name in functions:keep.append(node)
        elif isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in constants for t in node.targets):keep.append(node)
    core=ast.unparse(ast.Module(body=keep,type_ignores=[]))
    return core+'\n\nDEPLOYED_SPEC = '+repr(spec)+'''

def solve_strategy(params):
    current = np.column_stack([params['forecast_load'], params['lt_price'], params['da_price']])
    hf = np.asarray(params.get('history_forecast', np.zeros((0,24,3))))
    ha = np.asarray(params.get('history_actual', np.zeros((0,24,3))))
    return solve_policy(DEPLOYED_SPEC, current, hf, ha, params['bid_quantity_upper_bound'])
'''
