"""Shared numerical helpers; no automatic strategy author or candidate search.

An author supplies one complete build_distribution implementation. Helpers do not
read files, outcomes, attribution, dates or future data. Errors are actual minus
forecast; the executable policy receives only the preceding seven complete days.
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

import copy
import importlib.util
Path = _workspace.WorkspacePath
import numpy as np

KEYS = ('da_price', 'rt_price', 'da_pv', 'rt_pv')
LENGTHS = dict(da_price=24, rt_price=48, da_pv=24, rt_pv=48)
MAX_INTERNAL_SCENARIOS = 7


def arrays(values):
    return {k: np.asarray(values[k], dtype=float).copy() for k in KEYS}


def project(key, values):
    x = np.asarray(values, dtype=float)
    return np.clip(x, 0., 1.) if key.endswith('_pv') else x.copy()


def fixed_distribution(forecast, history_forecasts=None, history_actuals=None):
    return dict(center=arrays(forecast), residuals={k:np.zeros((1,LENGTHS[k])) for k in KEYS},
                weights=np.ones(1), options={'da_mode':'physical'})


def rolling_distribution(forecast, history_forecasts, history_actuals):
    """Frozen baseline: seven joint additive daily error scenarios, equal weights."""
    n = len(history_forecasts['da_price'])
    if n == 0:
        return fixed_distribution(forecast)
    if n != 7:
        raise ValueError('Formal rolling baseline requires exactly seven past days')
    errors={k:np.asarray(history_actuals[k])-np.asarray(history_forecasts[k]) for k in KEYS}
    # Center is the original forecast; every residual is an entire same-day block.
    return dict(center=arrays(forecast), residuals=errors, weights=np.full(n,1/n),
                options={'da_mode':'physical'})


def validate_distribution(value):
    if not isinstance(value,dict): raise TypeError('Distribution must be a dictionary')
    if set(value) - {'center','residuals','weights','options','calibration'}:
        raise ValueError('Unexpected distribution fields')
    d=copy.deepcopy(value)
    w=np.asarray(d['weights'],dtype=float)
    if w.ndim != 1 or not 1 <= len(w) <= MAX_INTERNAL_SCENARIOS:
        raise ValueError('The common internal scenario budget is 1..7')
    if not np.isfinite(w).all() or np.any(w<0) or abs(w.sum()-1)>1e-10:
        raise ValueError('Scenario weights must be finite, nonnegative and sum to one')
    d['weights']=w
    for field in ('center','residuals'):
        if set(d[field]) != set(KEYS): raise ValueError(f'{field} must contain four variables')
        for k,t in LENGTHS.items():
            v=np.asarray(d[field][k],dtype=float)
            shape=(t,) if field=='center' else (len(w),t)
            if v.shape!=shape or not np.isfinite(v).all():
                raise ValueError(f'{field}/{k}: expected finite {shape}, got {v.shape}')
            d[field][k]=v.copy()
    d.setdefault('options',{})
    return d


def load_policy(path):
    """Load a saved author policy locally; imports do not invoke an external API."""
    p=Path(path)
    spec=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], 'pjm_saved_policy_'+p.parent.name,p)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not callable(getattr(module,'build_distribution',None)):
        raise TypeError('Saved strategy must define build_distribution(forecast, history_forecasts, history_actuals)')
    return module.build_distribution


def construct(policy,forecast,history_forecasts,history_actuals):
    # Copies prevent a policy from rewriting truth or later replay inputs.
    f,hf,ha=arrays(forecast),arrays(history_forecasts),arrays(history_actuals)
    n=len(hf['da_price'])
    if n != 7: raise ValueError('All scored, inference and validation days require seven completed calibration days')
    for k in KEYS:
        if hf[k].shape != (7,LENGTHS[k]) or ha[k].shape != hf[k].shape:
            raise ValueError('Unaligned seven-day history')
    return validate_distribution(policy(f,hf,ha))


def calibration_summary(forecast,distribution,history_forecasts,history_actuals):
    """Compressed state only; exact arrays stay in daily execution records."""
    out={}
    w=np.asarray(distribution['weights'])
    for k in KEYS:
        e=np.asarray(history_actuals[k])-np.asarray(history_forecasts[k])
        c=np.asarray(distribution['center'][k]); r=np.asarray(distribution['residuals'][k])
        out[k]=dict(history_days=len(e),actual_minus_forecast_mean=float(e.mean()),
                    actual_minus_forecast_std=float(e.std(ddof=1)),
                    effective_center_shift_mean=float((c-np.asarray(forecast[k])).mean()),
                    weighted_residual_mean=float((w@r).mean()))
    return out
