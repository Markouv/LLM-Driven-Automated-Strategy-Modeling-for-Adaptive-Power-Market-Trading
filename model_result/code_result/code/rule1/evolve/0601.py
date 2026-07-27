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
    
    # [改动1] 根据改进策略，目标函数改为稳健风险暴露最小化，读取 alpha_1~alpha_6
    alpha_1 = coeffs['penalty_coeff_deficit']
    alpha_2 = coeffs['penalty_coeff_excess']
    alpha_3 = coeffs['penalty_coeff_dev_low']
    alpha_4 = coeffs['penalty_coeff_dev_high']
    alpha_5 = coeffs.get('penalty_coeff_safe_low', alpha_1)
    alpha_6 = coeffs.get('penalty_coeff_safe_high', alpha_2)
    
    # [改动1] 根据改进策略新增 epsilon，用于成交状态与报价一致性约束
    epsilon = coeffs.get('epsilon', 1e-4)

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # [改动2] 根据改进策略新增申报价格变量 P_bid[t, s]
    P_bid = model.addVars(T, S, lb=0.0, name="P_bid")
    
    # x[t, s]: 是否成交指示变量 (二进制变量)
    # 注意：虽然模型中提到了 P_bid，但在已知 P_LT 的情况下，
    # 我们可以直接优化成交状态 x，最后再反推 P_bid。
    x = model.addVars(T, S, vtype=GRB.BINARY, name="x")
    
    # 中间变量 (为了方便约束表达，显式定义)
    Q_LT_bid = model.addVars(T, lb=0.0, name="Q_LT_bid")       # 总申报电量
    Q_LT_clear = model.addVars(T, lb=0.0, name="Q_LT_clear")   # 总成交电量
    Q_net = model.addVars(T, lb=-GRB.INFINITY, name="Q_net")   # 净合约电量
    
    # [改动2] 根据改进策略新增安全区间与偏离量变量
    Q_safe_low = model.addVars(T, lb=0.0, name="Q_safe_low")
    Q_safe_high = model.addVars(T, lb=0.0, name="Q_safe_high")
    u_low = model.addVars(T, lb=0.0, name="u_low")
    u_high = model.addVars(T, lb=0.0, name="u_high")
    
    # 考核电量 (非负)
    Q_deficit = model.addVars(T, lb=0.0, name="Q_deficit")     # 缺额电量
    Q_excess = model.addVars(T, lb=0.0, name="Q_excess")       # 超额电量
    Q_dev_low = model.addVars(T, lb=0.0, name="Q_dev_low")     # 低偏差电量
    Q_dev_high = model.addVars(T, lb=0.0, name="Q_dev_high")   # 高偏差电量

    # [改动2] 根据改进策略，显式定义分段成交量变量，避免在循环内重复创建
    Q_clear_seg = model.addVars(T, S, lb=0.0, name="Q_clear_seg")

    # --- 3. 定义约束 ---
    
    M = max(Q_bid_max) * 1.5  # Big-M for quantity
    # [改动4] 根据改进策略，为报价一致性约束设置价格 Big-M
    price_M = max(
        max(P_bid_max) - min(P_bid_min),
        max(abs(p) for p in P_LT) + max(P_bid_max) + 1.0
    )
    
    for t in range(T):
        # 2.1 申报规则约束
        # 1. 两段电量相等约束: Q_bid[t, 0] == Q_bid[t, 1]
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # [改动4] 根据改进策略新增申报价格上下限约束
        for s in range(S):
            model.addConstr(P_bid[t, s] >= P_bid_min[t], name=f"Bid_Price_Min_{t}_{s}")
            model.addConstr(P_bid[t, s] <= P_bid_max[t], name=f"Bid_Price_Max_{t}_{s}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # 4. 申报电量上限约束 (非负已在变量定义中设置)
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        # 2.2 市场出清逻辑
        # 成交电量计算: Q_clear = x * Q_bid
        # 由于这是双线性项 (binary * continuous)，Gurobi 可以自动处理，或者使用 Big-M 线性化。
        # 这里使用 Gurobi 的 addGenConstrIndicator 或者直接写乘积（Gurobi 9.0+ 支持）。
        # 为了稳健性，这里使用 Big-M 线性化逻辑：
        # Q_clear_s <= M * x_s
        # Q_clear_s <= Q_bid_s
        # Q_clear_s >= Q_bid_s - M * (1 - x_s)
        # Q_clear_s >= 0
        # 但实际上，我们可以定义 Q_clear_s 变量，或者直接在总成交量中表达。
        # 鉴于 Q_bid 也是变量，直接写 Q_LT_clear[t] == sum(x[t,s] * Q_bid[t,s]) 会变成二次约束(MIQCP)。
        # 考虑到 Q_bid[t,0] == Q_bid[t,1]，其实 Q_bid[t,s] = Q_LT_bid[t] / 2。
        # 令 Q_base[t] = Q_bid[t, 0]。
        # 则 Q_LT_clear[t] = Q_base[t] * (x[t,0] + x[t,1])。
        # 这是一个 连续变量 * 整数变量 的形式。
        
        for s in range(S):
            # 如果 x=0, Q_clear_seg = 0
            model.addConstr(Q_clear_seg[t, s] <= M * x[t, s], name=f"ClearSeg_UB_X_{t}_{s}")
            # 如果 x=1, Q_clear_seg = Q_bid[t, s]
            model.addConstr(Q_clear_seg[t, s] <= Q_bid[t, s], name=f"ClearSeg_UB_Bid_{t}_{s}")
            model.addConstr(Q_clear_seg[t, s] >= Q_bid[t, s] - M * (1 - x[t, s]), name=f"ClearSeg_LB_{t}_{s}")
            model.addConstr(Q_clear_seg[t, s] >= 0, name=f"ClearSeg_NonNeg_{t}_{s}")  # 冗余但清晰
            
            # [改动4] 根据改进策略新增成交状态与报价一致性约束（Big-M 线性化）
            # x=1 => P_bid >= P_LT + epsilon
            model.addConstr(
                P_bid[t, s] >= P_LT[t] + epsilon - price_M * (1 - x[t, s]),
                name=f"Price_Link_On_{t}_{s}"
            )
            # x=0 => P_bid <= P_LT - epsilon
            model.addConstr(
                P_bid[t, s] <= P_LT[t] - epsilon + price_M * x[t, s],
                name=f"Price_Link_Off_{t}_{s}"
            )
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[t, s] for s in range(S)), name=f"Total_Clear_Def_{t}")

        # 2.3 安全区间偏离约束
        # [改动4] 根据改进策略新增安全下界/上界定义
        model.addConstr(Q_safe_low[t] == ratio_deficit * Q_actual[t], name=f"Safe_Low_Def_{t}")
        model.addConstr(Q_safe_high[t] == ratio_excess * Q_actual[t], name=f"Safe_High_Def_{t}")
        
        # [改动4] 根据改进策略新增安全区间偏离量定义
        model.addConstr(u_low[t] >= Q_safe_low[t] - Q_LT_bid[t], name=f"Safe_Low_Dev_{t}")
        model.addConstr(u_high[t] >= Q_LT_bid[t] - Q_safe_high[t], name=f"Safe_High_Dev_{t}")

        # 2.4 考核电量计算约束
        
        # 1. 缺额电量: Q_deficit >= 0.3 * Q_actual - Q_LT_bid
        #    Q_deficit >= 0 (变量定义已含)
        #    这等价于 Q_deficit = max(0, ...)
        model.addConstr(Q_deficit[t] >= ratio_deficit * Q_actual[t] - Q_LT_bid[t], name=f"Deficit_Calc_{t}")
        
        # 2. 超额电量: Q_excess >= Q_LT_bid - 1.08 * Q_actual
        model.addConstr(Q_excess[t] >= Q_LT_bid[t] - ratio_excess * Q_actual[t], name=f"Excess_Calc_{t}")
        
        # 3. 净合约电量定义
        # [改动5] 根据改进策略，净合约电量使用 0.6 * Q_actual + Q_LT_clear
        model.addConstr(Q_net[t] == 0.6 * Q_actual[t] + Q_LT_clear[t], name=f"Net_Contract_Def_{t}")
        
        # 4. 低偏差电量: Q_dev_low >= 0.8 * Q_actual - Q_net
        model.addConstr(Q_dev_low[t] >= ratio_dev_low * Q_actual[t] - Q_net[t], name=f"Dev_Low_Calc_{t}")
        
        # 5. 高偏差电量: Q_dev_high >= Q_net - 1.15 * Q_actual
        model.addConstr(Q_dev_high[t] >= Q_net[t] - ratio_dev_high * Q_actual[t], name=f"Dev_High_Calc_{t}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    # [改动6] 根据改进策略，删除对 P_DA 的依赖，目标改为稳健风险暴露与安全区间偏离最小化
    for t in range(T):
        obj_expr += (
            alpha_1 * Q_deficit[t]
            + alpha_2 * Q_excess[t]
            + alpha_3 * Q_dev_low[t]
            + alpha_4 * Q_dev_high[t]
            + alpha_5 * u_low[t]
            + alpha_6 * u_high[t]
        )

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        # 初始化结果容器
        # [改动7] 根据改进策略，输出稳健目标各分项而非原价差成本分解
        total_deficit_penalty = 0.0
        total_excess_penalty = 0.0
        total_dev_low_penalty = 0.0
        total_dev_high_penalty = 0.0
        total_safe_low_penalty = 0.0
        total_safe_high_penalty = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            # 获取变量值
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            q_safe_low_val = Q_safe_low[t].X
            q_safe_high_val = Q_safe_high[t].X
            u_low_val = u_low[t].X
            u_high_val = u_high[t].X
            
            # [改动7] 根据改进策略计算稳健目标分项
            total_deficit_penalty += alpha_1 * q_deficit_val
            total_excess_penalty += alpha_2 * q_excess_val
            total_dev_low_penalty += alpha_3 * q_dev_low_val
            total_dev_high_penalty += alpha_4 * q_dev_high_val
            total_safe_low_penalty += alpha_5 * u_low_val
            total_safe_high_penalty += alpha_6 * u_high_val
            
            # 构建分段详情
            segments_data = []
            for s in range(S):
                q_bid_val = Q_bid[t, s].X
                is_cleared_val = int(round(x[t, s].X))
                
                # [改动8] 根据改进策略，直接输出优化得到的申报价格变量 P_bid
                p_bid_val = P_bid[t, s].X
                
                segments_data.append({
                    "segment_index": s + 1, # 习惯上从1开始
                    "bid_quantity": q_bid_val,
                    "bid_price": p_bid_val,
                    "is_cleared": is_cleared_val
                })
            
            # 构建单时刻结果
            time_result = {
                "time_index": t,
                "total_bid_quantity": q_lt_bid_val,
                "total_cleared_quantity": q_lt_clear_val,
                "segments": segments_data,
                "quantities_breakdown": {
                    "safe_low_q": q_safe_low_val,
                    "safe_high_q": q_safe_high_val,
                    "u_low_q": u_low_val,
                    "u_high_q": u_high_val,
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
                # [改动7] 保持原字段名结构，但内容改为稳健目标惩罚分解
                "deficit_penalty": total_deficit_penalty,
                "excess_penalty": total_excess_penalty,
                "dev_low_penalty": total_dev_low_penalty,
                "dev_high_penalty": total_dev_high_penalty,
                "safe_low_penalty": total_safe_low_penalty,
                "safe_high_penalty": total_safe_high_penalty
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")
    
if __name__ == "__main__":
    import pandas as pd
    import numpy as np
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_tag", type=str, default="0601")
    args = parser.parse_args()
    data_tag = args.data_tag
    df = pd.read_csv(f"/Users/markov/Desktop/AI/AI for EL Market/code/data/PJM_price/2025{data_tag}.csv")
    P_LT_real = df["LT"].values.tolist()
    P_LT_noise = df["LT_noise"].values.tolist()
    P_DA_real = df["real"].values.tolist()
    P_DA_noise = df["noise"].values.tolist()
    
    
    boundary_conditions = {
        "num_time_steps": 24,
        "num_segments": 2,
        "dt": 1,
        "market_series_data": {
            "lt_clearing_price": P_LT_real,
            "da_spot_price": P_DA_noise,
            "actual_consumption": [61.13, 62.30, 62.53, 60.22, 58.53, 65.88, 59.82, 64.05, 64.43, 68.00, 68.52, 71.07, 68.34, 76.53, 73.39, 75.03, 77.66, 83.07, 86.17, 90.43, 90.39, 97.45, 98.24, 102.58, 103.32, 105.41, 104.61, 108.39, 110.78, 116.76, 113.74, 118.01, 120.47, 122.02, 124.41, 130.03, 129.19, 130.65, 135.54, 136.82, 133.81, 139.83, 139.72, 136.68, 140.90, 139.74, 139.86, 139.48, 141.73, 137.50, 139.29, 140.35, 136.24, 137.39, 136.79, 134.28, 132.93, 130.07, 131.09, 128.27, 128.47, 126.48, 124.17, 120.80, 120.27, 115.28, 117.76, 114.13, 111.88, 115.49, 107.07, 108.22, 110.35, 113.29, 109.11, 113.88, 111.49, 109.74, 113.56, 110.38, 108.66, 107.20, 100.69, 94.95, 88.67, 83.65, 78.69, 71.65, 73.72, 72.14, 61.35, 63.05, 63.61, 59.11, 63.00, 59.00],
            "contract_base_quantity": [36.68, 37.38, 37.52, 36.13, 35.12, 39.53, 35.89, 38.43, 38.66, 40.80, 41.11, 42.64, 41.00, 45.92, 44.03, 45.02, 46.60, 49.84, 51.70, 54.26, 54.23, 58.47, 58.95, 61.55, 61.99, 63.24, 62.77, 65.04, 66.47, 70.06, 68.24, 70.81, 72.28, 73.21, 74.64, 78.02, 77.52, 78.39, 81.33, 82.09, 80.29, 83.90, 83.83, 82.01, 84.54, 83.84, 83.92, 83.69, 85.04, 82.50, 83.57, 84.21, 81.74, 82.44, 82.07, 80.57, 79.76, 78.04, 78.65, 76.96, 77.08, 75.89, 74.50, 72.48, 72.16, 69.17, 70.66, 68.48, 67.13, 69.29, 64.24, 64.93, 66.21, 67.97, 65.46, 68.33, 66.89, 65.84, 68.14, 66.23, 65.20, 64.32, 60.41, 56.97, 53.20, 50.19, 47.21, 42.99, 44.23, 43.28, 36.81, 37.83, 38.16, 35.47, 37.80, 35.40],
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
    }
    
    import json
    results = solve_generator_bidding_strategy(boundary_conditions)
    with open(f"../model_result/code_result/code/rule1/evolve/{data_tag}_result.json", "w") as f:
        json.dump(results, f, indent=4)