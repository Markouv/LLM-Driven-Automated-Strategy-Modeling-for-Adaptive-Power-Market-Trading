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

# strategy_diff_client.py
# 策略对比客户端

import os
import time
from datetime import datetime
from openai import OpenAI
import httpx

from strategy_diff_prompt import (
    strategy_diff_prompt,
    build_diff_message,
)

class StrategyDiffer:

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
        )
        self.model   = model
        self.verbose = verbose

    # ─────────────────────────────────────────
    # 主入口
    # ─────────────────────────────────────────
    def diff(
        self,
        original_model: str,
        refined_model: str,
    ) -> str:
        """
        输入：
          original_model - 原策略模型描述
          refined_model  - 改进后策略模型描述

        输出：结构化变动对比报告
        """
        self._log("🔍 开始策略对比分析...")

        response = self._call([
            {"role": "system", "content": strategy_diff_prompt["system_prompt"]},
            {"role": "user",   "content": build_diff_message(
                original_model, refined_model
            )},
        ])

        self._log("✅ 策略对比完成")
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
    import argparse
    parser = argparse.ArgumentParser(description="Compare two supplied strategy formulations using an LLM.")
    parser.add_argument("--original-model", type=Path, required=True)
    parser.add_argument("--refined-model", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", "gpt-5.4"))
    args = parser.parse_args()
    differ = StrategyDiffer(
        api_key=os.environ.get("OPENAI_API_KEY", ""),
        base_url=os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1",
        model=args.model,
    )
    report = differ.diff(args.original_model.read_text(encoding="utf-8"),
                         args.refined_model.read_text(encoding="utf-8"))
    report = report.replace(r"\[", "$$").replace(r"\]", "$$").replace(r"\(", "$").replace(r"\)", "$")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(f"Saved strategy comparison: {args.output}")
