import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于数学模型求解发电机组日前市场交易策略 (Unit Commitment & Economic Dispatch with CVaR)
    """
    
    # ==========================================
    # 1. 数据解包与预处理
    # ==========================================
    
    # 基础参数
    T_periods = boundary_conditions['num_time_periods'] # |T| = 96
    dt = boundary_conditions['time_step_duration']      # Delta t = 0.25
    
    # 场景信息
    scenarios = boundary_conditions['scenarios']        # S
    probs = boundary_conditions['scenario_probabilities'] # pi_s
    
    # 风险参数
    lam = boundary_conditions['risk_parameters']['lambda_risk']      # lambda
    beta = boundary_conditions['risk_parameters']['beta_confidence'] # beta
    
    # 机组信息
    unit_ids = boundary_conditions['unit_ids'] # G
    units = boundary_conditions['unit_specifications']
    
    # 合约与预测
    contracts = boundary_conditions['long_term_contracts']
    prices_da = boundary_conditions['price_forecasts']
    
    # 创建模型
    model = gp.Model("Generator_Bidding_Strategy_CVaR")
    model.setParam('OutputFlag', 0) # 关闭求解器日志输出
    
    # ==========================================
    # 2. 定义决策变量
    # ==========================================
    
    # --- 第一阶段变量 (日前决策，场景无关) ---
    # u[g, t]: 运行状态, y[g, t]: 启动, z[g, t]: 停机
    u = {}
    y = {}
    z = {}
    
    for g in unit_ids:
        for t in range(T_periods):
            u[g, t] = model.addVar(vtype=GRB.BINARY, name=f"u_{g}_{t}")
            y[g, t] = model.addVar(vtype=GRB.BINARY, name=f"y_{g}_{t}")
            z[g, t] = model.addVar(vtype=GRB.BINARY, name=f"z_{g}_{t}")

    # --- 第二阶段变量 (场景相关) ---
    # q[g, t, s]: 总出力, q_seg[g, t, n, s]: 分段出力
    q = {}
    q_seg = {}
    
    for g in unit_ids:
        segments = units[g]['cost_segments']
        for s in scenarios:
            for t in range(T_periods):
                q[g, t, s] = model.addVar(lb=0, vtype=GRB.CONTINUOUS, name=f"q_{g}_{t}_{s}")
                for seg in segments:
                    n = seg['segment_id']
                    q_seg[g, t, n, s] = model.addVar(lb=0, vtype=GRB.CONTINUOUS, name=f"q_seg_{g}_{t}_{n}_{s}")

    # --- 风险与辅助变量 ---
    # eta: VaR, zeta[s]: CVaR辅助变量, Profit[s]: 场景利润
    eta = model.addVar(lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="eta_VaR")
    zeta = {}
    Profit_s = {} # 这是一个表达式，不是直接变量，但在约束中定义
    
    for s in scenarios:
        zeta[s] = model.addVar(lb=0, vtype=GRB.CONTINUOUS, name=f"zeta_{s}")

    # ==========================================
    # 3. 定义约束条件
    # ==========================================
    
    for g in unit_ids:
        # 提取机组参数
        P_max = units[g]['max_output']
        P_min = units[g]['eco_min_output']
        R_up = units[g]['ramp_up_rate']
        R_down = units[g]['ramp_down_rate']
        T_on_min = units[g]['min_on_time']
        T_off_min = units[g]['min_off_time']
        
        # 初始状态
        u0 = units[g]['initial_conditions']['status']
        t0_on = units[g]['initial_conditions']['on_duration']
        t0_off = units[g]['initial_conditions']['off_duration']
        
        # 假设 t=-1 时的出力为初始状态下的最小出力 (如果开机) 或 0 (如果停机)
        # 用于 t=0 时的爬坡约束
        q_prev_init = u0 * P_min 

        # --- 机组运行逻辑约束 (日前决策) ---
        
        # 1. 初始时刻的最小开停机时间限制 (处理历史状态)
        # 如果初始已开机时间 < 最小开机时间，则必须继续开机
        if u0 == 1:
            remain_on = max(0, T_on_min - t0_on)
            for t in range(min(remain_on, T_periods)):
                model.addConstr(u[g, t] == 1, name=f"Init_On_{g}_{t}")
        # 如果初始已停机时间 < 最小停机时间，则必须继续停机
        else:
            remain_off = max(0, T_off_min - t0_off)
            for t in range(min(remain_off, T_periods)):
                model.addConstr(u[g, t] == 0, name=f"Init_Off_{g}_{t}")

        for t in range(T_periods):
            # 1. 启停状态关系
            if t == 0:
                model.addConstr(u[g, t] - u0 == y[g, t] - z[g, t], name=f"Logic_0_{g}")
            else:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"Logic_{g}_{t}")
            
            # 2. 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"Excl_{g}_{t}")
            
            # 3. 最小开机时间约束 (公式 3)
            # 注意：t 是 0-based index，公式中 T_on_min 是时段数
            # 只有当 t >= T_on_min - 1 时才应用完整的求和公式
            if t >= T_on_min - 1:
                # sum(u[tau]) from t-T_on_min+1 to t
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min + 1, t + 1)) >= T_on_min * y[g, t], 
                                name=f"MinOn_{g}_{t}")
            
            # 4. 最小停机时间约束 (公式 4)
            if t >= T_off_min - 1:
                model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min + 1, t + 1)) >= T_off_min * z[g, t],
                                name=f"MinOff_{g}_{t}")

        # --- 机组物理与市场出清约束 (场景相关) ---
        for s in scenarios:
            for t in range(T_periods):
                # 5. 出力上下限约束
                model.addConstr(q[g, t, s] >= P_min * u[g, t], name=f"Q_min_{g}_{t}_{s}")
                model.addConstr(q[g, t, s] <= P_max * u[g, t], name=f"Q_max_{g}_{t}_{s}")
                
                # 6. 爬坡滑坡约束
                if t == 0:
                    # t=0 时对比初始状态
                    model.addConstr(q[g, t, s] - q_prev_init <= R_up * u0 + P_max * y[g, t], name=f"RampUp_0_{g}_{s}")
                    model.addConstr(q_prev_init - q[g, t, s] <= R_down * u[g, t] + P_max * z[g, t], name=f"RampDown_0_{g}_{s}")
                else:
                    model.addConstr(q[g, t, s] - q[g, t-1, s] <= R_up * u[g, t-1] + P_max * y[g, t], name=f"RampUp_{g}_{t}_{s}")
                    model.addConstr(q[g, t-1, s] - q[g, t, s] <= R_down * u[g, t] + P_max * z[g, t], name=f"RampDown_{g}_{t}_{s}")
                
                # 7. 总出力与分段出力关系
                segments = units[g]['cost_segments']
                model.addConstr(q[g, t, s] == gp.quicksum(q_seg[g, t, seg['segment_id'], s] for seg in segments), 
                                name=f"SegSum_{g}_{t}_{s}")
                
                # 8. 分段出力上限约束 & 10. 经济调度原则 (价格接受者逻辑)
                da_price = prices_da[g][s][t]
                
                for seg in segments:
                    n = seg['segment_id']
                    mc = seg['marginal_cost']
                    cap = seg['capacity_limit']
                    
                    # 约束 8
                    model.addConstr(q_seg[g, t, n, s] <= cap, name=f"SegCap_{g}_{t}_{n}_{s}")
                    
                    # 约束 10: 线性化处理
                    # 如果预测电价 < 边际成本，则该段出力必须为 0
                    if da_price < mc:
                        model.addConstr(q_seg[g, t, n, s] == 0, name=f"EcoDispatch_{g}_{t}_{n}_{s}")

    # ==========================================
    # 4. 利润计算与 CVaR 约束
    # ==========================================
    
    # 计算每个场景的总利润 Pi_s
    # Pi_s = Sum_t Sum_g [ (P_DA - P_LT)*Q_LT + P_DA * q * dt - (Cost_var + Cost_nl + Cost_su) ]
    
    profit_exprs = {}
    
    for s in scenarios:
        revenue_lt_diff = 0
        revenue_da = 0
        cost_total = 0
        
        for g in unit_ids:
            # 成本参数
            C_nl = units[g]['no_load_cost']
            C_su = units[g]['startup_cost']
            segments = units[g]['cost_segments']
            
            # 合约参数
            P_LT_list = contracts[g]['price']
            Q_LT_list = contracts[g]['quantity']
            
            # 价格预测
            P_DA_list = prices_da[g][s]
            
            for t in range(T_periods):
                # 1. 中长期差价结算
                revenue_lt_diff += (P_DA_list[t] - P_LT_list[t]) * Q_LT_list[t]
                
                # 2. 日前市场售电收入 (Q_DA_clear = q * dt)
                revenue_da += P_DA_list[t] * q[g, t, s] * dt
                
                # 3. 成本计算
                # 变动成本
                var_cost = gp.quicksum(seg['marginal_cost'] * q_seg[g, t, seg['segment_id'], s] for seg in segments) * dt
                # 固定成本 (空载 + 启动)
                fixed_cost = C_nl * u[g, t] * dt + C_su * y[g, t]
                
                cost_total += var_cost + fixed_cost
        
        profit_exprs[s] = revenue_lt_diff + revenue_da - cost_total
        
        # 12. CVaR 辅助约束
        # eta - Pi_s <= zeta_s
        model.addConstr(eta - profit_exprs[s] <= zeta[s], name=f"CVaR_Aux_{s}")

    # ==========================================
    # 5. 目标函数
    # ==========================================
    
    # Max lambda * E[Pi] + (1-lambda) * CVaR
    # E[Pi] = sum(prob * Pi_s)
    # CVaR = eta - 1/(1-beta) * sum(prob * zeta_s)
    
    expected_profit = gp.quicksum(probs[s] * profit_exprs[s] for s in scenarios)
    cvar_term = eta - (1 / (1 - beta)) * gp.quicksum(probs[s] * zeta[s] for s in scenarios)
    
    objective = lam * expected_profit + (1 - lam) * cvar_term
    
    model.setObjective(objective, GRB.MAXIMIZE)
    
    # ==========================================
    # 6. 求解与结果封装
    # ==========================================
    
    model.optimize()
    
    if model.status != GRB.OPTIMAL:
        raise Exception("Optimization failed to find an optimal solution.")
    
    # 构建返回结果字典
    results = {
        "objective_value": model.ObjVal,
        "commitment_decisions": {},
        "dispatch_decisions": {},
        "segment_dispatch_details": {},
        "risk_metrics": {},
        "financial_metrics": {}
    }
    
    # 填充机组决策
    for g in unit_ids:
        # 启停决策
        results["commitment_decisions"][g] = {
            "is_on": [int(round(u[g, t].X)) for t in range(T_periods)],
            "is_startup": [int(round(y[g, t].X)) for t in range(T_periods)],
            "is_shutdown": [int(round(z[g, t].X)) for t in range(T_periods)]
        }
        
        # 出力决策
        results["dispatch_decisions"][g] = {}
        results["segment_dispatch_details"][g] = {}
        
        for s in scenarios:
            # 总出力
            results["dispatch_decisions"][g][s] = [q[g, t, s].X for t in range(T_periods)]
            
            # 分段出力详情 [T][N]
            seg_details = []
            segments = units[g]['cost_segments']
            # 确保按 segment_id 排序
            sorted_segs = sorted(segments, key=lambda x: x['segment_id'])
            
            for t in range(T_periods):
                t_segs = []
                for seg in sorted_segs:
                    n = seg['segment_id']
                    t_segs.append(q_seg[g, t, n, s].X)
                seg_details.append(t_segs)
            
            results["segment_dispatch_details"][g][s] = seg_details

    # 填充风险指标
    eta_val = eta.X
    zeta_vals = {s: zeta[s].X for s in scenarios}
    cvar_val = eta_val - (1 / (1 - beta)) * sum(probs[s] * zeta_vals[s] for s in scenarios)
    
    results["risk_metrics"] = {
        "VaR": eta_val,
        "CVaR_value": cvar_val,
        "loss_excess": zeta_vals
    }
    
    # 填充财务指标
    scenario_profits_val = {s: profit_exprs[s].getValue() for s in scenarios}
    expected_total_profit_val = sum(probs[s] * scenario_profits_val[s] for s in scenarios)
    
    results["financial_metrics"] = {
        "expected_total_profit": expected_total_profit_val,
        "scenario_profits": scenario_profits_val
    }
    
    return results

if __name__ == "__main__":
    boundary_conditions = {
        "num_time_periods": 96,
        "time_step_duration": 0.25,
        "nodes": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "unit_specifications": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 150, "marginal_cost": 280},
                    {"segment_id": 1, "capacity_limit": 16.67, "marginal_cost": 300},
                    {"segment_id": 2, "capacity_limit": 16.67, "marginal_cost": 320},
                    {"segment_id": 3, "capacity_limit": 16.67, "marginal_cost": 340},
                    {"segment_id": 4, "capacity_limit": 16.67, "marginal_cost": 360},
                    {"segment_id": 5, "capacity_limit": 16.67, "marginal_cost": 380},
                    {"segment_id": 6, "capacity_limit": 16.67, "marginal_cost": 400},
                    {"segment_id": 7, "capacity_limit": 16.67, "marginal_cost": 420},
                    {"segment_id": 8, "capacity_limit": 16.67, "marginal_cost": 440},
                    {"segment_id": 9, "capacity_limit": 16.67, "marginal_cost": 460}
                ],
                "no_load_cost": 80,
                "startup_cost": 450000,
                "initial_conditions": {
                    "status": 1,
                    "on_duration": 1,
                    "off_duration": 0
                },
                "min_on_time": 1,
                "min_off_time": 1,
                "eco_min_output": 0,
                "max_output": 300,
                "ramp_up_rate": 70,
                "ramp_down_rate": 70
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 150, "marginal_cost": 230},
                    {"segment_id": 1, "capacity_limit": 33.33, "marginal_cost": 250},
                    {"segment_id": 2, "capacity_limit": 33.33, "marginal_cost": 270},
                    {"segment_id": 3, "capacity_limit": 33.33, "marginal_cost": 290},
                    {"segment_id": 4, "capacity_limit": 33.33, "marginal_cost": 310},
                    {"segment_id": 5, "capacity_limit": 33.33, "marginal_cost": 330},
                    {"segment_id": 6, "capacity_limit": 33.33, "marginal_cost": 350},
                    {"segment_id": 7, "capacity_limit": 33.33, "marginal_cost": 370},
                    {"segment_id": 8, "capacity_limit": 33.33, "marginal_cost": 390},
                    {"segment_id": 9, "capacity_limit": 33.33, "marginal_cost": 410}
                ],
                "no_load_cost": 100,
                "startup_cost": 600000,
                "initial_conditions": {
                    "status": 1,
                    "on_duration": 1,
                    "off_duration": 0
                },
                "min_on_time": 1,
                "min_off_time": 1,
                "eco_min_output": 0,
                "max_output": 600,
                "ramp_up_rate": 50,
                "ramp_down_rate": 50
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node": "5",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 50, "marginal_cost": 550},
                    {"segment_id": 1, "capacity_limit": 5.56, "marginal_cost": 570},
                    {"segment_id": 2, "capacity_limit": 5.56, "marginal_cost": 590},
                    {"segment_id": 3, "capacity_limit": 5.56, "marginal_cost": 610},
                    {"segment_id": 4, "capacity_limit": 5.56, "marginal_cost": 630},
                    {"segment_id": 5, "capacity_limit": 5.56, "marginal_cost": 650},
                    {"segment_id": 6, "capacity_limit": 5.56, "marginal_cost": 670},
                    {"segment_id": 7, "capacity_limit": 5.56, "marginal_cost": 690},
                    {"segment_id": 8, "capacity_limit": 5.56, "marginal_cost": 710},
                    {"segment_id": 9, "capacity_limit": 5.56, "marginal_cost": 730}
                ],
                "no_load_cost": 50,
                "startup_cost": 50000,
                "initial_conditions": {
                    "status": 1,
                    "on_duration": 1,
                    "off_duration": 0,
                },
                "min_on_time": 1,
                "min_off_time": 1,
                "eco_min_output": 0,
                "max_output": 100,
                "ramp_up_rate": 100,
                "ramp_down_rate": 100
            }
        },
        "price_forecasts": {
            "g_c1": {
                "p25": [293.11, 285.14, 269.31, 241.72, 233.01, 224.89, 197.03, 204.38, 192.91, 186.08, 172.06, 171.28, 161.13, 151.03, 164.12, 158.46, 150.43, 158.12, 154.82, 154.59, 174.59, 190.64, 210.57, 226.70, 266.68, 309.93, 358.00, 406.39, 457.39, 529.16, 583.82, 641.34, 665.59, 707.85, 725.54, 722.59, 740.41, 741.75, 747.39, 743.55, 755.81, 746.36, 730.61, 660.62, 634.13, 573.10, 540.67, 548.20, 578.71, 627.08, 662.94, 655.87, 657.97, 648.54, 665.41, 647.89, 652.71, 666.72, 663.51, 649.66, 682.13, 670.56, 701.45, 713.29, 729.87, 721.03, 725.74, 683.88, 678.41, 679.55, 704.23, 700.15, 688.44, 692.15, 679.74, 684.87, 666.54, 646.56, 652.75, 626.05, 632.87, 615.27, 616.13, 601.56, 596.14, 571.27, 552.38, 532.41, 541.54, 499.07, 473.18, 444.23, 397.45, 362.72, 345.66, 308.90],
                "p50": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                "p75": [389.36, 385.99, 368.53, 339.24, 326.48, 320.55, 289.45, 305.87, 274.19, 277.13, 262.50, 256.58, 259.33, 249.27, 259.21, 254.33, 241.68, 253.46, 253.02, 260.95, 263.68, 282.16, 310.32, 314.97, 360.36, 387.25, 452.13, 495.48, 557.28, 618.97, 673.46, 733.03, 759.77, 811.47, 818.13, 825.59, 837.28, 824.30, 847.87, 841.68, 841.68, 838.12, 823.24, 759.94, 719.50, 675.13, 635.21, 631.64, 674.02, 709.72, 746.95, 742.73, 743.70, 735.99, 751.55, 743.77, 745.34, 749.31, 742.03, 742.80, 768.57, 767.57, 796.20, 798.56, 815.58, 814.50, 819.58, 772.69, 773.75, 779.90, 797.85, 796.71, 774.10, 780.67, 764.38, 765.13, 751.01, 741.31, 749.98, 709.20, 711.09, 707.63, 712.93, 692.08, 686.97, 654.21, 647.52, 634.10, 634.19, 594.20, 553.93, 534.82, 494.78, 459.37, 428.30, 402.46]
            },
            "g_c2": {
                "p25": [293.11, 285.14, 269.31, 241.72, 233.01, 224.89, 197.03, 204.38, 192.91, 186.08, 172.06, 171.28, 161.13, 151.03, 164.12, 158.46, 150.43, 158.12, 154.82, 154.59, 174.59, 190.64, 210.57, 226.70, 266.68, 309.93, 358.00, 406.39, 457.39, 529.16, 583.82, 641.34, 665.59, 707.85, 725.54, 722.59, 740.41, 741.75, 747.39, 743.55, 755.81, 746.36, 730.61, 660.62, 634.13, 573.10, 540.67, 548.20, 578.71, 627.08, 662.94, 655.87, 657.97, 648.54, 665.41, 647.89, 652.71, 666.72, 663.51, 649.66, 682.13, 670.56, 701.45, 713.29, 729.87, 721.03, 725.74, 683.88, 678.41, 679.55, 704.23, 700.15, 688.44, 692.15, 679.74, 684.87, 666.54, 646.56, 652.75, 626.05, 632.87, 615.27, 616.13, 601.56, 596.14, 571.27, 552.38, 532.41, 541.54, 499.07, 473.18, 444.23, 397.45, 362.72, 345.66, 308.90],
                "p50": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                "p75": [389.36, 385.99, 368.53, 339.24, 326.48, 320.55, 289.45, 305.87, 274.19, 277.13, 262.50, 256.58, 259.33, 249.27, 259.21, 254.33, 241.68, 253.46, 253.02, 260.95, 263.68, 282.16, 310.32, 314.97, 360.36, 387.25, 452.13, 495.48, 557.28, 618.97, 673.46, 733.03, 759.77, 811.47, 818.13, 825.59, 837.28, 824.30, 847.87, 841.68, 841.68, 838.12, 823.24, 759.94, 719.50, 675.13, 635.21, 631.64, 674.02, 709.72, 746.95, 742.73, 743.70, 735.99, 751.55, 743.77, 745.34, 749.31, 742.03, 742.80, 768.57, 767.57, 796.20, 798.56, 815.58, 814.50, 819.58, 772.69, 773.75, 779.90, 797.85, 796.71, 774.10, 780.67, 764.38, 765.13, 751.01, 741.31, 749.98, 709.20, 711.09, 707.63, 712.93, 692.08, 686.97, 654.21, 647.52, 634.10, 634.19, 594.20, 553.93, 534.82, 494.78, 459.37, 428.30, 402.46]
            },
            "g_g1": {
                "p25": [277.19, 265.32, 256.77, 221.19, 217.73, 205.77, 168.32, 185.43, 165.60, 148.79, 154.94, 142.27, 133.71, 130.77, 130.92, 124.21, 122.66, 129.61, 135.59, 134.97, 140.47, 164.04, 180.13, 194.71, 241.85, 262.65, 334.38, 372.42, 436.43, 503.60, 567.09, 608.14, 641.45, 691.05, 694.44, 693.61, 713.88, 708.38, 726.24, 715.15, 728.88, 725.05, 696.65, 644.34, 604.35, 551.53, 513.00, 519.95, 560.08, 601.61, 636.36, 622.15, 623.49, 608.46, 621.54, 622.51, 624.84, 640.09, 618.82, 652.02, 638.73, 669.50, 690.74, 706.16, 645.27, 661.96, 662.76, 668.42, 670.85, 670.65, 670.50, 654.09, 658.30, 646.27, 639.72, 647.97, 624.82, 631.32, 600.96, 600.89, 587.69, 590.82, 572.54, 573.55, 542.28, 521.85, 514.71, 486.93, 453.67, 419.24, 419.82, 375.98, 338.98, 322.73, 289.09, 284.29],
                "p50": [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77],
                "p75": [439.15, 426.28, 409.73, 393.15, 375.69, 363.73, 334.28, 339.39, 317.56, 307.75, 309.90, 294.23, 287.67, 284.71, 295.88, 287.17, 289.62, 285.57, 288.55, 289.93, 299.43, 326.00, 337.09, 352.67, 406.81, 425.61, 494.34, 532.38, 601.39, 653.56, 710.05, 771.10, 799.41, 850.01, 853.40, 852.57, 877.84, 868.34, 891.20, 870.11, 895.84, 884.01, 859.61, 797.30, 762.31, 706.49, 668.96, 668.91, 719.04, 758.57, 784.32, 782.11, 786.45, 780.42, 785.50, 780.47, 785.80, 792.05, 783.78, 808.98, 796.69, 840.46, 840.70, 867.12, 812.23, 819.92, 799.72, 832.38, 829.81, 821.61, 820.46, 809.05, 810.26, 797.23, 794.68, 805.93, 773.78, 790.28, 758.40, 757.33, 748.13, 754.26, 734.98, 723.99, 703.24, 673.81, 664.67, 637.89, 603.63, 575.20, 576.78, 530.94, 491.94, 472.69, 442.05, 448.25]
            }
        },
        "scenarios": ["p25", "p50", "p75"],
        "scenario_probabilities": {
            "p25": 0.25,
            "p50": 0.50,
            "p75": 0.25,
        },
        "risk_parameters": {
            "beta_confidence": 0.5,
            "lambda_risk": 0.75,
        },
        "long_term_contracts": {
            "g_c1": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_c2": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_g1": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            }
        },
        "Q_dev": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        },
        "P_dev": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        }
    }
    result = solve_generator_bidding_strategy(boundary_conditions)
    import json
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type2.json", "w") as f:
        json.dump(result, f, indent=4)