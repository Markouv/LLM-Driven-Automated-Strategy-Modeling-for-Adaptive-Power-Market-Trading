
import os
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

# main.py
# 主程序入口：生成示例数据并运行完整分析流程

import json
import numpy as np
from datetime import datetime, timedelta
from llm_client import UncertaintyAnalysisClient

def generate_sample_data(
    n_days: int = 30,
    granularity_minutes: int = 15,
    feature_inputs: dict = None,
):
    """
    生成标准输入格式数据。

    两种模式：
    1) 传入 feature_inputs：将“预测值/真实值”整理成标准输出格式（推荐）
    2) 不传 feature_inputs：沿用原先随机模拟逻辑

    feature_inputs 示例:
    {
        "P_LT": {"predicted": [...], "actual": [...]},
        "P_DA": {"predicted": [...], "actual": [...]},
        "Q_actual": {"predicted": [...], "actual": [...]}
    }
    """

    def _build_timestamps(n_points: int):
        start_time = datetime(2024, 1, 1, 0, 0)
        return [
            (start_time + timedelta(minutes=i * granularity_minutes)).strftime("%Y-%m-%d %H:%M")
            for i in range(n_points)
        ]

    feature_meta = {
        "P_LT": {"unit": "元/MWh", "description": "旬度中长期出清价格", "role": "目标函数系数"},
        "P_DA": {"unit": "元/MWh", "description": "日前现货市场价格", "role": "决策参考信号"},
        "Q_actual": {"unit": "MWh", "description": "实际用电量", "role": "约束阈值基准"},
    }


    if feature_inputs is not None:
        required_features = ["P_LT", "P_DA", "Q_actual"]
        for name in required_features:
            if name not in feature_inputs:
                raise ValueError(f"feature_inputs 缺少特征: {name}")
            if "predicted" not in feature_inputs[name] or "actual" not in feature_inputs[name]:
                raise ValueError(f"{name} 需要包含 predicted 与 actual")

        lengths = []
        for name in required_features:
            pred = np.array(feature_inputs[name]["predicted"], dtype=float).flatten()
            act = np.array(feature_inputs[name]["actual"], dtype=float).flatten()
            if len(pred) != len(act):
                raise ValueError(f"{name} 的 predicted 与 actual 长度不一致")
            lengths.append(len(pred))

        if len(set(lengths)) != 1:
            raise ValueError("各特征序列长度不一致，无法对齐时间戳")

        n_points = lengths[0]
        timestamps = _build_timestamps(n_points)
        feature_list = []
        for name in required_features:
            pred = np.array(feature_inputs[name]["predicted"], dtype=float).round(2).tolist()
            act = np.array(feature_inputs[name]["actual"], dtype=float).round(2).tolist()
            feature_list.append(
                {
                    "feature_name": name,
                    "unit": feature_meta[name]["unit"],
                    "description": feature_meta[name]["description"],
                    "role": feature_meta[name]["role"],
                    "timestamps": timestamps,
                    "prediected": pred,
                    "actual": act,
                }
            )

        return {
            "feature_list": feature_list,
            "market_name": "某省旬度电力现货市场",
            "data_time_range": f"{timestamps[0]} 至 {timestamps[-1]}",
            "granularity": f"{granularity_minutes}分钟",
        }


