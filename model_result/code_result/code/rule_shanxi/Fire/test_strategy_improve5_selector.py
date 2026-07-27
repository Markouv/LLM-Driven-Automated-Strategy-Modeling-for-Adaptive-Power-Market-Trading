import importlib.util
import unittest
from pathlib import Path


CODE_PATH = Path(__file__).with_name("strategy_improve5.py")


def load_strategy_module():
    spec = importlib.util.spec_from_file_location("strategy_improve5", CODE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StrategyImprove5SelectorTest(unittest.TestCase):
    def test_selects_candidate_with_higher_settlement_profit(self):
        strategy = load_strategy_module()
        candidates = [
            ("continuous", {"profit": 10.0}),
            ("discrete", {"profit": 25.0}),
        ]

        label, result, settled = strategy._select_best_settlement_candidate(
            candidates,
            market_data={"da_price": [], "rt_price": [], "actual_load": []},
            settle_func=lambda result, **kwargs: {"total_profit": result["profit"]},
        )

        self.assertEqual(label, "discrete")
        self.assertEqual(result["profit"], 25.0)
        self.assertEqual(result["selected_candidate"], "discrete")
        self.assertEqual(result["selected_settlement_total_profit"], 25.0)
        self.assertEqual(settled["total_profit"], 25.0)


if __name__ == "__main__":
    unittest.main()
