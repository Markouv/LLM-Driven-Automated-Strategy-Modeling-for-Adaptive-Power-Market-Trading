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
import unittest
Path = _workspace.WorkspacePath


CODE_PATH = Path(__file__).with_name("strategy_improve5.py")


def load_strategy_module():
    spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "strategy_improve5", CODE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sample_params():
    return {
        "P_rated": 300.0,
        "UT": 24,
        "DT": 8,
        "rho_up": 0.015,
        "rho_dn": 0.015,
        "C_SU": 500000.0,
        "C_NL": 15000.0,
        "MC": [225.0],
        "P_base": 332.0,
        "P_min_s": [90.0] * 5,
        "P_max_s": [300.0] * 5,
        "M": 1,
        "W": [210.0],
        "pi_DA": [250.0] * 24,
        "pi_RT": [100.0] * 24,
        "p_RT_hat": [180.0] * 24,
        "f_FR": [9.0, 10.0, 13.0, 14.0, 9.0],
        "D_R": [45.0, 65.0, 80.0, 90.0, 55.0],
        "K_s": [1.25, 1.30, 1.35, 1.35, 1.25],
        "u0": 1,
        "T_on_init": 72,
        "p_init": 180.0,
        "bias_DA": 5.24,
        "MAE_DA": 77.87,
        "epsilon_DA": 12.0,
        "sigma_DA": 91.31,
        "kappa_DA": 0.7,
        "Gamma_accept": 80.0,
        "beta_up": 0.6,
        "beta_dn": 0.4,
        "epsilon_c": 1e-6,
        "MIPGap": 0.05,
        "TimeLimit": 120,
    }


class StrategyImprove5Test(unittest.TestCase):
    def test_compensation_deviation_split_has_bounded_optimum(self):
        strategy = load_strategy_module()

        result = strategy.solve_strategy(sample_params())

        self.assertEqual(result["status"], "Optimal")
        for hour in result["hourly_results"]:
            self.assertAlmostEqual(
                hour["Q_over"] - hour["Q_under"],
                hour["n_dev"],
                places=5,
            )
            self.assertAlmostEqual(
                hour["Q_over"] + hour["Q_under"],
                abs(hour["n_dev"]),
                places=5,
            )


if __name__ == "__main__":
    unittest.main()
