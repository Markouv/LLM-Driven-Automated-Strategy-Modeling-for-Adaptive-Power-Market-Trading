import importlib.util
import unittest
from pathlib import Path

import numpy as np


CODE_PATH = Path(__file__).with_name("strategy_improve7_heuristic.py")


def load_strategy_module():
    spec = importlib.util.spec_from_file_location("strategy_improve7_heuristic", CODE_PATH)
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
        "bias_DA": 2.0,
        "bias_RT": -3.0,
        "bias_p": -4.0,
        "epsilon": 0.01,
        "MIPGap": 0.05,
        "TimeLimit": 120,
    }


class StrategyImprove7HeuristicBiasOnlyTest(unittest.TestCase):
    def test_uses_optimal_structure_with_bias_corrected_inputs_only(self):
        strategy = load_strategy_module()

        result = strategy.solve_strategy(sample_params())

        self.assertEqual(result["status"], "Optimal")
        self.assertIn("p_rt", result)
        self.assertNotIn("d_up", result)
        self.assertNotIn("d_dn", result)
        self.assertNotIn("selected_candidate", result)
        np.testing.assert_allclose(result["pi_DA_adj"], [248.0] * 24)
        np.testing.assert_allclose(result["pi_RT_adj"], [103.0] * 24)
        np.testing.assert_allclose(result["p_RT_hat_adj"], [184.0] * 24)
        for hour in result["hourly_results"]:
            self.assertIn("p_rt", hour)
            self.assertIn("pi_DA_adj", hour)
            self.assertIn("pi_RT_adj", hour)
            self.assertIn("p_RT_hat_adj", hour)
            self.assertNotIn("d_up", hour)
            self.assertNotIn("d_dn", hour)
            self.assertNotIn("accept_ratio", hour["segments"][0])
            self.assertNotIn("soft_clear_ratio", hour["segments"][0])


if __name__ == "__main__":
    unittest.main()
