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
    
    k_deficit = coeffs['penalty_coeff_deficit']            # 保留原参数提取，主目标中不再使用
    k_excess = coeffs['penalty_coeff_excess']              # 保留原参数提取，主目标中不再使用
    k_dev_low = coeffs['penalty_coeff_dev_low']            # 保留原参数提取，主目标中不再使用
    k_dev_high = coeffs['penalty_coeff_dev_high']          # 保留原参数提取，主目标中不再使用

    # [改动1] 新增：P_LT 仅用于辅助判断、情景测算和人工复核，不进入主目标函数
    mbe = coeffs.get('lt_price_mbe', 31.3313)
    sigma_e = coeffs.get('lt_price_error_std', 89.7937)
    robust_k = coeffs.get('lt_price_robust_k', 0.5)
    P_LT_adj = [p - mbe for p in P_LT]
    P_LT_robust = [p - robust_k * sigma_e for p in P_LT]

    # [改动1] 新增：分时段风险控制参数（建议[4]）
    risk_params = boundary_conditions.get('risk_control', {})
    peak_periods = set(risk_params.get('peak_periods', []))
    valley_periods = set(risk_params.get('valley_periods', []))
    worst_periods = set(risk_params.get('worst_periods', [20]))  # 第21小时若按0开始索引则为20

    w_def_base = risk_params.get('w_def_base', 1.0)
    w_exc_base = risk_params.get('w_exc_base', 1.0)
    w_low_base = risk_params.get('w_low_base', 1.0)
    w_high_base = risk_params.get('w_high_base', 1.0)

    w_def_peak = risk_params.get('w_def_peak', w_def_base)
    w_exc_peak = risk_params.get('w_exc_peak', w_exc_base)
    w_low_peak = risk_params.get('w_low_peak', w_low_base)
    w_high_peak = risk_params.get('w_high_peak', w_high_base)

    w_def_worst = risk_params.get('w_def_worst', w_def_peak)
    w_exc_worst = risk_params.get('w_exc_worst', w_exc_peak)
    w_low_worst = risk_params.get('w_low_worst', w_low_peak)
    w_high_worst = risk_params.get('w_high_worst', w_high_peak)

    alpha_valley_lower = risk_params.get('alpha_valley_lower', 0.0)
    alpha_valley_upper = risk_params.get('alpha_valley_upper', 1.0)
    alpha_peak_lower = risk_params.get('alpha_peak_lower', alpha_valley_lower)
    alpha_peak_upper = risk_params.get('alpha_peak_upper', alpha_valley_upper)
    alpha_worst_lower = risk_params.get('alpha_worst_lower', alpha_peak_lower)
    alpha_worst_upper = risk_params.get('alpha_worst_upper', alpha_peak_upper)

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # [改动2] 新增：显式申报价格变量，保留价格上下限约束
    P_bid = model.addVars(T, S, lb=0.0, name="P_bid")
    
    # 中间变量 (为了方便约束表达，显式定义)
    Q_LT_bid = model.addVars(T, lb=0.0, name="Q_LT_bid")       # 总申报电量
    Q_LT_clear = model.addVars(T, lb=0.0, name="Q_LT_clear")   # 总成交电量（情景分析量/执行后结果量）
    Q_net = model.addVars(T, lb=-GRB.INFINITY, name="Q_net")   # 净合约电量
    
    # [改动2] 新增：规则化成交分层变量（建议[2]）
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
        
        # [改动3] 新增：总申报电量与 must/flex 分解关系（建议[2]）
        model.addConstr(Q_LT_bid[t] == Q_must[t] + Q_flex[t], name=f"Must_Flex_Def_{t}")
        
        # 4. 申报电量上限约束 (非负已在变量定义中设置)
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")

        # [改动3] 新增：申报价格上下限约束（原逻辑要求保持不变）
        for s in range(S):
            model.addConstr(P_bid[t, s] >= P_bid_min[t], name=f"Bid_Price_Min_{t}_{s}")
            model.addConstr(P_bid[t, s] <= P_bid_max[t], name=f"Bid_Price_Max_{t}_{s}")

        # [改动3] 新增：规则化报价逻辑
        # 必须保障电量采用保守成交报价；在两段结构下，用第一段高价策略表达“至少一部分申报段采用高报价策略”
        if S >= 1:
            model.addConstr(P_bid[t, 0] == P_bid_max[t], name=f"Must_Seg_High_Price_{t}")
        if S >= 2:
            model.addConstr(P_bid[t, 1] >= P_bid_min[t], name=f"Flex_Seg_NonAggressive_Min_{t}")
            model.addConstr(P_bid[t, 1] <= P_bid_max[t], name=f"Flex_Seg_NonAggressive_Max_{t}")

        # [改动4] 修改：取消基于已知 P_LT 的精确成交控制，Q_LT_clear 改为情景分析量/执行后结果量
        # 采用保守情景：仅将必须保障电量视为可成交上界，不再通过 x 精确控制成交
        model.addConstr(Q_LT_clear[t] <= Q_must[t], name=f"Clear_Upper_By_Must_{t}")
        model.addConstr(Q_LT_clear[t] <= Q_LT_bid[t], name=f"Clear_Upper_By_Bid_{t}")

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

        # [改动3] 新增：分时段申报边界约束（建议[4]）
        if t in worst_periods:
            model.addConstr(Q_LT_bid[t] >= alpha_worst_lower * Q_actual[t], name=f"Worst_Bid_Lower_{t}")
            model.addConstr(Q_LT_bid[t] <= alpha_worst_upper * Q_actual[t], name=f"Worst_Bid_Upper_{t}")
        elif t in peak_periods:
            model.addConstr(Q_LT_bid[t] >= alpha_peak_lower * Q_actual[t], name=f"Peak_Bid_Lower_{t}")
            model.addConstr(Q_LT_bid[t] <= alpha_peak_upper * Q_actual[t], name=f"Peak_Bid_Upper_{t}")
        elif t in valley_periods:
            model.addConstr(Q_LT_bid[t] >= alpha_valley_lower * Q_actual[t], name=f"Valley_Bid_Lower_{t}")
            model.addConstr(Q_LT_bid[t] <= alpha_valley_upper * Q_actual[t], name=f"Valley_Bid_Upper_{t}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    # [改动5] 修改：删除所有基于 P_LT 点预测值的精确套利项和罚价系数项，
    # 主目标函数改为最小化风险暴露电量加权和（建议[1]、[4]）
    for t in range(T):
        if t in worst_periods:
            w_def_t = w_def_worst
            w_exc_t = w_exc_worst
            w_low_t = w_low_worst
            w_high_t = w_high_worst
        elif t in peak_periods:
            w_def_t = w_def_peak
            w_exc_t = w_exc_peak
            w_low_t = w_low_peak
            w_high_t = w_high_peak
        else:
            w_def_t = w_def_base
            w_exc_t = w_exc_base
            w_low_t = w_low_base
            w_high_t = w_high_base

        obj_expr += (
            w_def_t * Q_deficit[t] +
            w_exc_t * Q_excess[t] +
            w_low_t * Q_dev_low[t] +
            w_high_t * Q_dev_high[t]
        )

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        # 初始化结果容器
        total_deficit_risk = 0.0
        total_excess_risk = 0.0
        total_dev_low_risk = 0.0
        total_dev_high_risk = 0.0
        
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
            
            # [改动6] 修改：返回风险暴露汇总，不再计算基于 P_LT 的成本项
            total_deficit_risk += q_deficit_val
            total_excess_risk += q_excess_val
            total_dev_low_risk += q_dev_low_val
            total_dev_high_risk += q_dev_high_val
            
            # 构建分段详情
            segments_data = []
            for s in range(S):
                q_bid_val = Q_bid[t, s].X
                p_bid_val = P_bid[t, s].X
                
                # [改动6] 修改：不再输出由 x 精确控制的成交状态，改为规则化报价结果
                segments_data.append({
                    "segment_index": s + 1,  # 习惯上从1开始
                    "bid_quantity": q_bid_val,
                    "bid_price": p_bid_val
                })
            
            # [改动6] 新增：输出时段类型与辅助价格，供情景测算和人工复核使用
            if t in worst_periods:
                period_type = "worst"
            elif t in peak_periods:
                period_type = "peak"
            elif t in valley_periods:
                period_type = "valley"
            else:
                period_type = "flat"

            # 构建单时刻结果
            time_result = {
                "time_index": t,
                "period_type": period_type,
                "total_bid_quantity": q_lt_bid_val,
                "total_cleared_quantity_scenario": q_lt_clear_val,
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
            "risk_breakdown": {
                "deficit_risk_quantity": total_deficit_risk,
                "excess_risk_quantity": total_excess_risk,
                "dev_low_risk_quantity": total_dev_low_risk,
                "dev_high_risk_quantity": total_dev_high_risk
            },
            "auxiliary_price_parameters": {
                "mbe": mbe,
                "sigma_e": sigma_e,
                "robust_k": robust_k
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")