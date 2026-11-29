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
import argparse
Path = _workspace.WorkspacePath
import httpx
from openai import OpenAI
from reflection_prompt_en import (
    reflection_prompt,
    build_strategy_improvement_message,
)

class StrategyAdvisor:

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.openai.com/v1",
        model: str = "gpt-4o",
        use_cot: bool = True,
        verbose: bool = True,
    ):
        self.client  = OpenAI(
            api_key=api_key,
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=os.environ.get("LLM_PROXY") or None),
                timeout=180.0,
            ),
            base_url=base_url,
        )
        self.model   = model
        self.use_cot = use_cot
        self.verbose = verbose

    # ─────────────────────────────────────────
    # Main entry point
    # ─────────────────────────────────────────
    def advise(
        self,
        analysis_report: str,
        current_model: str = None,
        current_code: str = None,
    ) -> str:
        """
        Input: uncertainty / attribution analysis report
        Output: strategy improvement recommendation report
        """
        self._log("🧠 Starting strategy improvement recommendation generation...")

        if self.use_cot:
            return self._cot_pipeline(analysis_report, current_model, current_code)
        else:
            return self._direct(analysis_report, current_model, current_code)

    # ─────────────────────────────────────────
    # Direct inference (single round)
    # ─────────────────────────────────────────
    def _direct(self, analysis_report: str, current_model: str, current_code: str) -> str:
        self._log("   Mode: direct inference")

        response = self._call([
            {"role": "system", "content": reflection_prompt["system_prompt"]},
            {"role": "user",   "content": build_strategy_improvement_message(
                analysis_report, current_model, current_code
            )},
        ])
        return response

    # ─────────────────────────────────────────
    # Chain-of-thought inference (two rounds)
    # ─────────────────────────────────────────
    def _cot_pipeline(self, analysis_report: str, current_model: str, current_code: str) -> str:
        """
        Round 1: allow the model to think freely about the problem
        Round 2: generate structured recommendations based on the reasoning
        """
        # ── Round 1: free thinking ──
        self._log("   Round 1: free thinking...")

        think_prompt = build_strategy_improvement_message(
            analysis_report, current_model, current_code
        ) + """
    ---
    Before outputting the formal recommendations, first think through the following points (no required format):

    <thinking>
    1. What is the most serious issue in the analysis report? Why is it serious?
    2. Which exact parts of the model do these issues correspond to?
    3. Which issues can be solved by parameter tuning alone? Which require structural changes? What is the basis for that judgment?
    4. Are there dependency relationships among the recommendations? In what order should they be executed?
    5. What limitations do the recommendations themselves have? Under what conditions might they fail?
    </thinking>

    Complete the thinking first, then output the formal recommendation report."""

        think_result = self._call([
            {"role": "system", "content": reflection_prompt["system_prompt"]},
            {"role": "user",   "content": think_prompt},
        ], temperature=0.4)

        self._log("   Round 1 complete, starting Round 2...")

        # ── Round 2: generate structured recommendations ──
        final_result = self._call([
            {"role": "system",    "content": reflection_prompt["system_prompt"]},
            {"role": "user",      "content": think_prompt},
            {"role": "assistant", "content": think_result},
            {"role": "user",      "content": (
                "Good. Now, based on your reasoning, output the "
                "\"Strategy Improvement Recommendation Report\" strictly in the required format.\n"
                "Notes:\n"
                "- The evidence for each recommendation must cite specific numerical values from the report\n"
                "- Do not repeat the thinking process; output the report directly\n"
                "- You do not need to output the improved model, only the recommendations"
            )},
        ], temperature=0.1)

        self._log("   ✅ Recommendation generation completed")
        return final_result

    # ─────────────────────────────────────────
    # API call
    # ─────────────────────────────────────────
    def _call(
        self,
        messages: list,
        temperature: float = 0.2,
        retry: int = 3,
    ) -> str:
        for attempt in range(retry):
            try:
                resp = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=temperature,
                )
                return resp.choices[0].message.content
            except Exception as e:
                self._log(f"   ⚠️  Call failed (attempt {attempt+1}): {e}")
                if attempt < retry - 1:
                    time.sleep(2 ** attempt)
                else:
                    raise

    def _log(self, msg: str):
        if self.verbose:
            print(msg)

# ─────────────────────────────────────────────
# Quick usage example
# ─────────────────────────────────────────────
if __name__ == "__main__":
    from datetime import datetime

    API_KEY = os.environ.get("OPENAI_API_KEY", "")
    BASE_URL = os.environ.get("OPENAI_BASE_URL", 'https://api.uniapi.io/v1')
    MODEL = "gpt-5.4"
    script_dir = Path(__file__).resolve().parent
    cot_dir = script_dir.parent

    parser = argparse.ArgumentParser(description="Generate strategy advice from attribution analysis.")
    parser.add_argument("--analysis-report", type=Path, required=True, help="Path to the attribution analysis report.")
    parser.add_argument(
        "--current-model",
        type=Path,
        default=(cot_dir / _workspace.resolve_path('code/data/rules/PJM/rule_pjm/Storage+PV/strategy_optimal.txt')),
        help="Path to the current strategy model description.",
    )
    parser.add_argument(
        "--current-code",
        type=Path,
        default=((cot_dir / _workspace.resolve_path('code/attribution/code/strategies/PJM/storage_pv/strategy_old.py'))).resolve(),
        help="Path to the current strategy code file.",
    )
    parser.add_argument("--timestamp", type=str, default="", help="Optional fixed timestamp tag for output filenames.")
    parser.add_argument("--output", type=Path, default=None, help="Optional explicit output path.")
    args = parser.parse_args()

    with args.analysis_report.open("r", encoding="utf-8") as f:
        raw_report = f.read()

    ANALYSIS_REPORT = raw_report
    CURRENT_MODEL = args.current_model.read_text(encoding="utf-8")
    CURRENT_CODE = args.current_code.read_text(encoding="utf-8")
    
    advisor = StrategyAdvisor(
        api_key=API_KEY,
        base_url=BASE_URL,
        model=MODEL,
        use_cot=True,
    )

    report = advisor.advise(ANALYSIS_REPORT, current_model=CURRENT_MODEL, current_code=CURRENT_CODE)

    ts = args.timestamp or datetime.now().strftime('%Y%m%d_%H%M%S')
    path = args.output or (script_dir / f"reflection_pjm/Storage+PV/strategy_advice_{ts}.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print(f"\n📄 Recommendation report saved to: {path}")