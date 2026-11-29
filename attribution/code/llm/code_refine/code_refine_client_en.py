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
import re
import time
import argparse
Path = _workspace.WorkspacePath
import httpx
from openai import OpenAI

from code_refine_prompt_en import (
    code_refine_prompt,
    build_code_refine_message,
)

class CodeRefiner:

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
        refined_strategy: str,
        original_code: str,
    ) -> dict:
        """
        输入：
          refined_strategy - 改进后的策略逻辑描述
          original_code    - 原策略代码

        输出：
          {
            "full_response": 完整LLM输出,
            "new_code":      提取出的新策略代码,
          }
        """
        self._log("⚙️  开始代码改写...")

        response = self._call([
            {"role": "system", "content": code_refine_prompt["system_prompt"]},
            {"role": "user",   "content": build_code_refine_message(
                refined_strategy, original_code
            )},
        ])

        new_code = self._extract_code(response)

        # 语法验证
        validation = self._validate(new_code)
        if not validation["valid"]:
            self._log(f"❌ 语法错误：{validation['error']}，尝试自动修复...")
            new_code = self._fix(new_code, validation["error"], original_code)

        self._log("✅ 代码改写完成")

        return {
            "full_response": response,
            "new_code":      new_code,
        }

    # ─────────────────────────────────────────
    # 语法错误自动修复（单次重试）
    # ─────────────────────────────────────────
    def _fix(
        self,
        broken_code: str,
        error_msg: str,
        original_code: str,
    ) -> str:
        """语法错误时，让模型自我修复"""
        self._log("   🔧 尝试自动修复语法错误...")

        fix_response = self._call([
            {"role": "system", "content": code_refine_prompt["system_prompt"]},
            {"role": "user",   "content": f"""以下代码存在语法错误，请修复后重新输出完整代码。
            错误信息：
            {error_msg}

            有语法错误的代码：
            ```python
            {broken_code}
            参考原始代码（语法正确）：
            ```python
            {original_code}
            请直接输出修复后的完整代码，不需要其他说明。"""},
            ])
        
        fixed_code = self._extract_code(fix_response)
        validation = self._validate(fixed_code)
        if validation["valid"]:
            self._log("   ✅ 自动修复成功")
        else:
            self._log("   ⚠️  自动修复失败，返回原始代码")
            fixed_code = original_code
        return fixed_code
    # ─────────────────────────────────────────
    # 工具方法
    # ─────────────────────────────────────────
    def _extract_code(self, response: str) -> str:
        """提取最长的 python 代码块"""
        matches = re.findall(r"```python\s*(.*?)```", response, re.DOTALL)
        return max(matches, key=len).strip() if matches else ""
    def _validate(self, code: str) -> dict:
        try:
            compile(code, "<string>", "exec")
            return {"valid": True, "error": None}
        except SyntaxError as e:
            return {"valid": False, "error": str(e)}
    def _call(
        self,
        messages: list,
        temperature: float = 0.1,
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

if __name__ == "__main__":
    from datetime import datetime

    API_KEY = os.environ.get("OPENAI_API_KEY", "")
    BASE_URL = os.environ.get("OPENAI_BASE_URL", 'https://api.uniapi.io/v1')
    MODEL = "gpt-5.4"
    script_dir = Path(__file__).resolve().parent
    cot_dir = script_dir.parent

    parser = argparse.ArgumentParser(description="Refine strategy code from refined strategy markdown.")
    parser.add_argument("--refined-strategy", type=Path, required=True, help="Path to the refined strategy or extracted model markdown file.")
    parser.add_argument(
        "--original-code",
        type=Path,
        default=((cot_dir / _workspace.resolve_path('code/attribution/code/strategies/PJM/storage_pv/strategy_old.py'))).resolve(),
        help="Path to the original strategy code.",
    )
    parser.add_argument("--timestamp", type=str, default="", help="Optional fixed timestamp tag for output filenames.")
    parser.add_argument("--output", type=Path, default=None, help="Optional explicit output path.")
    args = parser.parse_args()

    REFINED_STRATEGY = args.refined_strategy.read_text(encoding="utf-8")
    ORIGINAL_CODE = args.original_code.read_text(encoding="utf-8")
    
    refiner = CodeRefiner(
        api_key=API_KEY,
        base_url=BASE_URL,
        model=MODEL,
    )

    result = refiner.refine(REFINED_STRATEGY, ORIGINAL_CODE)

    ts = args.timestamp or datetime.now().strftime('%Y%m%d_%H%M%S')
    path = args.output or (script_dir / f"code_refine_pjm/Storage+PV/code_refine_{ts}.py")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.write(result["new_code"])

    print(result["full_response"])
    print(f"\n📄 代码改写结果已保存至：{path}")