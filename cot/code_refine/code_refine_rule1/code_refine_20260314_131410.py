import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于 Gurobi 求解电力市场申报策略优化问题。
    """
    
    # --- 1. 数据预处理与参数提取 ---
    T = boundary_conditions['num_time_steps']
    S = boundary_conditions['num_segments']
    
    # 时间序列数据
    series = boundary_conditions['market_series_data']
    P_LT = series['lt_clearing_price']
    P_DA = series['da_spot_price']
    Q_actual = series['actual_consumption']
    Q_above = series['contract_base_quantity']
    P_bid_max = series['bid_price_upper_bound']
    P_bid_min = series['bid_price_lower_bound']
    Q_bid_max = series['bid_quantity_upper_bound']
    
    # 系数参数
    coeffs = boundary_conditions['market_coefficients']
    ratio_deficit = coeffs['deficit_threshold_ratio']      # 0.3
    ratio_excess = coeffs['excess_threshold_ratio']        # 1.08
    # ratio_net = coeffs['contract_net_ratio']             # 0.6 (模型中直接用了 Q_above，此处作为校验或备用)
    ratio_dev_low = coeffs['dev_low_threshold_ratio']      # 0.8
    ratio_dev_high = coeffs['dev_high_threshold_ratio']    # 1.15
    
    k_deficit = coeffs['penalty_coeff_deficit']            # 保留原参数，不再进入主目标函数
    k_excess = coeffs['penalty_coeff_excess']              # 保留原参数，不再进入主目标函数
    k_dev_low = coeffs['penalty_coeff_dev_low']            # 保留原参数，不再进入主目标函数
    k_dev_high = coeffs['penalty_coeff_dev_high']          # 保留原参数，不再进入主目标函数

    # [改动1] 新增：P_LT 仅用于辅助判断、情景测算和人工复核，不进入主优化目标函数
    risk_prefs = boundary_conditions.get('risk_preferences', {})
    k_robust = risk_prefs.get('k_robust', 0.7)
    mbe = 31.3313
    sigma_e = 89.7937
    P_LT_adj = [p - mbe for p in P_LT]
    P_LT_robust = [p - k_robust * sigma_e for p in P_LT]

    # [改动6] 新增：峰谷时段、最差时段、风险权重与申报边界配置
    peak_hours = set(risk_prefs.get('peak_hours', [8, 9, 10, 11, 12, 13, 14, 18, 19, 20, 21]))
    valley_hours = set(risk_prefs.get('valley_hours', [0, 1, 2, 3, 4, 5, 6]))
    worst_hours = set(risk_prefs.get('worst_hours', [20]))  # 第21小时对应0基索引20

    base_weights = risk_prefs.get('base_risk_weights', {
        "deficit": 1.0,
        "excess": 1.0,
        "dev_low": 1.0,
        "dev_high": 1.0
    })
    peak_weights = risk_prefs.get('peak_risk_weights', {
        "deficit": 1.2,
        "excess": 1.2,
        "dev_low": 1.2,
        "dev_high": 1.2
    })
    worst_weights = risk_prefs.get('worst_risk_weights', {
        "deficit": 1.5,
        "excess": 1.5,
        "dev_low": 1.5,
        "dev_high": 1.5
    })

    alpha_valley = risk_prefs.get('alpha_valley', {"lower": 0.30, "upper": 1.08})
    alpha_peak = risk_prefs.get('alpha_peak', {"lower": 0.50, "upper": 0.95})
    alpha_worst = risk_prefs.get('alpha_worst', {"lower": 0.60, "upper": 0.90})

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # [改动2] 新增：显式申报价格变量，保留申报价格上下限约束
    P_bid = model.addVars(T, S, lb=0.0, name="P_bid")
    
    # 中间变量 (为了方便约束表达，显式定义)
    Q_LT_bid = model.addVars(T, lb=0.0, name="Q_LT_bid")       # 总申报电量
    Q_LT_clear = model.addVars(T, lb=0.0, name="Q_LT_clear")   # 总成交电量（情景分析/执行后结果量）
    Q_net = model.addVars(T, lb=-GRB.INFINITY, name="Q_net")   # 净合约电量
    
    # [改动2] 新增：规则化报价分层变量
    Q_must = model.addVars(T, lb=0.0, name="Q_must")
    Q_flex = model.addVars(T, lb=0.0, name="Q_flex")
    
    # 考核电量 (非负)
    Q_deficit = model.addVars(T, lb=0.0, name="Q_deficit")     # 缺额电量
    Q_excess = model.addVars(T, lb=0.0, name="Q_excess")       # 超额电量
    Q_dev_low = model.addVars(T, lb=0.0, name="Q_dev_low")     # 低偏差电量
    Q_dev_high = model.addVars(T, lb=0.0, name="Q_dev_high")   # 高偏差电量

    # --- 3. 定义约束 ---
    
    for t in range(T):
        # 2.1 申报规则约束
        # 1. 两段电量相等约束: Q_bid[t, 0] == Q_bid[t, 1]
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # [改动3] 新增：总申报电量与必须保障/可放弃电量衔接
        model.addConstr(Q_LT_bid[t] == Q_must[t] + Q_flex[t], name=f"Must_Flex_Def_{t}")
        
        # 4. 申报电量上限约束 (非负已在变量定义中设置)
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")

        # [改动3] 新增：申报价格上下限约束，保持不变
        for s in range(S):
            model.addConstr(P_bid[t, s] >= P_bid_min[t], name=f"Bid_Price_Min_{t}_{s}")
            model.addConstr(P_bid[t, s] <= P_bid_max[t], name=f"Bid_Price_Max_{t}_{s}")
        
        # [改动3] 删除原基于 x 和 Big-M 的精确成交控制逻辑
        # [改动4] 新增：Q_LT_clear 不再由已知 P_LT 点预测精确控制，采用保守近似：
        # 执行后/情景成交量不超过必须保障电量
        model.addConstr(Q_LT_clear[t] <= Q_must[t], name=f"Clear_Limit_By_Must_{t}")
        
        # 2.3 考核电量计算约束
        
        # 1. 缺额电量: Q_deficit >= 0.3 * Q_actual - Q_LT_bid
        #    Q_deficit >= 0 (变量定义已含)
        #    这等价于 Q_deficit = max(0, ...)
        model.addConstr(Q_deficit[t] >= ratio_deficit * Q_actual[t] - Q_LT_bid[t], name=f"Deficit_Calc_{t}")
        
        # 2. 超额电量: Q_excess >= Q_LT_bid - 1.08 * Q_actual
        model.addConstr(Q_excess[t] >= Q_LT_bid[t] - ratio_excess * Q_actual[t], name=f"Excess_Calc_{t}")
        
        # 3. 净合约电量定义
        model.addConstr(Q_net[t] == Q_above[t] + Q_LT_clear[t], name=f"Net_Contract_Def_{t}")
        
        # 4. 低偏差电量: Q_dev_low >= 0.8 * Q_actual - Q_net
        model.addConstr(Q_dev_low[t] >= ratio_dev_low * Q_actual[t] - Q_net[t], name=f"Dev_Low_Calc_{t}")
        
        # 5. 高偏差电量: Q_dev_high >= Q_net - 1.15 * Q_actual
        model.addConstr(Q_dev_high[t] >= Q_net[t] - ratio_dev_high * Q_actual[t], name=f"Dev_High_Calc_{t}")

        # [改动6] 新增：按峰谷/最差时段设置申报边界约束
        if t in worst_hours:
            alpha_lower = alpha_worst["lower"]
            alpha_upper = alpha_worst["upper"]
        elif t in peak_hours:
            alpha_lower = alpha_peak["lower"]
            alpha_upper = alpha_peak["upper"]
        elif t in valley_hours:
            alpha_lower = alpha_valley["lower"]
            alpha_upper = alpha_valley["upper"]
        else:
            alpha_lower = alpha_valley["lower"]
            alpha_upper = alpha_valley["upper"]

        model.addConstr(Q_LT_bid[t] >= alpha_lower * Q_actual[t], name=f"Time_Bid_Lower_{t}")
        model.addConstr(Q_LT_bid[t] <= alpha_upper * Q_actual[t], name=f"Time_Bid_Upper_{t}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    # [改动5] 修改：删除所有基于 P_LT 点预测值的精确套利项和罚价系数项，
    # 主目标函数改为最小化风险暴露电量本身，并按峰谷/最差时段赋予不同风险权重
    for t in range(T):
        if t in worst_hours:
            w_def = worst_weights["deficit"]
            w_exc = worst_weights["excess"]
            w_low = worst_weights["dev_low"]
            w_high = worst_weights["dev_high"]
        elif t in peak_hours:
            w_def = peak_weights["deficit"]
            w_exc = peak_weights["excess"]
            w_low = peak_weights["dev_low"]
            w_high = peak_weights["dev_high"]
        else:
            w_def = base_weights["deficit"]
            w_exc = base_weights["excess"]
            w_low = base_weights["dev_low"]
            w_high = base_weights["dev_high"]

        obj_expr += (
            w_def * Q_deficit[t]
            + w_exc * Q_excess[t]
            + w_low * Q_dev_low[t]
            + w_high * Q_dev_high[t]
        )

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        # 初始化结果容器
        total_spread_cost = 0.0
        total_deficit_cost = 0.0
        total_excess_cost = 0.0
        total_dev_low_cost = 0.0
        total_dev_high_cost = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            # 获取变量值
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_must_val = Q_must[t].X
            q_flex_val = Q_flex[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            
            # 保留原返回字段，数值改为辅助统计，不再代表主优化目标分项
            diff_LT_DA = P_LT[t] - P_DA[t]
            diff_DA_LT = P_DA[t] - P_LT[t]
            
            total_spread_cost += diff_LT_DA * q_lt_clear_val
            
            if P_LT[t] > P_DA[t]:
                total_deficit_cost += k_deficit * diff_LT_DA * q_deficit_val
                total_dev_low_cost += k_dev_low * diff_LT_DA * q_dev_low_val
            
            if P_DA[t] > P_LT[t]:
                total_excess_cost += k_excess * diff_DA_LT * q_excess_val
                total_dev_high_cost += k_dev_high * diff_DA_LT * q_dev_high_val
            
            # [改动7] 修改：构建规则化报价分段详情，不再输出由 x 精确控制的成交状态
            segments_data = []
            must_per_segment = q_must_val / S if S > 0 else 0.0
            
            for s in range(S):
                q_bid_val = Q_bid[t, s].X
                
                # [改动7] 规则化报价：
                # 必须保障电量对应申报段采用高价策略；
                # 可放弃电量对应申报段采用非激进报价（这里取上下界中点）
                if q_bid_val <= must_per_segment + 1e-6:
                    p_bid_val = P_bid_max[t]
                    bid_type = "must_secure"
                else:
                    p_bid_val = (P_bid_min[t] + P_bid_max[t]) / 2.0
                    bid_type = "flex_non_aggressive"
                
                segments_data.append({
                    "segment_index": s + 1, # 习惯上从1开始
                    "bid_quantity": q_bid_val,
                    "bid_price": p_bid_val,
                    "bid_type": bid_type
                })
            
            # 构建单时刻结果
            time_result = {
                "time_index": t,
                "total_bid_quantity": q_lt_bid_val,
                "total_cleared_quantity": q_lt_clear_val,
                "must_quantity": q_must_val,
                "flex_quantity": q_flex_val,
                "segments": segments_data,
                "auxiliary_prices": {
                    "lt_pred_price": P_LT[t],
                    "lt_adj_price": P_LT_adj[t],
                    "lt_robust_price": P_LT_robust[t],
                    "da_price": P_DA[t]
                },
                "quantities_breakdown": {
                    "deficit_q": q_deficit_val,
                    "excess_q": q_excess_val,
                    "net_contract_q": q_net_val,
                    "dev_low_q": q_dev_low_val,
                    "dev_high_q": q_dev_high_val
                }
            }
            bidding_strategy_per_time.append(time_result)
            
        results = {
            "objective_value": model.ObjVal,
            "cost_breakdown": {
                "spread_cost": total_spread_cost,
                "deficit_cost": total_deficit_cost,
                "excess_cost": total_excess_cost,
                "dev_low_cost": total_dev_low_cost,
                "dev_high_cost": total_dev_high_cost
            },
            "auxiliary_price_summary": {
                "mbe": mbe,
                "sigma_e": sigma_e,
                "k_robust": k_robust
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")

if __name__ == "__main__":
    import pandas as pd
    import numpy as np
    
    df = pd.read_csv("/Users/markov/Desktop/AI/AI for EL Market/code/sandbox/PJM_price/20250625.csv")
    P_DA_real = df["real"].values.tolist()
    P_DA_noise = df["Heteroscedasticity"].values.tolist()
    
    # 基于 P_DA_noise 构建 50 组场景
    num_scenarios = 50
    scenarios = []
    for _ in range(num_scenarios):
        noise = np.random.normal(loc=-35, scale=3.5, size=len(P_DA_noise))
        da_spot_price = (np.array(P_DA_noise, dtype=float) + noise).tolist()
        scenarios.append(
            {
                "probability": 1 / num_scenarios,
                "da_spot_price": da_spot_price,
            }
        )
    
    boundary_conditions = {
        "num_time_steps": 24,
        "num_segments": 2,
        "dt": 1,
        "scenarios": scenarios,
        "market_series_data": {
            "lt_clearing_price": [np.mean(P_DA_real, axis=0)] * 24,
            "da_spot_price": P_DA_noise[:24],
            "actual_consumption": [61.13, 62.30, 62.53, 60.22, 58.53, 65.88, 59.82, 64.05, 64.43, 68.00, 68.52, 71.07, 68.34, 76.53, 73.39, 75.03, 77.66, 83.07, 86.17, 90.43, 90.39, 97.45, 98.24, 102.58],
            "contract_base_quantity": [36.68, 37.38, 37.52, 36.13, 35.12, 39.53, 35.89, 38.43, 38.66, 40.80, 41.11, 42.64, 41.00, 45.92, 44.03, 45.02, 46.60, 49.84, 51.70, 54.26, 54.23, 58.47, 58.95, 61.55],
            "bid_price_upper_bound": [2000] * 24, 
            "bid_price_lower_bound": [0] * 24,
            "bid_quantity_upper_bound": [200] * 24
        },
        "market_coefficients": {
            "deficit_threshold_ratio": 0.3,
            "excess_threshold_ratio": 1.08,
            "contract_net_ratio": 0.6,
            "dev_low_threshold_ratio": 0.8,
            "dev_high_threshold_ratio": 1.15,
            "penalty_coeff_deficit": 1.5,
            "penalty_coeff_excess": 1.2,
            "penalty_coeff_dev_low": 1.1,
            "penalty_coeff_dev_high": 0.9
        },
        # [改动8] 新增：分时段风险控制参数，支撑新策略逻辑
        "risk_preferences": {
            "k_robust": 0.7,
            "peak_hours": [8, 9, 10, 11, 12, 13, 14, 18, 19, 20, 21],
            "valley_hours": [0, 1, 2, 3, 4, 5, 6],
            "worst_hours": [20],
            "base_risk_weights": {
                "deficit": 1.0,
                "excess": 1.0,
                "dev_low": 1.0,
                "dev_high": 1.0
            },
            "peak_risk_weights": {
                "deficit": 1.2,
                "excess": 1.2,
                "dev_low": 1.2,
                "dev_high": 1.2
            },
            "worst_risk_weights": {
                "deficit": 1.5,
                "excess": 1.5,
                "dev_low": 1.5,
                "dev_high": 1.5
            },
            "alpha_valley": {"lower": 0.30, "upper": 1.08},
            "alpha_peak": {"lower": 0.50, "upper": 0.95},
            "alpha_worst": {"lower": 0.60, "upper": 0.90}
        }
    }
    
    import json
    results = solve_generator_bidding_strategy(boundary_conditions)
    with open("../model_result/code_result/code/rule1/rule1_strategy_refined_result.json", "w") as f:
        json.dump(results, f, indent=4)