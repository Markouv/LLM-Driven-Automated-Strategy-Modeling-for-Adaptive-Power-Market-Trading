# llm_client.py
# LLM API 调用与工具调度核心逻辑
# 支持 OpenAI / DeepSeek / 任何兼容 OpenAI 格式的 API

import json
import os
from typing import List, Dict, Any, Optional
from openai import OpenAI
import httpx

from tools import execute_tool
from uncertainty_prompt import uncertainty_analyze_prompt, TOOLS_SCHEMA

class UncertaintyAnalysisClient:
    """
    预测不确定性分析客户端
    负责管理 LLM 对话、工具调用循环、结果汇总
    """

    def __init__(
        self,
        api_key: str = None,
        base_url: str = None,
        model: str = "gpt-4o",
        max_tool_rounds: int = 30,
        verbose: bool = True
    ):
        """
        初始化客户端

        参数:
            api_key:        API密钥（也可通过环境变量 OPENAI_API_KEY 设置）
            base_url:       API地址（DeepSeek等兼容接口需要设置）
            model:          使用的模型名称
            max_tool_rounds: 最大工具调用轮次（防止无限循环）
            verbose:        是否打印工具调用过程
        """
        self.model = model
        self.max_tool_rounds = max_tool_rounds
        self.verbose = verbose

        # 初始化 OpenAI 客户端
        self.client = OpenAI(
            api_key=api_key or os.environ.get("OPENAI_API_KEY", ""),
            base_url=base_url or os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1",
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=os.environ.get("LLM_PROXY") or None),
                timeout=180.0,
            ),
        )

        # 工具调用记录
        self.tool_call_log = []

    def _log(self, msg: str):
        """打印日志"""
        if self.verbose:
            print(msg)

    def _build_user_message(self, input_data: Dict) -> str:
        """
        将输入数据构建为用户消息
        为节省 token，数据超过100条时只传摘要+前20条样本
        """
        # 对长序列进行截断处理，避免超出上下文窗口
        data_for_prompt = {"feature_list": [], **{
            k: v for k, v in input_data.items() if k != "feature_list"
        }}

        for feature in input_data.get("feature_list", []):
            pred = feature.get("prediected", [])
            actual = feature.get("actual", [])
            ts = feature.get("timestamps", [])

            feature_copy = {k: v for k, v in feature.items()
                           if k not in ["prediected", "actual", "timestamps"]}
            feature_copy["data_length"] = len(pred)
            feature_copy["prediected"] = pred  # 完整数据传入
            feature_copy["actual"] = actual
            if ts:
                feature_copy["timestamps"] = ts

            data_for_prompt["feature_list"].append(feature_copy)

        return uncertainty_analyze_prompt["user_prompt"].format(data_input=json.dumps(data_for_prompt, ensure_ascii=False, indent=2))

    def _execute_tool_call(self, tool_name: str, tool_args: dict) -> str:
        """
        执行工具调用并返回 JSON 字符串结果
        """
        self._log(f"\n  🔧 调用工具：{tool_name}")
        if self.verbose:
            # 只打印参数的键名，不打印完整数据
            arg_keys = list(tool_args.keys())
            self._log(f"     参数：{arg_keys}")

        result = execute_tool(tool_name, tool_args)

        # 记录工具调用日志
        self.tool_call_log.append({
            "工具名称": tool_name,
            "参数键": list(tool_args.keys()),
            "结果摘要": {k: v for k, v in result.items()
                        if k not in ["预测值序列", "真实值序列"]}
        })

        result_str = json.dumps(result, ensure_ascii=False, indent=2)
        self._log(f"     ✅ 完成，结果长度：{len(result_str)} 字符")
        return result_str

    def analyze(self, input_data: Dict) -> Dict[str, Any]:
        """
        主分析入口：执行完整的工具调用循环，返回最终报告

        参数:
            input_data: 包含特征列表、市场背景等信息的字典

        返回:
            {
                "report": str,          # 最终生成的分析报告
                "tool_call_log": list,  # 工具调用记录
                "total_rounds": int,    # 总调用轮次
                "usage": dict           # token 使用统计
            }
        """
        self._log("=" * 60)
        self._log("🚀 开始预测不确定性分析")
        self._log("=" * 60)

        # 初始化对话历史
        messages = [
            {"role": "system", "content": uncertainty_analyze_prompt["system_prompt"]},
            {"role": "user", "content": self._build_user_message(input_data)}
        ]

        total_usage = {"prompt_tokens": 0, "completion_tokens": 0}
        round_count = 0
        final_report = ""

        # ── 工具调用循环 ──
        while round_count < self.max_tool_rounds:
            round_count += 1
            self._log(f"\n📡 第 {round_count} 轮 LLM 调用...")

            # 调用 LLM API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOLS_SCHEMA,
                tool_choice="auto",
                temperature=0.1,    # 低温度保证分析的一致性
            )

            # 统计 token 使用
            if response.usage:
                total_usage["prompt_tokens"] += response.usage.prompt_tokens
                total_usage["completion_tokens"] += response.usage.completion_tokens

            message = response.choices[0].message

            # 将 assistant 消息加入历史
            messages.append(message)

            # ── 判断是否有工具调用 ──
            if message.tool_calls:
                self._log(f"   模型请求调用 {len(message.tool_calls)} 个工具")

                # 执行所有工具调用（支持并行工具调用）
                for tool_call in message.tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = json.loads(tool_call.function.arguments)

                    # 执行工具
                    tool_result = self._execute_tool_call(tool_name, tool_args)

                    # 将工具结果加入消息历史
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": tool_result
                    })

            else:
                # 没有工具调用 → LLM 已生成最终报告
                final_report = message.content or ""
                self._log(f"\n✅ 分析完成！共调用 {round_count} 轮")
                self._log(f"   总 Prompt Tokens：{total_usage['prompt_tokens']}")
                self._log(f"   总 Completion Tokens：{total_usage['completion_tokens']}")
                break

        else:
            self._log(f"\n⚠️  达到最大工具调用轮次 ({self.max_tool_rounds})，强制结束")
            final_report = "分析未完成，已达到最大工具调用轮次限制。"

        return {
            "report": final_report,
            "tool_call_log": self.tool_call_log,
            "total_rounds": round_count,
            "usage": total_usage
        }