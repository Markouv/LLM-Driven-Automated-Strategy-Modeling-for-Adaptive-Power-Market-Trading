# tools.py
# 工具函数实现层：所有统计分析工具的具体计算逻辑

import numpy as np
import pandas as pd
from scipy import stats
from typing import List, Dict, Any

# ─────────────────────────────────────────────
# 工具1：计算基础精度指标
# ─────────────────────────────────────────────
def compute_basic_metrics(
    feature_name: str,
    prediected: List[float],
    actual: List[float],
    metrics: List[str] = None
) -> Dict[str, Any]:
    """
    计算 MAE、RMSE、MAPE、MBE、R²、Pearson相关系数
    """
    pred = np.array(prediected, dtype=float)
    actual = np.array(actual, dtype=float)
    error = pred - actual

    # 避免除零
    mask = actual != 0
    mape = np.mean(np.abs(error[mask] / actual[mask])) * 100

    mae = np.mean(np.abs(error))
    rmse = np.sqrt(np.mean(error ** 2))
    mbe = np.mean(error)

    ss_res = np.sum(error ** 2)
    ss_tot = np.sum((actual - np.mean(actual)) ** 2)
    r2 = 1 - ss_res / ss_tot if ss_tot != 0 else 0.0

    corr, _ = stats.pearsonr(pred, actual)

    return {
        "feature_name": feature_name,
        "MAE": round(float(mae), 4),
        "RMSE": round(float(rmse), 4),
        "MAPE": round(float(mape), 4),
        "MBE": round(float(mbe), 4),
        "R2": round(float(r2), 4),
        "correlation": round(float(corr), 4),
        "description": {
            "MBE": "正值=系统性高估，负值=系统性低估",
            "MAPE": "单位：%"
        }
    }

# ─────────────────────────────────────────────
# 工具2：分析误差分布
# ─────────────────────────────────────────────
def analyze_error_distribution(
    feature_name: str,
    prediected: List[float],
    actual: List[float]
) -> Dict[str, Any]:
    """
    分析误差序列的统计分布特征，包括正态性检验、分位数、厚尾检测
    """
    pred = np.array(prediected, dtype=float)
    actual = np.array(actual, dtype=float)
    error = pred - actual

    # 基本统计量
    mean_err = float(np.mean(error))
    std_err = float(np.std(error))
    skewness = float(stats.skew(error))
    kurtosis = float(stats.kurtosis(error))

    # 正态性检验（样本量>5000用KS，否则用Shapiro-Wilk）
    if len(error) > 5000:
        stat, p_value = stats.kstest(error, 'norm',
                                      args=(mean_err, std_err))
        test_name = "KS检验"
    else:
        stat, p_value = stats.shapiro(error[:5000])
        test_name = "Shapiro-Wilk检验"

    is_normal = bool(p_value > 0.05)

    # 分位数
    percentiles = {
        "P5":  round(float(np.percentile(error, 5)), 4),
        "P25": round(float(np.percentile(error, 25)), 4),
        "P50": round(float(np.percentile(error, 50)), 4),
        "P75": round(float(np.percentile(error, 75)), 4),
        "P95": round(float(np.percentile(error, 95)), 4),
    }

    # 厚尾检测：峰度 > 3 或极端误差占比高
    extreme_ratio = float(np.mean(np.abs(error) > 2 * std_err))
    heavy_tail = bool(kurtosis > 3 or extreme_ratio > 0.05)

    return {
        "feature_name": feature_name,
        "error_mean": round(mean_err, 4),
        "error_std": round(std_err, 4),
        "skewness": round(skewness, 4),
        "kurtosis": round(kurtosis, 4),
        "normality_test": {
            "test_name": test_name,
            "test_statistic": round(float(stat), 4),
            "p_value": round(float(p_value), 4),
            "is_normal": is_normal
        },
        "percentiles": percentiles,
        "heavy_tail_detected": heavy_tail,
        "extreme_ratio": round(extreme_ratio * 100, 2)
    }

