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
