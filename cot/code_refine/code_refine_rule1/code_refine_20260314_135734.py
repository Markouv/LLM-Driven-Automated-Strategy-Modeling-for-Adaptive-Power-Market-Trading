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

    # [改动1] 新增：过渡期偏差修正、风险分层、安全区间与场景收益参数读取（来源：建议[1][2][3][4]）
    p_da_bias_adjustment = coeffs.get('da_price_bias_adjustment', 17.9321)
    mid_risk_lower = coeffs.get('mid_risk_price_lower', 115.29)
    mid_risk_upper = coeffs.get('mid_risk_price_upper', 136.01)

    valley_periods = set(boundary_conditions.get('valley_periods', []))
    worst_periods = set(boundary_conditions.get('worst_periods', []))

    risk_params = boundary_conditions.get('risk_parameters', {})
    normal_risk_params = risk_params.get('normal', {})
    high_risk_params = risk_params.get('high', {})

    alpha_bid = {
        'normal': normal_risk_params.get('alpha_bid', ratio_deficit),
        'high': high_risk_params.get('alpha_bid', ratio_deficit)
    }
    beta_bid = {
        'normal': normal_risk_params.get('beta_bid', ratio_excess),
        'high': high_risk_params.get('beta_bid', ratio_excess)
    }
    alpha_net = {
        'normal': normal_risk_params.get('alpha_net', ratio_dev_low),
        'high': high_risk_params.get('alpha_net', ratio_dev_low)
    }
    beta_net = {
        'normal': normal_risk_params.get('beta_net', ratio_dev_high),
        'high': high_risk_params.get('beta_net', ratio_dev_high)
    }
    gamma_bid = {
        'normal': normal_risk_params.get('gamma_bid', (alpha_bid['normal'] + beta_bid['normal']) / 2.0),
        'high': high_risk_params.get('gamma_bid', (alpha_bid['high'] + beta_bid['high']) / 2.0)
    }
    gamma_net = {
        'normal': normal_risk_params.get('gamma_net', (alpha_net['normal'] + beta_net['normal']) / 2.0),
        'high': high_risk_params.get('gamma_net', (alpha_net['high'] + beta_net['high']) / 2.0)
    }
    w_bid = {
        'normal': normal_risk_params.get('w_bid', 1.0),
        'high': high_risk_params.get('w_bid', 2.0)
    }
    w_net = {
        'normal': normal_risk_params.get('w_net', 1.0),
        'high': high_risk_params.get('w_net', 2.0)
    }
    w_profit = coeffs.get('w_profit', 0.0)

    # [改动1] 新增：场景价格与概率，若未提供则退化为规则型保守逻辑（Z_profit = 0）
    P_DA_scenarios = boundary_conditions.get('da_price_scenarios', None)
    scenario_probabilities = boundary_conditions.get('scenario_probabilities', None)
    if P_DA_scenarios is not None and len(P_DA_scenarios) > 0:
        K = len(P_DA_scenarios)
        if scenario_probabilities is None or len(scenario_probabilities) != K:
            scenario_probabilities = [1.0 / K] * K
    else:
        K = 0
        scenario_probabilities = []

    # [改动1] 新增：过渡期修正价格与风险层级外生识别（来源：建议[3][4]）
    P_DA_adj = [P_DA[t] + p_da_bias_adjustment for t in range(T)]
    risk_level = []
    for t in range(T):
        is_high_risk = (
            (t in valley_periods) or
            (t in worst_periods) or
            (mid_risk_lower <= P_DA_adj[t] <= mid_risk_upper)
        )
        risk_level.append('high' if is_high_risk else 'normal')

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # x[t, s]: 是否成交指示变量 (二进制变量)
    # 注意：虽然模型中提到了 P_bid，但在已知 P_LT 的情况下，
    # 我们可以直接优化成交状态 x，最后再反推 P_bid。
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

    # [改动2] 新增：安全中心偏离变量（来源：建议[2]）
    Delta_bid_pos = model.addVars(T, lb=0.0, name="Delta_bid_pos")
    Delta_bid_neg = model.addVars(T, lb=0.0, name="Delta_bid_neg")
    Delta_net_pos = model.addVars(T, lb=0.0, name="Delta_net_pos")
    Delta_net_neg = model.addVars(T, lb=0.0, name="Delta_net_neg")

    # [改动6] 修正：将分段成交量变量移到循环外统一定义，避免重复创建导致模型异常
    Q_clear_seg = model.addVars(T, S, lb=0.0, name="Q_clear_seg")

    # --- 3. 定义约束 ---
    
    M = max(Q_bid_max) * 1.5 if len(Q_bid_max) > 0 else 0.0  # Big-M

    for t in range(T):
        current_risk = risk_level[t]
        q_bid_target = gamma_bid[current_risk] * Q_actual[t]
        q_net_target = gamma_net[current_risk] * Q_actual[t]

        # 2.1 申报规则约束
        # 1. 两段电量相等约束: Q_bid[t, 0] == Q_bid[t, 1]
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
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
            model.addConstr(Q_clear_seg[t, s] >= 0, name=f"ClearSeg_NonNeg_{t}_{s}") # 冗余但清晰
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[t, s] for s in range(S)), name=f"Total_Clear_Def_{t}")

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

        # [改动3] 新增：总申报量安全区间约束（来源：建议[2][3]）
        model.addConstr(
            Q_LT_bid[t] >= alpha_bid[current_risk] * Q_actual[t],
            name=f"Bid_Safe_LB_{t}"
        )
        model.addConstr(
            Q_LT_bid[t] <= beta_bid[current_risk] * Q_actual[t],
            name=f"Bid_Safe_UB_{t}"
        )

        # [改动3] 新增：净合约量安全区间约束（来源：建议[2][3]）
        model.addConstr(
            Q_net[t] >= alpha_net[current_risk] * Q_actual[t],
            name=f"Net_Safe_LB_{t}"
        )
        model.addConstr(
            Q_net[t] <= beta_net[current_risk] * Q_actual[t],
            name=f"Net_Safe_UB_{t}"
        )

        # [改动3] 新增：安全中心偏离定义约束（来源：建议[2]）
        model.addConstr(
            Q_LT_bid[t] - q_bid_target == Delta_bid_pos[t] - Delta_bid_neg[t],
            name=f"Bid_Target_Deviation_{t}"
        )
        model.addConstr(
            Q_net[t] - q_net_target == Delta_net_pos[t] - Delta_net_neg[t],
            name=f"Net_Target_Deviation_{t}"
        )

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    # 用于记录各部分成本以便后续输出
    # 注意：这里是在构建表达式，求解后才能取值
    # 由于 Gurobi 的 LinExpr 对象不能直接用于后续结果提取时的赋值，
    # 我们将在求解后重新计算一遍数值。
    
    for t in range(T):
        current_risk = risk_level[t]

        # [改动4] 修改：主目标改为“安全优先 + 安全中心偏离 + 可选场景收益微调”
        # 第一层：考核风险最小化（来源：建议[2]）
        obj_expr += Q_deficit[t] + Q_excess[t] + Q_dev_low[t] + Q_dev_high[t]

        # 第二层：偏离安全中心最小化（来源：建议[2][3]）
        obj_expr += w_bid[current_risk] * (Delta_bid_pos[t] + Delta_bid_neg[t])
        obj_expr += w_net[current_risk] * (Delta_net_pos[t] + Delta_net_neg[t])

        # 第三层：有限收益优化项，仅在提供场景时启用（来源：建议[1][2]）
        if K > 0 and w_profit != 0.0:
            for k in range(K):
                diff_LT_DA_scen = P_LT[t] - P_DA_scenarios[k][t]
                obj_expr += w_profit * scenario_probabilities[k] * diff_LT_DA_scen * Q_LT_clear[t]

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        # 初始化结果容器
        total_safe_cost = 0.0
        total_center_cost = 0.0
        total_profit_term = 0.0
        
        # 保留原有分项返回字段，便于兼容
        total_spread_cost = 0.0
        total_deficit_cost = 0.0
        total_excess_cost = 0.0
        total_dev_low_cost = 0.0
        total_dev_high_cost = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            current_risk = risk_level[t]
            q_bid_target = gamma_bid[current_risk] * Q_actual[t]
            q_net_target = gamma_net[current_risk] * Q_actual[t]

            # 获取变量值
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            delta_bid_pos_val = Delta_bid_pos[t].X
            delta_bid_neg_val = Delta_bid_neg[t].X
            delta_net_pos_val = Delta_net_pos[t].X
            delta_net_neg_val = Delta_net_neg[t].X
            
            # [改动5] 修改：按新目标函数重算分项
            total_safe_cost += q_deficit_val + q_excess_val + q_dev_low_val + q_dev_high_val
            total_center_cost += (
                w_bid[current_risk] * (delta_bid_pos_val + delta_bid_neg_val) +
                w_net[current_risk] * (delta_net_pos_val + delta_net_neg_val)
            )

            if K > 0 and w_profit != 0.0:
                for k in range(K):
                    diff_LT_DA_scen = P_LT[t] - P_DA_scenarios[k][t]
                    total_profit_term += w_profit * scenario_probabilities[k] * diff_LT_DA_scen * q_lt_clear_val

            # 保留原有分项成本口径，便于兼容旧接口，但不再作为主优化依据
            diff_LT_DA = P_LT[t] - P_DA[t]
            diff_DA_LT = P_DA[t] - P_LT[t]
            total_spread_cost += diff_LT_DA * q_lt_clear_val
            
            if P_LT[t] > P_DA[t]:
                total_deficit_cost += k_deficit * diff_LT_DA * q_deficit_val
                total_dev_low_cost += k_dev_low * diff_LT_DA * q_dev_low_val
            
            if P_DA[t] > P_LT[t]:
                total_excess_cost += k_excess * diff_DA_LT * q_excess_val
                total_dev_high_cost += k_dev_high * diff_DA_LT * q_dev_high_val
            
            # 构建分段详情
            segments_data = []
            for s in range(S):
                q_bid_val = Q_bid[t, s].X
                is_cleared_val = int(round(x[t, s].X))
                
                # 确定申报价格策略
                # 逻辑：如果优化结果建议成交(x=1)，则报顶价；否则报底价
                # 注意：如果底价 > 出清价，即使报底价也会成交，但这在模型假设中通常不发生或由x控制
                # 这里严格按照策略执行逻辑输出
                if is_cleared_val == 1:
                    p_bid_val = P_bid_max[t]
                else:
                    p_bid_val = P_bid_min[t]
                
                segments_data.append({
                    "segment_index": s + 1, # 习惯上从1开始
                    "bid_quantity": q_bid_val,
                    "bid_price": p_bid_val,
                    "is_cleared": is_cleared_val
                })
            
            # 构建单时刻结果
            time_result = {
                "time_index": t,
                "risk_level": current_risk,  # [改动5] 新增：返回风险层级
                "da_price_adjusted": P_DA_adj[t],  # [改动5] 新增：返回修正价格
                "total_bid_quantity": q_lt_bid_val,
                "total_cleared_quantity": q_lt_clear_val,
                "bid_target_quantity": q_bid_target,  # [改动5] 新增：申报安全中心
                "net_target_quantity": q_net_target,  # [改动5] 新增：净合约安全中心
                "segments": segments_data,
                "quantities_breakdown": {
                    "deficit_q": q_deficit_val,
                    "excess_q": q_excess_val,
                    "net_contract_q": q_net_val,
                    "dev_low_q": q_dev_low_val,
                    "dev_high_q": q_dev_high_val,
                    "delta_bid_pos": delta_bid_pos_val,   # [改动5] 新增
                    "delta_bid_neg": delta_bid_neg_val,   # [改动5] 新增
                    "delta_net_pos": delta_net_pos_val,   # [改动5] 新增
                    "delta_net_neg": delta_net_neg_val    # [改动5] 新增
                }
            }
            bidding_strategy_per_time.append(time_result)
            
        results = {
            "objective_value": model.ObjVal,
            "cost_breakdown": {
                "safe_cost": total_safe_cost,          # [改动5] 新增：新目标分项
                "center_cost": total_center_cost,      # [改动5] 新增：新目标分项
                "profit_term": total_profit_term,      # [改动5] 新增：新目标分项
                "spread_cost": total_spread_cost,      # 保留旧字段兼容
                "deficit_cost": total_deficit_cost,
                "excess_cost": total_excess_cost,
                "dev_low_cost": total_dev_low_cost,
                "dev_high_cost": total_dev_high_cost
            },
            "risk_summary": {  # [改动5] 新增：风险识别摘要
                "valley_periods": sorted(list(valley_periods)),
                "worst_periods": sorted(list(worst_periods)),
                "mid_risk_price_lower": mid_risk_lower,
                "mid_risk_price_upper": mid_risk_upper,
                "da_price_bias_adjustment": p_da_bias_adjustment
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")