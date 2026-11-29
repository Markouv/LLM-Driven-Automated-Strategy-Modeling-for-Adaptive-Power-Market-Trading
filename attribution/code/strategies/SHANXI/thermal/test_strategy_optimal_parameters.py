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
import unittest
Path = _workspace.WorkspacePath


CODE_PATH = Path(__file__).with_name("strategy_optimal.py")
DOC_PATH = (
    _workspace.WorkspacePath(_workspace.resolve_path('code/data/rules/SHANXI/rule_shanxi/Fire/strategy_optimal.txt'))
)


class FireStrategyParameterTest(unittest.TestCase):
    def test_running_limits_are_inputs_not_decision_variables(self):
        tree = ast.parse(CODE_PATH.read_text(encoding="utf-8"))

        addvars_targets = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.Assign):
                continue
            if not isinstance(node.value, ast.Call):
                continue
            func = node.value.func
            if not (isinstance(func, ast.Attribute) and func.attr == "addVars"):
                continue
            for target in node.targets:
                if isinstance(target, ast.Name):
                    addvars_targets.append(target.id)

        self.assertNotIn("P_min_s", addvars_targets)
        self.assertNotIn("P_max_s", addvars_targets)

        source = CODE_PATH.read_text(encoding="utf-8")
        self.assertIn('"P_min_s": [0.30 * 300.0] * 5', source)
        self.assertIn('"P_max_s": [300.0] * 5', source)

    def test_segment_widths_are_fixed_inputs_not_decision_variables(self):
        tree = ast.parse(CODE_PATH.read_text(encoding="utf-8"))

        addvars_targets = []
        addvar_targets = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.Assign):
                continue
            if not isinstance(node.value, ast.Call):
                continue
            func = node.value.func
            if not isinstance(func, ast.Attribute):
                continue
            for target in node.targets:
                if not isinstance(target, ast.Name):
                    continue
                if func.attr == "addVars":
                    addvars_targets.append(target.id)
                if func.attr == "addVar":
                    addvar_targets.append(target.id)

        self.assertNotIn("W_seg", addvars_targets)
        self.assertNotIn("R_range", addvar_targets)

        source = CODE_PATH.read_text(encoding="utf-8")
        self.assertIn('"W": [21.0] * 10', source)
        self.assertIn('params.get("W"', source)

    def test_default_example_uses_ten_segments(self):
        source = CODE_PATH.read_text(encoding="utf-8")

        self.assertIn('"M": 10', source)
        self.assertIn(
            '"MC": [225.0, 232.0, 239.0, 246.0, 253.0, 260.0, 267.0, 274.0, 281.0, 288.0]',
            source,
        )
        doc_text = DOC_PATH.read_text(encoding="utf-8")
        self.assertIn("报价分段集合，$M = 10$", doc_text)
        self.assertIn("$[225,232,239,246,253,260,267,274,281,288]$", doc_text)

    def test_math_model_documents_running_limits_as_parameters(self):
        text = DOC_PATH.read_text(encoding="utf-8")

        self.assertIn("$P_s^{min}$ | MW | 第 $s$ 时段申报运行下限，固定为 $0.30", text)
        self.assertIn("$P_s^{max}$ | MW | 第 $s$ 时段申报运行上限，固定为 $\\overline{P}^{rated}$", text)
        self.assertNotIn("#### 运行参数申报\n\n| 符号 | 类型 | 单位 | 含义 |", text)

    def test_math_model_documents_fixed_segment_widths(self):
        text = DOC_PATH.read_text(encoding="utf-8")

        self.assertIn("$W_m$ | MW | 第 $m$ 段固定出力区间宽度", text)
        self.assertNotIn("| $W_m$ | 连续 | MW | 第 $m$ 段出力区间宽度 |", text)
        self.assertIn("**(C12)** $W_m$ 为输入参数", text)
        self.assertNotIn("各段中标出力（$W_m$ 为决策变量，需线性化）", text)


if __name__ == "__main__":
    unittest.main()