# ─────────────────────────────────────────────
# 工具3：分析时序误差规律
# ─────────────────────────────────────────────
def analyze_temporal_patterns(
    feature_name: str,
    prediected: List[float],
    actual: List[float],
    timestamps: List[str] = None,
    granularity: str = "1小时"
) -> Dict[str, Any]:
    """
    检测误差序列的自相关性、日内规律、精度趋势
    """
    pred = np.array(prediected, dtype=float)
    actual = np.array(actual, dtype=float)
    error = pred - actual
    abs_error = np.abs(error)

    # 自相关函数（ACF）
    def compute_acf(series, lag):
        n = len(series)
        if lag >= n:
            return 0.0
        mean = np.mean(series)
        var = np.var(series)
        if var == 0:
            return 0.0
        cov = np.mean((series[:n-lag] - mean) * (series[lag:] - mean))
        return float(cov / var)

    acf_lags = {}
    for lag in [1, 3, 6, 12, 24]:
        acf_lags[f"ACF滞后{lag}"] = round(compute_acf(error, lag), 4)

    # 序列相关判断：任意滞后ACF绝对值 > 0.2
    is_correlated = any(abs(v) > 0.2 for v in acf_lags.values())

    # 日内规律（如果有时间戳）
    intraday_pattern = {}
    if timestamps is not None:
        try:
            df = pd.DataFrame({
                "timestamp": pd.to_datetime(timestamps),
                "abs_error": abs_error,
                "actual": actual
            })
            df["hour"] = df["timestamp"].dt.hour
            hourly_mape = df.groupby("hour").apply(
                lambda x: np.mean(x["abs_error"] / (np.abs(x["actual"]) + 1e-10)) * 100
            )
            # 定义高峰时段：8-11点 和 17-21点
            peak_hours = list(range(8, 12)) + list(range(17, 22))
            offpeak_hours = [h for h in range(24) if h not in peak_hours]

            peak_mape = float(hourly_mape[
                [h for h in peak_hours if h in hourly_mape.index]
            ].mean()) if peak_hours else 0.0

            offpeak_mape = float(hourly_mape[
                [h for h in offpeak_hours if h in hourly_mape.index]
            ].mean()) if offpeak_hours else 0.0

            worst_hour = int(hourly_mape.idxmax())

            intraday_pattern = {
                "peak_hour_mape": round(peak_mape, 2),
                "offpeak_hour_mape": round(offpeak_mape, 2),
                "worst_hour": worst_hour
            }
        except Exception as e:
            intraday_pattern = {"parse_failed": str(e)}

    # 精度趋势：将序列分为前后两半，比较MAPE
    n = len(abs_error)
    half = n // 2
    mape_first = float(np.mean(abs_error[:half] /
                               (np.abs(actual[:half]) + 1e-10))) * 100
    mape_second = float(np.mean(abs_error[half:] /
                                (np.abs(actual[half:]) + 1e-10))) * 100
    trend_slope = round(mape_second - mape_first, 4)

    if trend_slope > 2:
        trend = "退化"
    elif trend_slope < -2:
        trend = "改善"
    else:
        trend = "稳定"

    return {
        "feature_name": feature_name,
        **acf_lags,
        "is_serially_correlated": is_correlated,
        "intraday_pattern": intraday_pattern,
        "trend": trend,
        "trend_slope": trend_slope
    }

