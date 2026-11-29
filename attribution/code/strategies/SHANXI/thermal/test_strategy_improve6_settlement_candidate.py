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
import json
import sys
import unittest
Path = _workspace.WorkspacePath


FIRE_DIR = Path(__file__).resolve().parent
CODE_PATH = FIRE_DIR / "strategy_improve6.py"
PROJECT_ROOT = Path(_workspace.CODE_ROOT)


def load_strategy_module():
    sys.path.insert(0, str(FIRE_DIR))
    spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "strategy_improve6", CODE_PATH)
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
            (PROJECT_ROOT / _workspace.resolve_path('code/data/market_data/SHANXI')),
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
