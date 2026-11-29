# test_tools.py
# 不调用 API，直接测试工具函数是否正常工作

import json
import numpy as np
from tools import (
    compute_basic_metrics,
    analyze_error_distribution,
    analyze_temporal_patterns,
    analyze_conditional_accuracy,
    assess_usability,
    analyze_cross_correlations
)

def run_tests():
    np.random.seed(42)
    n = 200

    # 生成测试数据
    actual = np.random.normal(300, 50, n).tolist()
    pred_good = (np.array(actual) * 1.02 +
                 np.random.normal(0, 10, n)).tolist()   # 好预测
    pred_bad  = (np.array(actual) * 1.20 +
                 np.random.normal(0, 80, n)).tolist()   # 差预测

    timestamps = [f"2024-01-{(i//96)+1:02d} {(i%96*15//60):02d}:{(i%4*15):02d}"
                  for i in range(n)]

    print("=" * 50)
    print("🧪 工具函数单元测试")
    print("=" * 50)

    # 测试1：基础精度指标
    print("\n【测试1】计算基础精度指标")
    result = compute_basic_metrics("P_LT_好", pred_good, actual)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试2：误差分布
    print("\n【测试2】分析误差分布")
    result = analyze_error_distribution("P_LT_差", pred_bad, actual)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试3：时序规律
    print("\n【测试3】分析时序误差规律")
    result = analyze_temporal_patterns("P_LT", pred_bad, actual, timestamps, "15分钟")
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试4：条件精度
    print("\n【测试4】分析条件精度")
    result = analyze_conditional_accuracy("P_LT", pred_bad, actual)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试5：可用性评估（失效案例）
    print("\n【测试5】评估预测可用性（预期：失效）")
    metrics = compute_basic_metrics("P_LT", pred_bad, actual)
    dist    = analyze_error_distribution("P_LT", pred_bad, actual)
    result  = assess_usability("P_LT", "目标函数系数", metrics, dist)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试6：可用性评估（可靠案例）
    print("\n【测试6】评估预测可用性（预期：可靠）")
    metrics = compute_basic_metrics("Q_actual", pred_good, actual)
    dist    = analyze_error_distribution("Q_actual", pred_good, actual)
    result  = assess_usability("Q_actual", "约束阈值基准", metrics, dist)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试7：跨特征相关性
    print("\n【测试7】分析跨特征相关性")
    result = analyze_cross_correlations([
        {"feature_name": "P_LT",    "prediected": pred_bad,  "actual": actual},
        {"feature_name": "Q_actual", "prediected": pred_good, "actual": actual}
    ])
    print(json.dumps(result, ensure_ascii=False, indent=2))

    print("\n✅ 所有工具测试完成！")

if __name__ == "__main__":
    run_tests()