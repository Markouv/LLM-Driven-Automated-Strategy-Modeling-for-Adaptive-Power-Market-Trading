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
from reflection_prompt import (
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
    # 主入口
    # ─────────────────────────────────────────
    def advise(
        self,
        analysis_report: str,
        current_model: str = None,
        current_code: str = None,
    ) -> str:
        """
        输入：不确定性分析报告
        输出：策略改进建议报告
        """
        self._log("🧠 开始策略改进建议生成...")

        if self.use_cot:
            return self._cot_pipeline(analysis_report, current_model, current_code)
        else:
            return self._direct(analysis_report, current_model, current_code)

    # ─────────────────────────────────────────
    # 直接推理（单轮）
    # ─────────────────────────────────────────
    def _direct(self, analysis_report: str, current_model: str, current_code: str) -> str:
        self._log("   模式：直接推理")

        response = self._call([
            {"role": "system", "content": reflection_prompt["system_prompt"]},
            {"role": "user",   "content": build_strategy_improvement_message(
                analysis_report, current_model, current_code
            )},
        ])
        return response

    # ─────────────────────────────────────────
    # 思维链推理（两轮）
    # ─────────────────────────────────────────
    def _cot_pipeline(self, analysis_report: str, current_model: str, current_code: str) -> str:
        """
        第一轮：让模型自由思考问题
        第二轮：基于思考输出结构化建议
        """
        # ── 第一轮：自由思考 ──
        self._log("   第一轮：自由思考...")

        think_prompt = build_strategy_improvement_message(
            analysis_report, current_model, current_code
        ) + """
    ---
    在输出正式建议之前，请先完成以下思考（无需遵循格式）：

    <思考>
    1. 分析报告中最严重的问题是什么？为什么严重？
    2. 这些问题分别对应模型的哪个具体部分？
    3. 哪些问题调参就够了？哪些必须改结构？判断依据是什么？
    4. 各条建议之间有没有依赖关系？应该按什么顺序执行？
    5. 改进建议本身有什么局限？在什么条件下会失效？
    </思考>

    请先完成思考，再输出正式建议报告。"""

        think_result = self._call([
            {"role": "system", "content": reflection_prompt["system_prompt"]},
            {"role": "user",   "content": think_prompt},
        ], temperature=0.4)

        self._log("   第一轮完成，开始第二轮...")

        # ── 第二轮：生成结构化建议 ──
        final_result = self._call([
            {"role": "system",    "content": reflection_prompt["system_prompt"]},
            {"role": "user",      "content": think_prompt},
            {"role": "assistant", "content": think_result},
            {"role": "user",      "content": (
                "很好。现在基于你的思考，严格按照要求的格式输出"
                "【策略改进建议报告】。\n"
                "注意：\n"
                "- 每条建议的数据依据必须引用报告中的具体数值\n"
                "- 不要重复思考过程，直接输出报告\n"
                "- 不需要输出改进后的模型，只需要建议"
            )},
        ], temperature=0.1)

        self._log("   ✅ 建议生成完成")
        return final_result

    # ─────────────────────────────────────────
    # API 调用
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
                self._log(f"   ⚠️  调用失败（第{attempt+1}次）：{e}")
                if attempt < retry - 1:
                    time.sleep(2 ** attempt)
                else:
                    raise

    def _log(self, msg: str):
        if self.verbose:
            print(msg)

# ─────────────────────────────────────────────
# 快速使用示例
# ─────────────────────────────────────────────
if __name__ == "__main__":
    from datetime import datetime

    API_KEY = os.environ.get("OPENAI_API_KEY", "")
    BASE_URL = os.environ.get("OPENAI_BASE_URL", 'https://api.uniapi.io/v1')
    MODEL = "gpt-5.4"
    script_dir = Path(__file__).resolve().parent
    cot_dir = script_dir.parent

    parser = argparse.ArgumentParser(description="根据归因分析报告生成策略改进建议。")
    parser.add_argument("--analysis-report", type=Path, required=True, help="归因分析报告路径。")
    parser.add_argument(
        "--current-model",
        type=Path,
        default=(cot_dir / _workspace.resolve_path('code/data/rules/SHANXI/rule_shanxi/Fire/strategy_optimal.txt')),
        help="当前策略模型描述文件路径。",
    )
    parser.add_argument(
        "--current-code",
        type=Path,
        default=((cot_dir / _workspace.resolve_path('code/attribution/code/strategies/SHANXI/thermal/strategy_old.py'))).resolve(),
        help="当前策略代码文件路径。",
    )
    parser.add_argument("--timestamp", type=str, default="", help="可选的输出文件名时间戳标签。")
    parser.add_argument("--output", type=Path, default=None, help="可选的显式输出路径。")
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
    path = args.output or (script_dir / f"reflection_shanxi/Fire/strategy_advice_{ts}.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print(f"\n📄 建议报告已保存至：{path}")
