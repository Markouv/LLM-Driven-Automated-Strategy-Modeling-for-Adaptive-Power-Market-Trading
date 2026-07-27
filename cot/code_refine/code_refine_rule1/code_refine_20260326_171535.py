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
    
    k_deficit = coeffs['penalty_coeff_deficit']            # 1.5
    k_excess = coeffs['penalty_coeff_excess']              # 1.2
    k_dev_low = coeffs['penalty_coeff_dev_low']            # 1.1
    k_dev_high = coeffs['penalty_coeff_dev_high']          # 0.9

    # [改动1] 根据改进策略新增保守日前价格参数，并计算 Δ^DA 与 \tilde{P}^{DA}
    mae_da = coeffs['da_price_mae']
    bias_da = coeffs['da_price_bias']
    alpha = coeffs['da_price_conservative_alpha']
    epsilon = coeffs['price_epsilon']
    delta_da = max(0.5 * mae_da, abs(bias_da))
    P_DA_tilde = [P_DA[t] - alpha * delta_da for t in range(T)]

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # [改动2] 根据改进策略新增申报价格变量 P_bid
    P_bid = model.addVars(T, S, lb=0.0, name="P_bid")
    
    # x[t, s]: 是否成交指示变量 (二进制变量)
    x = model.addVars(T, S, vtype=GRB.BINARY, name="x")
    
    # 中间变量 (为了方便约束表达，显式定义)
    Q_LT_bid = model.addVars(T, lb=0.0, name="Q_LT_bid")       # 总申报电量
    Q_LT_clear = model.addVars(T, lb=0.0, name="Q_LT_clear")   # 总成交电量
    Q_net = model.addVars(T, lb=-GRB.INFINITY, name="Q_net")   # 净合约电量
    
    # 考核电量 (非负)
    Q_deficit = model.addVars(T, lb=0.0, name="Q_deficit")     # 缺额电量
    Q_excess = model.addVars(T, lb=0.0, name="Q_excess")       # 超额电量
    Q_dev_low = model.addVars(T, lb=0.0, name="Q_dev_low")     # 低偏差电量
    Q_dev_high = model.addVars(T, lb=0.0, name="Q_dev_high")   # 高偏差电量

    # [改动3] 将分段成交量变量移到循环外统一定义，避免重复创建
    Q_clear_seg = model.addVars(T, S, lb=0.0, name="Q_clear_seg")

    # --- 3. 定义约束 ---
    M = max(Q_bid_max) * 1.5  # Big-M
    
    for t in range(T):
        # 2.1 申报规则约束
        # 1. 两段电量相等约束: Q_bid[t, 0] == Q_bid[t, 1]
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # [改动4] 根据改进策略新增申报价格上下限约束
        for s in range(S):
            model.addConstr(P_bid[t, s] >= P_bid_min[t], name=f"Bid_Price_Min_{t}_{s}")
            model.addConstr(P_bid[t, s] <= P_bid_max[t], name=f"Bid_Price_Max_{t}_{s}")
        
        # 4. 申报电量上限约束 (非负已在变量定义中设置)
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        # 2.2 市场出清逻辑
        for s in range(S):
            # 如果 x=0, Q_clear_seg = 0
            model.addConstr(Q_clear_seg[t, s] <= M * x[t, s], name=f"ClearSeg_UB1_{t}_{s}")
            # 如果 x=1, Q_clear_seg = Q_bid[t, s]
            model.addConstr(Q_clear_seg[t, s] <= Q_bid[t, s], name=f"ClearSeg_UB2_{t}_{s}")
            model.addConstr(Q_clear_seg[t, s] >= Q_bid[t, s] - M * (1 - x[t, s]), name=f"ClearSeg_LB_{t}_{s}")
            model.addConstr(Q_clear_seg[t, s] >= 0, name=f"ClearSeg_NonNeg_{t}_{s}")  # 冗余但清晰

            # [改动4] 根据改进策略新增成交逻辑一致性约束
            model.addGenConstrIndicator(x[t, s], True, P_bid[t, s] >= P_LT[t] + epsilon, name=f"Price_Clear_Logic_On_{t}_{s}")
            model.addGenConstrIndicator(x[t, s], False, P_bid[t, s] <= P_LT[t] - epsilon, name=f"Price_Clear_Logic_Off_{t}_{s}")
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[t, s] for s in range(S)), name=f"Total_Clear_Def_{t}")

        # 2.3 考核电量计算约束
        
        # 1. 缺额电量: Q_deficit >= 0.3 * Q_actual - Q_LT_bid
        model.addConstr(Q_deficit[t] >= ratio_deficit * Q_actual[t] - Q_LT_bid[t], name=f"Deficit_Calc_{t}")
        
        # 2. 超额电量: Q_excess >= Q_LT_bid - 1.08 * Q_actual
        model.addConstr(Q_excess[t] >= Q_LT_bid[t] - ratio_excess * Q_actual[t], name=f"Excess_Calc_{t}")
        
        # [改动5] 根据改进策略，净合约电量定义改为 0.6 * Q_actual + Q_LT_clear
        model.addConstr(Q_net[t] == 0.6 * Q_actual[t] + Q_LT_clear[t], name=f"Net_Contract_Def_{t}")
        
        # 4. 低偏差电量: Q_dev_low >= 0.8 * Q_actual - Q_net
        model.addConstr(Q_dev_low[t] >= ratio_dev_low * Q_actual[t] - Q_net[t], name=f"Dev_Low_Calc_{t}")
        
        # 5. 高偏差电量: Q_dev_high >= Q_net - 1.15 * Q_actual
        model.addConstr(Q_dev_high[t] >= Q_net[t] - ratio_dev_high * Q_actual[t], name=f"Dev_High_Calc_{t}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    # 用于记录各部分成本以便后续输出
    # 注意：这里是在构建表达式，求解后才能取值
    # 由于 Gurobi 的 LinExpr 对象不能直接用于后续结果提取时的赋值，
    # 我们将在求解后重新计算一遍数值。
    
    for t in range(T):
        # [改动6] 所有涉及日前价格的项统一替换为保守日前价格
        diff_LT_DA = P_LT[t] - P_DA_tilde[t]
        diff_DA_LT = P_DA_tilde[t] - P_LT[t]
        
        # 1. 价差损益 (C_spread)
        # 成本 = (P_LT - \tilde{P}_DA) * Q_clear
        obj_expr += diff_LT_DA * Q_LT_clear[t]
        
        # 2. 缺额回收成本 (C_deficit)
        # 仅当 P_LT > \tilde{P}_DA 时产生
        if P_LT[t] > P_DA_tilde[t]:
            coeff = k_deficit * diff_LT_DA
            obj_expr += coeff * Q_deficit[t]
            
        # 3. 超额回收成本 (C_excess)
        # 仅当 \tilde{P}_DA > P_LT 时产生
        if P_DA_tilde[t] > P_LT[t]:
            coeff = k_excess * diff_DA_LT
            obj_expr += coeff * Q_excess[t]
            
        # 4. 低偏差回收成本 (C_dev_low)
        # 仅当 P_LT > \tilde{P}_DA 时产生
        if P_LT[t] > P_DA_tilde[t]:
            coeff = k_dev_low * diff_LT_DA
            obj_expr += coeff * Q_dev_low[t]
            
        # 5. 高偏差回收成本 (C_dev_high)
        # 仅当 \tilde{P}_DA > P_LT 时产生
        if P_DA_tilde[t] > P_LT[t]:
            coeff = k_dev_high * diff_DA_LT
            obj_expr += coeff * Q_dev_high[t]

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
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            
            # [改动7] 按保守日前价格计算分项成本
            diff_LT_DA = P_LT[t] - P_DA_tilde[t]
            diff_DA_LT = P_DA_tilde[t] - P_LT[t]
            
            total_spread_cost += diff_LT_DA * q_lt_clear_val
            
            if P_LT[t] > P_DA_tilde[t]:
                total_deficit_cost += k_deficit * diff_LT_DA * q_deficit_val
                total_dev_low_cost += k_dev_low * diff_LT_DA * q_dev_low_val
            
            if P_DA_tilde[t] > P_LT[t]:
                total_excess_cost += k_excess * diff_DA_LT * q_excess_val
                total_dev_high_cost += k_dev_high * diff_DA_LT * q_dev_high_val
            
            # 构建分段详情
            segments_data = []
            for s in range(S):
                q_bid_val = Q_bid[t, s].X
                is_cleared_val = int(round(x[t, s].X))
                # [改动7] 返回优化得到的实际申报价格变量值
                p_bid_val = P_bid[t, s].X
                
                segments_data.append({
                    "segment_index": s + 1,  # 习惯上从1开始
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
            "conservative_da_adjustment": {
                "delta_da": delta_da,
                "alpha": alpha,
                "mae_da": mae_da,
                "bias_da": bias_da,
                "conservative_da_prices": P_DA_tilde
            },
            "cost_breakdown": {
                "spread_cost": total_spread_cost,
                "deficit_cost": total_deficit_cost,
                "excess_cost": total_excess_cost,
                "dev_low_cost": total_dev_low_cost,
                "dev_high_cost": total_dev_high_cost
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")