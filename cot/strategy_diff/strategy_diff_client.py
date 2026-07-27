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
                transport=httpx.HTTPTransport(proxy="http://127.0.0.1:33210"),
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

    API_KEY = "YOUR_API_KEY"
    BASE_URL = os.environ.get("OPENAI_BASE_URL", None)
    MODEL = "gpt-5.4"

    ORIGINAL = open("rules/rule1/rule1_strategy.txt", "r", encoding="utf-8").read()

    REFINED = open("extract/extract_model_20260314_180752.md", "r", encoding="utf-8").read()

    differ = StrategyDiffer(
        api_key=API_KEY,
        base_url=BASE_URL,
        model=MODEL,
    )

    report = differ.diff(ORIGINAL, REFINED)
    report = report.replace("\[", "$$").replace("\]", "$$").replace("\(", "$").replace("\)", "$")

    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"strategy_diff/strategy_diff_{ts}.md"
    with open(path, "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print(f"\n📄 对比报告已保存：{path}")