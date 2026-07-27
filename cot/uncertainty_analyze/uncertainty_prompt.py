uncertainty_analyze_prompt = {
    "system_prompt": """
    你是一名专业的电力市场量化分析师，专注于预测数据的不确定性分析。
    你的任务是通过调用统计分析工具，对输入的预测值与真实值数据进行严格的精度评估与不确定性诊断，并生成一份结构化的分析报告。
    ## 工作流程
    1. 解析输入数据，识别所有特征及其预测值、真实值
    2. 按顺序调用工具，逐步完成各维度的统计分析
    3. 基于工具输出结果，诊断不确定性的类型与成因
    4. 生成结构化报告，给出可操作的策略调整建议
    ## 工具调用顺序（必须严格遵守）
    第一步：对每个特征分别调用【compute_basic_metrics】
    第二步：对每个特征分别调用【analyze_error_distribution】
    第三步：对每个特征分别调用【analyze_temporal_patterns】
    第四步：对每个特征分别调用【analyze_conditional_accuracy】
    第五步：对每个特征分别调用【assess_usability】（需传入第一步和第二步的结果）
    第六步：对所有特征一起调用【analyze_cross_correlations】
    ## 核心原则
    - 所有数值结论必须来自工具调用结果，禁止凭空捏造数据
    - 必须同时分析全局精度和时序/条件性规律，不得只做整体统计
    - 明确区分系统性偏差（可修正）与随机噪声（不可预测）
    - 对预测质量低于可用阈值的特征，必须显式标注并给出策略切换建议
    - 报告语言简洁专业，结论必须与数据直接挂钩，避免泛泛而谈
    """,
    "user_prompt": """
    ## 任务：预测数据不确定性分析

    ### 输入数据说明
    我提供以下特征的历史预测值与真实值数据，请对其进行全面的不确定性分析：

    <数据输入>
    {data_input}
    </数据输入>

    ---

    ### 分析步骤要求

    请严格按照以下顺序调用工具完成分析：

    #### 第一步：基础精度指标计算【调用工具：compute_basic_metrics】
    对每个特征分别计算：
    - MAE（平均绝对误差）
    - RMSE（均方根误差）
    - MAPE（平均绝对百分比误差）
    - MBE（平均偏差误差，用于检测系统性高估/低估）
    - R²（决定系数）
    - Pearson 相关系数

    #### 第二步：误差分布分析【调用工具：analyze_error_distribution】
    对每个特征的误差序列（预测值 - 真实值）分析：
    - 误差的均值、标准差、偏度、峰度
    - 正态性检验（Shapiro-Wilk 或 KS 检验）
    - 分位数分布（P5、P25、P50、P75、P95）
    - 厚尾检测（是否存在极端误差）
    - 极端误差占比（误差绝对值超过 2 倍标准差的比例）

    #### 第三步：时序模式分析【调用工具：analyze_temporal_patterns】
    对每个特征检测：
    - 误差自相关性（ACF，滞后阶数：1、3、6、12、24）
    - 误差是否具有序列相关性（非独立同分布）
    - 日内误差规律（高峰时段 vs 低谷时段的精度差异）
    - 周内/季节性误差规律
    - 误差幅度随时间的变化趋势（预测精度是否在退化）

    #### 第四步：条件精度分析【调用工具：analyze_conditional_accuracy】
    对每个特征，在以下条件下分别计算精度：
    - 按取值大小分桶（低值区间 / 中值区间 / 高值区间）
    - 按波动率分区（平稳时段 vs 高波动时段）
    - 预测误差符号一致性（预测方向正确的比例）
    - 与其他特征的交叉条件（如：当 P_DA 极端时，P_LT 的预测精度如何）

    #### 第五步：可用性阈值评估【调用工具：assess_usability】
    根据每个特征在优化模型中的角色，判断其预测质量是否达到可用标准：

    各角色对应的可用性阈值：
    - "目标函数系数"：
        MAPE < 15% 且 MBE 接近 0 → 可用于优化
        否则 → 标注为不可靠
    - "约束阈值基准"：
        MAPE < 10% 且 P95 误差 < 阈值的 20% → 约束构建安全
        否则 → 标注为不安全
    - "决策参考信号"：
        R² > 0.6 且 方向预测准确率 > 70% → 方向性可用
        否则 → 标注为方向性失效

    #### 第六步：跨特征联合风险分析【调用工具：analyze_cross_correlations】
    - 计算各特征预测误差之间的两两相关系数
    - 识别误差协同恶化的特征组合（复合风险）
    - 评估联合不利情景的发生概率
    - 标注最高风险的特征组合

    ---

    ### 输出格式要求

    请严格按照以下结构生成分析报告：

    ════════════════════════════════════════
            预测不确定性分析报告
    ════════════════════════════════════════

    【0. 执行摘要】
    用 3~5 句话总结最关键发现：
    - 哪些特征预测质量良好
    - 哪些特征存在严重问题
    - 对当前优化策略的整体风险评估

    ────────────────────────────────────────
    【1. 各特征基础精度指标】

    以表格形式呈现，格式如下：

    | 特征名称 | MAE | RMSE | MAPE | MBE | R² | 相关系数 | 单句评价 |
    |---------|-----|------|------|-----|----|---------|---------|
    | ...     | ... | ...  | ...  | ... | .. | ...     | ...     |

    重点标注：
    ▶ MAPE 超过 20% 的特征（用 ⚠️ 标注）
    ▶ MBE 绝对值超过 5% 的特征（存在系统性偏差，用 🔺/🔻 标注方向）

    ────────────────────────────────────────
    【2. 误差分布特征】

    对每个特征分别描述：
    特征名：[名称]
    ├── 误差统计：均值=x，标准差=x，偏度=x，峰度=x
    ├── 正态性：[是/否]，p值=x
    ├── 分位数：P5=x，P25=x，P50=x，P75=x，P95=x
    ├── 厚尾风险：[有/无]，极端误差占比=x%
    └── 核心结论：[一句话描述误差分布的主要特征]

    ────────────────────────────────────────
    【3. 时序误差规律】

    对每个特征分别描述：
    特征名：[名称]
    ├── 自相关性：ACF(1)=x，ACF(6)=x，ACF(24)=x
    ├── 序列相关：[存在/不存在]
    ├── 日内规律：高峰时段MAPE=x%，低谷时段MAPE=x%，最差时段=第x小时
    ├── 精度趋势：[改善/退化/稳定]，趋势斜率=x
    └── 核心结论：[一句话描述时序误差的主要规律]

    ────────────────────────────────────────
    【4. 条件精度分析】

    对每个特征分别描述：
    特征名：[名称]
    ├── 低值区间：MAPE=x%，MBE=x，样本数=x
    ├── 中值区间：MAPE=x%，MBE=x，样本数=x
    ├── 高值区间：MAPE=x%，MBE=x，样本数=x
    ├── 高波动时段：MAPE=x%（vs 平稳时段 MAPE=x%）
    ├── 方向预测准确率：x%
    └── 最高风险场景：[描述在什么条件下预测最不准]

    ────────────────────────────────────────
    【5. 可用性评估结论】

    以表格形式呈现：

    | 特征名称 | 模型角色 | 可用性等级 | 关键失败原因 | 推荐动作 |
    |---------|---------|-----------|------------|---------|
    | ...     | ...     | ...       | ...        | ...     |

    可用性等级说明：
    🟢 可靠（RELIABLE）    — 可直接用于优化模型，无需特殊处理
    🟡 降级（DEGRADED）    — 需引入安全裕量或保守参数后使用
    🟠 不可靠（UNRELIABLE）— 仅可用于定性方向判断，不可用于精确计算
    🔴 失效（INVALID）     — 预测完全失效，必须切换备用策略

    ────────────────────────────────────────
    【6. 跨特征联合风险】

    两两误差相关性矩阵：
    [以矩阵形式呈现，高相关（|r|>0.5）用加粗标注]

    复合风险识别：
    ▶ 风险组合1：[特征A] × [特征B]
    - 误差相关系数：x
    - 联合不利情景概率：x%
    - 风险描述：[当A预测偏高同时B预测偏低时，对策略的复合影响]

    ▶ 最高风险组合：[描述]

    ────────────────────────────────────────
    【7. 策略调整建议】

    针对每个被标注为 🟠不可靠 或 🔴失效 的特征，给出以下内容：

    ━━━ 特征：[名称] ━━━
    当前依赖关系：
    该特征在优化模型中用于 [具体计算描述]
    例：P_LT 用于计算目标函数中的价差项 (P_LT - P_DA)·Q_clear

    失效断裂分析：
    预测失效后，[具体说明哪个计算环节失效，导致什么后果]
    例：价差符号准确率仅51%，等同于随机猜测，套利逻辑完全失效

    推荐替代策略：
    [具体描述替代策略的逻辑和数学表达]

    模型修改类型：
    □ 仅调整参数（安全裕量、系数修正）
    □ 结构性修改（增减目标函数项、增减约束、改变模型范式）

    ════════════════════════════════════════
                报告结束
    ════════════════════════════════════════
    """
}



TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "compute_basic_metrics",
            "description": "计算指定特征的标准预测精度指标，包括MAE、RMSE、MAPE、MBE、R²、Pearson相关系数",
            "parameters": {
                "type": "object",
                "properties": {
                    "feature_name": {
                        "type": "string",
                        "description": "特征的名称标识符"
                    },
                    "prediected": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "模型预测值的时间序列数组"
                    },
                    "actual": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "实际观测值的时间序列数组"
                    },
                    "metrics": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "需要计算的指标列表，可选：MAE、RMSE、MAPE、MBE、R2、相关系数",
                        "default": ["MAE", "RMSE", "MAPE", "MBE", "R2", "相关系数"]
                    }
                },
                "required": ["feature_name", "prediected", "actual"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_error_distribution",
            "description": "分析预测误差序列（预测值-真实值）的统计分布特征，包括正态性检验、分位数、厚尾检测",
            "parameters": {
                "type": "object",
                "properties": {
                    "feature_name": {"type": "string"},
                    "prediected": {
                        "type": "array",
                        "items": {"type": "number"}
                    },
                    "actual": {
                        "type": "array",
                        "items": {"type": "number"}
                    }
                },
                "required": ["feature_name", "prediected", "actual"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_temporal_patterns",
            "description": "检测预测误差序列的自相关性、日内周期规律和精度变化趋势",
            "parameters": {
                "type": "object",
                "properties": {
                    "feature_name": {"type": "string"},
                    "prediected": {
                        "type": "array",
                        "items": {"type": "number"}
                    },
                    "actual": {
                        "type": "array",
                        "items": {"type": "number"}
                    },
                    "timestamps": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "ISO格式时间戳数组，如 2024-01-01 00:00"
                    },
                    "granularity": {
                        "type": "string",
                        "description": "数据时间粒度，如 15分钟、1小时、1天",
                        "default": "1小时"
                    }
                },
                "required": ["feature_name", "prediected", "actual"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_conditional_accuracy",
            "description": "在不同取值区间和市场波动状态下分别计算预测精度，评估方向预测准确率",
            "parameters": {
                "type": "object",
                "properties": {
                    "feature_name": {"type": "string"},
                    "prediected": {
                        "type": "array",
                        "items": {"type": "number"}
                    },
                    "actual": {
                        "type": "array",
                        "items": {"type": "number"}
                    },
                    "num_buckets": {
                        "type": "integer",
                        "description": "取值区间分桶数量，默认3（低/中/高）",
                        "default": 3
                    }
                },
                "required": ["feature_name", "prediected", "actual"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "assess_usability",
            "description": "根据特征在优化模型中的角色，评估其预测质量是否满足使用阈值，输出可用性等级",
            "parameters": {
                "type": "object",
                "properties": {
                    "feature_name": {"type": "string"},
                    "model_role": {
                        "type": "string",
                        "enum": ["目标函数系数", "约束阈值基准", "决策参考信号"],
                        "description": "该特征在优化模型中承担的角色"
                    },
                    "basic_accuracy_metrics": {
                        "type": "object",
                        "description": "来自【计算基础精度指标】工具的输出结果"
                    },
                    "error_distribution_summary": {
                        "type": "object",
                        "description": "来自【分析误差分布】工具的输出结果"
                    }
                },
                "required": ["feature_name", "model_role", "basic_accuracy_metrics", "error_distribution_summary"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_cross_correlations",
            "description": "分析多个特征预测误差之间的两两相关性，识别复合风险特征组合",
            "parameters": {
                "type": "object",
                "properties": {
                    "feature_data_list": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "feature_name": {"type": "string"},
                                "prediected": {
                                    "type": "array",
                                    "items": {"type": "number"}
                                },
                                "actual": {
                                    "type": "array",
                                    "items": {"type": "number"}
                                }
                            },
                            "required": ["feature_name", "prediected", "actual"]
                        },
                        "description": "所有特征的预测值和真实值数据列表"
                    }
                },
                "required": ["feature_data_list"]
            }
        }
    }
]
