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
import sys
import unittest
Path = _workspace.WorkspacePath

import pandas as pd


FIRE_DIR = Path(__file__).resolve().parent
CODE_PATH = FIRE_DIR / "strategy_improve7.py"
PROJECT_ROOT = Path(_workspace.CODE_ROOT)


def load_strategy_module():
    sys.path.insert(0, str(FIRE_DIR))
    spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "strategy_improve7", CODE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def params_for_date(date):
    month_tag = date[:6]
    data_root = (PROJECT_ROOT / _workspace.resolve_path('code/data/market_data/SHANXI'))
    df_price = _workspace.mapped_call(pd.read_csv, [0], data_root / "price" / month_tag / f"{date}.csv")
    df_load = _workspace.mapped_call(pd.read_csv, [0], data_root / "load" / month_tag / f"{date}.csv")

    p_rated = 300.0
    rho_dn = 0.015
    rd = rho_dn * p_rated * 60.0
    return {
        "P_rated": p_rated,
        "UT": 24,
        "DT": 8,
        "rho_up": 0.015,
        "rho_dn": rho_dn,
        "C_SU": 500000.0,
        "C_NL": 15000.0,
        "MC": [225.0, 232.0, 239.0, 246.0, 253.0, 260.0, 267.0, 274.0, 281.0, 288.0],
        "P_base": 332.0,
        "P_min_s": [0.30 * p_rated] * 5,
        "P_max_s": [p_rated] * 5,
        "M": 10,
        "W": [21.0] * 10,
        "pi_DA": df_price["changed_forecast_da_price"].to_numpy(dtype=float),
        "pi_RT": df_price["forecast_rt_price"].to_numpy(dtype=float),
        "p_RT_hat": df_load["forecast_load(MW)"].to_numpy(dtype=float),
        "f_FR": [9.0, 10.0, 13.0, 14.0, 9.0],
        "D_R": [45.0, 65.0, 80.0, 90.0, 55.0],
        "K_s": [1.25, 1.30, 1.35, 1.35, 1.25],
        "u0": 1,
        "T_on_init": 72,
        "p_init": 200.0,
        "epsilon": 0.01,
        "MIPGap": 0.005,
        "TimeLimit": 120,
        "b_DA": 26.18,
        "sigma_DA": 163.43,
        "kappa_DA": 0.5,
        "c_E_eff_max": 800.0,
        "epsilon_safe": 5.0,
        "alpha_RT": 0.0,
        "alpha_comp": 0.0,
        "lambda_dev": 80.0,
        "eta_P": 0.05 * p_rated,
        "eta_R": 0.10 * rd,
    }


class StrategyImprove720241114Test(unittest.TestCase):
    def test_extreme_forecast_day_solves(self):
        strategy = load_strategy_module()

        result = strategy.solve_strategy(params_for_date("20241114"))

        self.assertEqual(result["status"], "Optimal")
        self.assertEqual(len(result["p"]), 24)

    def test_extreme_price_spread_day_solves(self):
        strategy = load_strategy_module()

        result = strategy.solve_strategy(params_for_date("20250514"))

        self.assertEqual(result["status"], "Optimal")
        self.assertEqual(len(result["p"]), 24)


if __name__ == "__main__":
    unittest.main()