# ─────────────────────────────────────────────
# 工具4：分析条件精度
# ─────────────────────────────────────────────
def analyze_conditional_accuracy(
    feature_name: str,
    prediected: List[float],
    actual: List[float],
    num_buckets: int = 3
) -> Dict[str, Any]:
    """
    按取值区间、波动率分区计算精度，并评估方向预测准确率
    """
    pred = np.array(prediected, dtype=float)
    actual = np.array(actual, dtype=float)
    error = pred - actual
    abs_error = np.abs(error)

    # 按实际值分桶
    bucket_labels = ["low_value_interval", "medium_value_interval", "high_value_interval"]
    quantiles = np.percentile(actual, [33.3, 66.7])
    buckets = np.digitize(actual, quantiles)

    bucket_results = []
    for i, label in enumerate(bucket_labels):
        mask = buckets == i
        if mask.sum() == 0:
            continue
        bucket_actual = actual[mask]
        bucket_error = error[mask]
        bucket_abs_error = abs_error[mask]

        mape = float(np.mean(
            bucket_abs_error / (np.abs(bucket_actual) + 1e-10)
        )) * 100
        mbe = float(np.mean(bucket_error))

        bucket_results.append({
            "interval": label,
            "value_range": [
                round(float(bucket_actual.min()), 2),
                round(float(bucket_actual.max()), 2)
            ],
            "MAPE": round(mape, 2),
            "MBE": round(mbe, 4),
            "sample_count": int(mask.sum())
        })

    # 波动率分区：用滚动标准差区分高/低波动时段
    window = min(24, len(actual) // 4)
    rolling_std = pd.Series(actual).rolling(window=window,
                                             min_periods=1).std().values
    volatility_threshold = np.percentile(rolling_std, 70)
    volatile_mask = rolling_std >= volatility_threshold
    calm_mask = ~volatile_mask

    volatile_mape = float(np.mean(
        abs_error[volatile_mask] /
        (np.abs(actual[volatile_mask]) + 1e-10)
    )) * 100 if volatile_mask.sum() > 0 else 0.0

    calm_mape = float(np.mean(
        abs_error[calm_mask] /
        (np.abs(actual[calm_mask]) + 1e-10)
    )) * 100 if calm_mask.sum() > 0 else 0.0

    # 方向预测准确率：预测值与真实值相对于均值的方向是否一致
    mean_actual = np.mean(actual)
    sign_pred = np.sign(pred - mean_actual)
    sign_actual = np.sign(actual - mean_actual)
    sign_consistency = float(np.mean(sign_pred == sign_actual)) * 100

    # 最高风险场景
    worst_bucket = max(bucket_results, key=lambda x: x["MAPE"])
    worst_scenario = (
        f"在{worst_bucket['interval']}（{worst_bucket['value_range'][0]}~"
        f"{worst_bucket['value_range'][1]}）时预测最不准，"
        f"MAPE={worst_bucket['MAPE']}%"
    )
    if volatile_mape > calm_mape * 1.5:
        worst_scenario += f"；高波动时段MAPE({volatile_mape:.1f}%)显著高于平稳时段({calm_mape:.1f}%)"

    return {
        "feature_name": feature_name,
        "bucket_accuracy": bucket_results,
        "high_volatility_mape": round(volatile_mape, 2),
        "calm_mape": round(calm_mape, 2),
        "direction_prediction_accuracy": round(sign_consistency, 2),
        "worst_scenario_description": worst_scenario
    }

# ─────────────────────────────────────────────
# 工具5：评估预测可用性
# ─────────────────────────────────────────────
def assess_usability(
    feature_name: str,
    model_role: str,
    basic_accuracy_metrics: Dict,
    error_distribution_summary: Dict,
    conditional_accuracy_metrics: Dict = None
) -> Dict[str, Any]:
    """
    根据特征的模型角色，评估预测质量是否满足使用阈值
    等级：可靠 / 降级 / 不可靠 / 失效 / 待验证
    """
    mape = basic_accuracy_metrics.get("MAPE", 999)
    mbe = basic_accuracy_metrics.get("MBE", 999)
    r2 = basic_accuracy_metrics.get("R2", 0)
    p95_error = abs(error_distribution_summary.get("percentiles", {}).get("P95", 999))

    failed_criteria = []
    grade = "可靠"
    rationale = ""
    action = ""

    # ── 目标函数系数 ──
    if model_role == "目标函数系数":
        if mape > 30:
            failed_criteria.append(f"MAPE={mape}% >> 15%阈值，预测严重失准")
            grade = "失效"
        elif mape > 15:
            failed_criteria.append(f"MAPE={mape}% > 15%阈值")
            grade = "不可靠"

        if abs(mbe) > 0.05 * abs(basic_accuracy_metrics.get("MAE", 1)):
            failed_criteria.append(f"MBE={mbe}，存在系统性偏差")
            grade = max(grade, "降级",
                        key=lambda x: ["可靠","降级","不可靠","失效"].index(x))

        if grade == "可靠":
            rationale = "MAPE和MBE均满足目标函数系数的使用要求"
            action = "可直接用于优化模型，无需特殊处理"
        elif grade == "降级":
            rationale = "存在轻微系统性偏差，需修正后使用"
            action = "对MBE进行偏差修正，引入5%安全裕量"
        elif grade == "不可靠":
            rationale = "MAPE超标，价差计算不可靠"
            action = "仅用于定性方向判断，不可用于精确套利计算"
        else:
            rationale = "预测完全失效，套利逻辑不可用"
            action = "立即切换至规则驱动策略，删除目标函数套利项"

    # ── 约束阈值基准 ──
    elif model_role == "约束阈值基准":
        if mape > 20:
            failed_criteria.append(f"MAPE={mape}% >> 10%阈值")
            grade = "失效"
        elif mape > 10:
            failed_criteria.append(f"MAPE={mape}% > 10%阈值")
            grade = "不可靠"

        if grade == "可靠":
            rationale = "预测精度满足约束阈值基准要求"
            action = "可直接用于构建约束条件"
        elif grade == "降级":
            rationale = "P95误差接近安全边界"
            action = f"在约束阈值基础上增加{round(mape*0.5, 1)}%安全裕量"
        elif grade == "不可靠":
            rationale = "预测误差可能导致约束被错误触发"
            action = "使用保守约束，增加15%安全裕量"
        else:
            rationale = "预测失效，约束阈值无法可靠构建"
            action = "切换至鲁棒约束或区间约束"

    # ── 决策参考信号 ──
    elif model_role == "决策参考信号":
        # R² measures squared-error fit, not directional correctness. The
        # existing conditional statistic compares levels with the actual mean;
        # it is also not the LT-versus-DA trading-spread direction statistic.
        direction = (conditional_accuracy_metrics or {}).get("direction_prediction_accuracy")
        grade = "待验证"
        observed = (f"直接计算的相对均值方向一致率为{direction}%" if direction is not None
                    else "未提供直接计算的方向一致率")
        rationale = f"{observed}；R²={r2}不用于判定方向失效，也不能据此判定经济价值为零"
        action = "使用中长期价与日前价的价差方向、同规则结算损失和历史经济验收判断用途；不因R²低直接停用信号"

    else:
        rationale = f"未知角色类型：{model_role}"
        action = "请检查角色定义"

    return {
        "feature_name": feature_name,
        "grade": grade,
        "grade_identifier": {
            "可靠": "🟢 可靠（RELIABLE）",
            "降级": "🟡 降级（DEGRADED）",
            "不可靠": "🟠 不可靠（UNRELIABLE）",
            "失效": "🔴 失效（INVALID）"
        }.get(grade, grade),
        "rationale": rationale,
        "failed_criteria": failed_criteria,
        "recommended_action": action
    }

# ─────────────────────────────────────────────
# 工具6：分析跨特征相关性
# ─────────────────────────────────────────────
def analyze_cross_correlations(
    feature_data_list: List[Dict]
) -> Dict[str, Any]:
    """
    计算各特征预测误差之间的两两相关系数，识别复合风险
    """
    # 构建误差矩阵
    error_dict = {}
    for feature in feature_data_list:
        name = feature["feature_name"]
        pred = np.array(feature["prediected"], dtype=float)
        actual = np.array(feature["actual"], dtype=float)
        min_len = min(len(pred), len(actual))
        error_dict[name] = pred[:min_len] - actual[:min_len]

    names = list(error_dict.keys())
    n = len(names)

    # 对齐长度
    min_len = min(len(v) for v in error_dict.values())
    error_matrix = np.array([error_dict[name][:min_len] for name in names])

    # 计算相关矩阵
    corr_matrix = np.corrcoef(error_matrix)

    # 构建可读的相关矩阵
    corr_dict = {}
    for i, name_i in enumerate(names):
        corr_dict[name_i] = {}
        for j, name_j in enumerate(names):
            corr_dict[name_i][name_j] = round(float(corr_matrix[i, j]), 4)

    # 识别复合风险对（|r| > 0.5 的非对角线元素）
    compound_risks = []
    for i in range(n):
        for j in range(i + 1, n):
            r = corr_matrix[i, j]
            if abs(r) > 0.5:
                # 估计联合不利情景概率（简化：假设正态分布）
                joint_prob = round(float(abs(r) * 0.3), 3)
                direction = "同向恶化" if r > 0 else "反向恶化"
                compound_risks.append({
                    "特征组合": [names[i], names[j]],
                    "误差相关系数": round(float(r), 4),
                    "联合不利情景概率": joint_prob,
                    "风险描述": (
                        f"{names[i]}与{names[j]}误差呈{direction}（r={r:.3f}），"
                        f"当{names[i]}预测偏差时，{names[j]}大概率同时偏差，"
                        f"形成复合风险"
                    )
                })

    # 最高风险组合
    if compound_risks:
        highest_risk = max(compound_risks,
                           key=lambda x: abs(x["误差相关系数"]))
        highest_risk_desc = (
            f"{highest_risk['特征组合'][0]} × {highest_risk['特征组合'][1]}"
            f"（r={highest_risk['误差相关系数']}）"
        )
    else:
        highest_risk_desc = "各特征误差相互独立，无显著复合风险"

    return {
        "two_by_two_error_correlation_matrix": corr_dict,
        "compound_risk_feature_pairs": compound_risks,
        "highest_risk_combination": highest_risk_desc
    }

# ─────────────────────────────────────────────
# 工具注册表（供 LLM 调用时路由使用）
# ─────────────────────────────────────────────
TOOL_REGISTRY = {
    "compute_basic_metrics": compute_basic_metrics,
    "analyze_error_distribution": analyze_error_distribution,
    "analyze_temporal_patterns": analyze_temporal_patterns,
    "analyze_conditional_accuracy": analyze_conditional_accuracy,
    "assess_usability": assess_usability,
    "analyze_cross_correlations": analyze_cross_correlations,
}

def execute_tool(tool_name: str, tool_args: dict) -> dict:
    """
    工具调度入口：根据工具名称路由到对应函数
    """
    if tool_name not in TOOL_REGISTRY:
        return {"error": f"未知工具：{tool_name}"}
    try:
        return TOOL_REGISTRY[tool_name](**tool_args)
    except Exception as e:
        return {"error": f"工具执行失败：{str(e)}"}
