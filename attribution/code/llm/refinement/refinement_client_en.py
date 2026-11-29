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

import os
import time
from datetime import datetime
import argparse
Path = _workspace.WorkspacePath
from openai import OpenAI
import httpx
from refinement_prompt_en import (
    refinement_prompt,
    build_refine_message,
)

class StrategyRefinerLite:

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.openai.com/v1",
        model: str = "gpt-5.4",
        verbose: bool = True,
    ):
        self.client  = OpenAI(
            api_key=api_key,
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=os.environ.get("LLM_PROXY") or None),
                timeout=180.0,
            ),
            base_url=base_url
        )
        self.model   = model
        self.verbose = verbose

    # ─────────────────────────────────────────
    # 主入口
    # ─────────────────────────────────────────
    def refine(
        self,
        advice_report: str,
        current_strategy: str = None,
    ) -> str:
        """
        输入：策略改进建议报告
        输出：改进后的策略逻辑描述报告
        """
        self._log("⚙️  开始策略逻辑改进...")

        response = self._call([
            {"role": "system", "content": refinement_prompt["system_prompt"]},
            {"role": "user",   "content": build_refine_message(
                advice_report, current_strategy
            )},
        ])

        self._log("✅ 策略逻辑改进完成")
        return response

    # ─────────────────────────────────────────
    # API 调用
    # ─────────────────────────────────────────
    def _call(
        self,
        messages: list,
        temperature: float = 0.1,
        retry: int = 3,
    ) -> str:
        for attempt in range(retry):
            try:
                self._log(f"   📡 API调用（第{attempt+1}次）...")
                resp = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=temperature,
                )
                return resp.choices[0].message.content
            except Exception as e:
                self._log(f"   ⚠️  调用失败：{e}")
                if attempt < retry - 1:
                    time.sleep(2 ** attempt)
                else:
                    raise

    def _log(self, msg: str):
        if self.verbose:
            print(msg)

# ─────────────────────────────────────────────
# 快速测试入口
# ─────────────────────────────────────────────
if __name__ == "__main__":
    API_KEY = os.environ.get("OPENAI_API_KEY", "")
    BASE_URL = os.environ.get("OPENAI_BASE_URL", 'https://api.uniapi.io/v1')
    MODEL = "gpt-5.4"
    script_dir = Path(__file__).resolve().parent
    cot_dir = script_dir.parent

    parser = argparse.ArgumentParser(description="Generate refined strategy logic from advice report.")
    parser.add_argument("--advice-report", type=Path, required=True, help="Path to the strategy advice markdown file.")
    parser.add_argument(
        "--current-strategy",
        type=Path,
        default=(cot_dir / _workspace.resolve_path('code/data/rules/PJM/rule_pjm/Storage+PV/strategy_optimal.txt')),
        help="Path to the current strategy description file.",
    )
    parser.add_argument("--timestamp", type=str, default="", help="Optional fixed timestamp tag for output filenames.")
    parser.add_argument("--output", type=Path, default=None, help="Optional explicit output path.")
    args = parser.parse_args()

    CURRENT_STRATEGY = args.current_strategy.read_text(encoding="utf-8")
    ADVICE_REPORT = args.advice_report.read_text(encoding="utf-8")

    refiner = StrategyRefinerLite(
        api_key=API_KEY,
        base_url=BASE_URL,
        model=MODEL,
    )

    report = refiner.refine(ADVICE_REPORT, current_strategy=CURRENT_STRATEGY)

    ts = args.timestamp or datetime.now().strftime("%Y%m%d_%H%M%S")
    path = args.output or (script_dir / f"refinement_pjm/Storage+PV/strategy_refined_{ts}.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.write(report)

    print("\n" + report)
    print(f"\n📄 报告已保存：{path}")