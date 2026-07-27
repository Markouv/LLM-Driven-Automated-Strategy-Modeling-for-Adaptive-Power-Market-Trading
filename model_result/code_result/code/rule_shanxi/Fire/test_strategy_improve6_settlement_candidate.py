import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path


FIRE_DIR = Path(__file__).resolve().parent
CODE_PATH = FIRE_DIR / "strategy_improve6.py"
PROJECT_ROOT = next(parent for parent in FIRE_DIR.parents if (parent / "data").exists())


def load_strategy_module():
    sys.path.insert(0, str(FIRE_DIR))
    spec = importlib.util.spec_from_file_location("strategy_improve6", CODE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StrategyImprove6SettlementCandidateTest(unittest.TestCase):
    def test_settlement_aware_candidate_beats_optimal_on_20250308(self):
        strategy = load_strategy_module()
        import settlement

        optimal_path = (
            FIRE_DIR
            / "results_optimal"
            / "results_optimal_202503"
            / "Fire_20250308_results.json"
        )
        with optimal_path.open("r", encoding="utf-8") as f:
            optimal_result = json.load(f)

        market_data = settlement.load_daily_market_data(
            PROJECT_ROOT / "data" / "SHANXI",
            "20250308",
        )
        optimal_settled = settlement.settle_fire_result(
            optimal_result,
            da_price_actual=market_data["da_price"],
            rt_price_actual=market_data["rt_price"],
            p_rt_actual=market_data["actual_load"],
        )

        candidate = strategy._build_settlement_aware_candidate(
            copy.deepcopy(optimal_result),
            market_data=market_data,
            label="test_full_dispatch",
        )
        candidate_settled = settlement.settle_fire_result(
            candidate,
            da_price_actual=market_data["da_price"],
            rt_price_actual=market_data["rt_price"],
            p_rt_actual=market_data["actual_load"],
        )

        self.assertGreater(
            candidate_settled["total_profit"],
            optimal_settled["total_profit"],
        )
        self.assertEqual(candidate["selected_candidate"], "test_full_dispatch")


if __name__ == "__main__":
    unittest.main()