def save_report(result: dict, output_path: str = "uncertainty_report.md"):
    """将分析报告保存为 Markdown 文件"""
    with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
        f.write("# 预测不确定性分析报告\n\n")
        f.write(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")
        f.write(result["report"])
        f.write("\n\n---\n\n")
        f.write("## 工具调用统计\n\n")
        f.write(f"- 总调用轮次：{result['total_rounds']}\n")
        f.write(f"- Prompt Tokens：{result['usage']['prompt_tokens']}\n")
        f.write(f"- Completion Tokens：{result['usage']['completion_tokens']}\n\n")
        f.write("### 工具调用记录\n\n")
        for i, log in enumerate(result["tool_call_log"], 1):
            f.write(f"{i}. **{log['工具名称']}** — 参数：{log['参数键']}\n")

    print(f"\n📄 报告已保存至：{output_path}")

def main():
    import os
    import pandas as pd
    API_KEY = os.environ.get("OPENAI_API_KEY", "")
    BASE_URL = os.environ.get("OPENAI_BASE_URL", 'https://api.uniapi.io/v1')
    MODEL = "gpt-5.4"

    # ── 生成示例数据 ──
    print("📊 生成模拟数据...")
    df = _workspace.mapped_call(pd.read_csv, [0], "../data/PJM_price/20250601.csv")
    P_LT_actual = df["LT"].values
    P_LT_pred = df["LT"].values
    P_DA_actual = df["real"].values
    P_DA_pred = df["noise"].values
    Q_96 = [61.13, 62.30, 62.53, 60.22, 58.53, 65.88, 59.82, 64.05, 64.43, 68.00, 68.52, 71.07, 68.34, 76.53, 73.39, 75.03, 77.66, 83.07, 86.17, 90.43, 90.39, 97.45, 98.24, 102.58, 103.32, 105.41, 104.61, 108.39, 110.78, 116.76, 113.74, 118.01, 120.47, 122.02, 124.41, 130.03, 129.19, 130.65, 135.54, 136.82, 133.81, 139.83, 139.72, 136.68, 140.90, 139.74, 139.86, 139.48, 141.73, 137.50, 139.29, 140.35, 136.24, 137.39, 136.79, 134.28, 132.93, 130.07, 131.09, 128.27, 128.47, 126.48, 124.17, 120.80, 120.27, 115.28, 117.76, 114.13, 111.88, 115.49, 107.07, 108.22, 110.35, 113.29, 109.11, 113.88, 111.49, 109.74, 113.56, 110.38, 108.66, 107.20, 100.69, 94.95, 88.67, 83.65, 78.69, 71.65, 73.72, 72.14, 61.35, 63.05, 63.61, 59.11, 63.00, 59.00]
    Q_actual = Q_96[:24]
    Q_pred = Q_96[:24]
    input_data = generate_sample_data(
        granularity_minutes=60,
        feature_inputs={
            "P_LT": {"predicted": P_LT_pred[:24], "actual": P_LT_actual[:24]},
            "P_DA": {"predicted": P_DA_pred[:24], "actual": P_DA_actual[:24]},
            "Q_actual": {"predicted": Q_pred, "actual": Q_actual},
        },
    )
    print(f"   数据点数：{len(input_data['feature_list'][0]['prediected'])} 个时间点")
    print(f"   特征数量：{len(input_data['feature_list'])} 个特征")

    # ── 初始化客户端 ──
    client = UncertaintyAnalysisClient(
        api_key=API_KEY,
        base_url=BASE_URL,
        model=MODEL,
        max_tool_rounds=30,
        verbose=True
    )

    # ── 运行分析 ──
    result = client.analyze(input_data)

    # ── 输出结果 ──
    print("\n" + "=" * 60)
    print("📋 分析报告预览（前500字符）：")
    print("=" * 60)
    print(result["report"][:500] + "...")

    # ── 保存报告 ──
    save_report(result, _workspace.resolve_path('code/attribution/results/shared/legacy_llm/uncertainty_analyze/uncertainty_report.md'))

    # ── 保存工具调用日志 ──
    with _workspace.open_file(_workspace.resolve_path('code/attribution/results/shared/legacy_llm/uncertainty_analyze/tool_call_log.json'), "w", encoding="utf-8") as f:
        json.dump(result["tool_call_log"], f, ensure_ascii=False, indent=2)
    print('📋 工具调用日志已保存至：code/attribution/results/shared/legacy_llm/uncertainty_analyze/tool_call_log.json')

if __name__ == "__main__":
    main()