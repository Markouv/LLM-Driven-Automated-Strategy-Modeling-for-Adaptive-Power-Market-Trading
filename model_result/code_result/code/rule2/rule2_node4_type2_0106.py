import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于随机规划和CVaR的发电侧日前市场交易策略优化求解器。
    """
    
    # ==========================================
    # 1. 数据解包与预处理
    # ==========================================
    
    # 基础参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    
    # 风险参数
    beta = boundary_conditions['risk_params']['beta']
    alpha = boundary_conditions['risk_params']['alpha']
    
    # 场景数据
    scenarios = boundary_conditions['scenarios']
    probs = boundary_conditions['scenario_probabilities'] # dict: {s_name: prob}
    
    # 机组与合约数据
    unit_ids = boundary_conditions['unit_ids']
    unit_params = boundary_conditions['unit_parameters']
    lt_contracts = boundary_conditions['long_term_contracts']
    
    # 电价预测数据
    price_forecasts = boundary_conditions['price_forecasts']
    
    # 创建模型
    model = gp.Model("Generator_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出，如需调试可设为1
    
    # ==========================================
    # 2. 定义决策变量
    # ==========================================
    
    # --- 第一阶段变量 (场景无关) ---
    # u: 状态 (0/1), y: 启动 (0/1), z: 停机 (0/1)
    u = model.addVars(unit_ids, range(T), vtype=GRB.BINARY, name="u")
    y = model.addVars(unit_ids, range(T), vtype=GRB.BINARY, name="y")
    z = model.addVars(unit_ids, range(T), vtype=GRB.BINARY, name="z")
    
    # --- 第二阶段变量 (场景相关) ---
    # q: 总出力, q_seg: 分段出力
    # 索引: (unit, t, scenario)
    q = model.addVars(unit_ids, range(T), scenarios, vtype=GRB.CONTINUOUS, name="q")
    
    # 为了方便处理分段，先构建分段索引列表
    # q_seg 索引: (unit, t, segment_index, scenario)
    q_seg = {}
    for g in unit_ids:
        n_segments = len(unit_params[g]['cost_segments'])
        for t in range(T):
            for s in scenarios:
                for n in range(n_segments):
                    q_seg[g, t, n, s] = model.addVar(lb=0, name=f"q_seg_{g}_{t}_{n}_{s}")

    # --- 风险计算变量 ---
    zeta = model.addVar(lb=-GRB.INFINITY, name="zeta_VaR") # VaR 可以是负数（亏损）
    eta = model.addVars(scenarios, lb=0, name="eta_CVaR_aux") # eta >= 0
    
    # ==========================================
    # 3. 定义约束条件
    # ==========================================
    
    for g in unit_ids:
        # 提取机组参数
        p = unit_params[g]
        node_id = p['node_id']
        
        # 初始状态
        u0 = p['initial_status']
        # 初始出力假设：如果开机则为最小经济出力，关机则为0 (用于t=0的爬坡)
        q0_val = p['min_eco_output'] * u0 
        
        # 遍历时段
        for t in range(T):
            
            # --- 3.1 机组运行逻辑约束 (第一阶段) ---
            
            # (1) 状态逻辑: u_t - u_{t-1} = y_t - z_t
            if t == 0:
                model.addConstr(u[g, t] - u0 == y[g, t] - z[g, t], name=f"Logic_0_{g}")
            else:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"Logic_{t}_{g}")
            
            # (2) 启停互斥
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"Excl_{t}_{g}")
            
            # (3) 最小开机时间 (Forward-looking formulation to ensure feasibility)
            # 原始公式在 y_t=1 时要求过去 u=1，这与 y_t=1 意味着 u_{t-1}=0 矛盾。
            # 采用标准逻辑：如果 t 时刻启动 (y_t=1)，则从 t 到 t + T_on_min - 1 必须保持开机 (u=1)。
            T_on_min = p['min_on_time']
            if T_on_min > 0:
                # 能够维持 T_on_min 的最后时刻
                end_tau = min(t + T_on_min, T)
                # 约束：在未来窗口内的 u 之和 >= 窗口长度 * y_t
                # 实际上更强的约束是：对于窗口内每个 k，u_k >= y_t
                for k in range(t, end_tau):
                    model.addConstr(u[g, k] >= y[g, t], name=f"MinUp_{g}_{t}_{k}")

            # (4) 最小停机时间 (Forward-looking)
            # 如果 t 时刻停机 (z_t=1)，则从 t 到 t + T_off_min - 1 必须保持停机 (u=0 => 1-u=1)。
            T_off_min = p['min_off_time']
            if T_off_min > 0:
                end_tau = min(t + T_off_min, T)
                for k in range(t, end_tau):
                    model.addConstr(1 - u[g, k] >= z[g, t], name=f"MinDown_{g}_{t}_{k}")

            # --- 3.2 机组物理约束 (第二阶段) ---
            
            for s in scenarios:
                # (5) 出力上下限
                model.addConstr(q[g, t, s] >= p['min_eco_output'] * u[g, t], name=f"Qmin_{g}_{t}_{s}")
                model.addConstr(q[g, t, s] <= p['max_output'] * u[g, t], name=f"Qmax_{g}_{t}_{s}")
                
                # (6) 爬坡约束
                # 获取上一时刻出力变量或值
                if t == 0:
                    q_prev = q0_val
                    u_prev = u0
                else:
                    q_prev = q[g, t-1, s]
                    u_prev = u[g, t-1]
                
                # 向上爬坡
                model.addConstr(
                    q[g, t, s] - q_prev <= p['ramp_up_rate'] * u_prev + p['max_output'] * y[g, t],
                    name=f"RampUp_{g}_{t}_{s}"
                )
                # 向下爬坡
                model.addConstr(
                    q_prev - q[g, t, s] <= p['ramp_down_rate'] * u[g, t] + p['max_output'] * z[g, t],
                    name=f"RampDown_{g}_{t}_{s}"
                )
                
                # (7) 分段出力汇总
                # sum(q_seg) == q
                seg_sum = gp.quicksum(q_seg[g, t, n, s] for n in range(len(p['cost_segments'])))
                model.addConstr(q[g, t, s] == seg_sum, name=f"SegSum_{g}_{t}_{s}")
                
                # (8) 分段出力限制
                for n, seg_info in enumerate(p['cost_segments']):
                    model.addConstr(q_seg[g, t, n, s] <= seg_info['max_capacity'], name=f"SegCap_{g}_{t}_{n}_{s}")

    # ==========================================
    # 4. 目标函数与风险约束
    # ==========================================
    
    # 存储每个场景的总利润表达式
    profit_exprs = {s: 0 for s in scenarios}
    
    for s in scenarios:
        total_profit_s = 0
        for t in range(T):
            for g in unit_ids:
                p = unit_params[g]
                node_id = p['node_id']
                
                # 获取价格
                lambda_da = price_forecasts[node_id]['scenarios'][s][t]
                P_lt = lt_contracts[g]['price'][t]
                Q_lt = lt_contracts[g]['quantity'][t]
                
                # 1. 现货收入
                rev_da = lambda_da * q[g, t, s] * dt
                
                # 2. 中长期合约差价结算
                rev_lt = (P_lt - lambda_da) * Q_lt
                
                # 3. 发电成本
                # 变动成本 (分段)
                cost_var = gp.quicksum(
                    seg['marginal_cost'] * q_seg[g, t, n, s] 
                    for n, seg in enumerate(p['cost_segments'])
                ) * dt
                # 空载成本
                cost_nl = p['no_load_cost'] * u[g, t] * dt
                # 启动成本
                cost_su = p['startup_cost'] * y[g, t]
                
                total_cost = cost_var + cost_nl + cost_su
                
                # 累加利润
                total_profit_s += (rev_da + rev_lt - total_cost)
        
        profit_exprs[s] = total_profit_s
        
        # (9) CVaR 约束: eta_s >= zeta - Profit_s
        model.addConstr(eta[s] >= zeta - profit_exprs[s], name=f"CVaR_Con_{s}")
    
    # 构建目标函数
    # E[Profit]
    expected_profit = gp.quicksum(probs[s] * profit_exprs[s] for s in scenarios)
    
    # CVaR term: zeta - (1/(1-alpha)) * sum(pi_s * eta_s)
    cvar_term = zeta - (1 / (1 - alpha)) * gp.quicksum(probs[s] * eta[s] for s in scenarios)
    
    # Maximize (1-beta)*E[P] + beta*CVaR
    objective = (1 - beta) * expected_profit + beta * cvar_term
    
    model.setObjective(objective, GRB.MAXIMIZE)
    
    # ==========================================
    # 5. 求解与结果提取
    # ==========================================
    
    model.optimize()
    
    results = {}
    
    if model.status == GRB.OPTIMAL:
        # --- 1. 机组组合计划 (第一阶段) ---
        uc_plan = {}
        for g in unit_ids:
            uc_plan[g] = {
                'status': [int(round(u[g, t].X)) for t in range(T)],
                'startup': [int(round(y[g, t].X)) for t in range(T)],
                'shutdown': [int(round(z[g, t].X)) for t in range(T)]
            }
        
        # --- 2. 场景出力计划 (第二阶段) ---
        dispatch_plan = {}
        for g in unit_ids:
            g_out = {'output_mw': {}, 'segment_output_mw': {}}
            for s in scenarios:
                # 总出力序列
                g_out['output_mw'][s] = [q[g, t, s].X for t in range(T)]
                
                # 分段出力详情 [t][n]
                seg_out_list = []
                for t in range(T):
                    t_segs = []
                    for n in range(len(unit_params[g]['cost_segments'])):
                        t_segs.append(q_seg[g, t, n, s].X)
                    seg_out_list.append(t_segs)
                g_out['segment_output_mw'][s] = seg_out_list
            
            dispatch_plan[g] = g_out
            
        # --- 3. 经济与风险指标 ---
        # 计算具体数值
        exp_profit_val = expected_profit.getValue()
        zeta_val = zeta.X
        # CVaR = zeta - 1/(1-alpha) * E[eta]
        cvar_val = cvar_term.getValue()
        
        scenario_profits_val = {s: profit_exprs[s].getValue() for s in scenarios}
        
        fin_metrics = {
            'objective_value': model.ObjVal,
            'expected_profit': exp_profit_val,
            'VaR': zeta_val,
            'CVaR': cvar_val,
            'scenario_profits': scenario_profits_val
        }
        
        results = {
            'unit_commitment_plan': uc_plan,
            'scenario_dispatch_plan': dispatch_plan,
            'financial_metrics': fin_metrics
        }
        
    else:
        print("Optimization failed or infeasible.")
        results = {
            'status': 'Infeasible', 
            'unit_commitment_plan': {}, 
            'scenario_dispatch_plan': {}, 
            'financial_metrics': {}
        }
        
    return results

if __name__ == "__main__":
    boundary_conditions = {
        "T": 96,
        "dt": 0.25,
        "nodes": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "unit_parameters": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node_id": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"max_capacity": 150, "marginal_cost": 280},
                    {"max_capacity": 16.67, "marginal_cost": 300},
                    {"max_capacity": 16.67, "marginal_cost": 320},
                    {"max_capacity": 16.67, "marginal_cost": 340},
                    {"max_capacity": 16.67, "marginal_cost": 360},
                    {"max_capacity": 16.67, "marginal_cost": 380},
                    {"max_capacity": 16.67, "marginal_cost": 400},
                    {"max_capacity": 16.67, "marginal_cost": 420},
                    {"max_capacity": 16.67, "marginal_cost": 440},
                    {"max_capacity": 16.67, "marginal_cost": 460}
                ],
                "no_load_cost": 80,
                "startup_cost": 450000,
                "initial_status": 1,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 300,
                "ramp_up_rate": 70,
                "ramp_down_rate": 70
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node_id": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"max_capacity": 150, "marginal_cost": 230},
                    {"max_capacity": 33.33, "marginal_cost": 250},
                    {"max_capacity": 33.33, "marginal_cost": 270},
                    {"max_capacity": 33.33, "marginal_cost": 290},
                    {"max_capacity": 33.33, "marginal_cost": 310},
                    {"max_capacity": 33.33, "marginal_cost": 330},
                    {"max_capacity": 33.33, "marginal_cost": 350},
                    {"max_capacity": 33.33, "marginal_cost": 370},
                    {"max_capacity": 33.33, "marginal_cost": 390},
                    {"max_capacity": 33.33, "marginal_cost": 410}
                ],
                "no_load_cost": 100,
                "startup_cost": 600000,
                "initial_status": 1,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 600,
                "ramp_up_rate": 50,
                "ramp_down_rate": 50
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node_id": "5",
                "num_segments": 10,
                "cost_segments": [
                    {"max_capacity": 50, "marginal_cost": 550},
                    {"max_capacity": 5.56, "marginal_cost": 570},
                    {"max_capacity": 5.56, "marginal_cost": 590},
                    {"max_capacity": 5.56, "marginal_cost": 610},
                    {"max_capacity": 5.56, "marginal_cost": 630},
                    {"max_capacity": 5.56, "marginal_cost": 650},
                    {"max_capacity": 5.56, "marginal_cost": 670},
                    {"max_capacity": 5.56, "marginal_cost": 690},
                    {"max_capacity": 5.56, "marginal_cost": 710},
                    {"max_capacity": 5.56, "marginal_cost": 730}
                ],
                "no_load_cost": 50,
                "startup_cost": 50000,
                "initial_status": 1,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 100,
                "ramp_up_rate": 100,
                "ramp_down_rate": 100
            }
        },
        "price_forecasts": {
            "4": {
                "scenarios": {
                    "p25": [293.11, 285.14, 269.31, 241.72, 233.01, 224.89, 197.03, 204.38, 192.91, 186.08, 172.06, 171.28, 161.13, 151.03, 164.12, 158.46, 150.43, 158.12, 154.82, 154.59, 174.59, 190.64, 210.57, 226.70, 266.68, 309.93, 358.00, 406.39, 457.39, 529.16, 583.82, 641.34, 665.59, 707.85, 725.54, 722.59, 740.41, 741.75, 747.39, 743.55, 755.81, 746.36, 730.61, 660.62, 634.13, 573.10, 540.67, 548.20, 578.71, 627.08, 662.94, 655.87, 657.97, 648.54, 665.41, 647.89, 652.71, 666.72, 663.51, 649.66, 682.13, 670.56, 701.45, 713.29, 729.87, 721.03, 725.74, 683.88, 678.41, 679.55, 704.23, 700.15, 688.44, 692.15, 679.74, 684.87, 666.54, 646.56, 652.75, 626.05, 632.87, 615.27, 616.13, 601.56, 596.14, 571.27, 552.38, 532.41, 541.54, 499.07, 473.18, 444.23, 397.45, 362.72, 345.66, 308.90],
                    "p50": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                    "p75": [389.36, 385.99, 368.53, 339.24, 326.48, 320.55, 289.45, 305.87, 274.19, 277.13, 262.50, 256.58, 259.33, 249.27, 259.21, 254.33, 241.68, 253.46, 253.02, 260.95, 263.68, 282.16, 310.32, 314.97, 360.36, 387.25, 452.13, 495.48, 557.28, 618.97, 673.46, 733.03, 759.77, 811.47, 818.13, 825.59, 837.28, 824.30, 847.87, 841.68, 841.68, 838.12, 823.24, 759.94, 719.50, 675.13, 635.21, 631.64, 674.02, 709.72, 746.95, 742.73, 743.70, 735.99, 751.55, 743.77, 745.34, 749.31, 742.03, 742.80, 768.57, 767.57, 796.20, 798.56, 815.58, 814.50, 819.58, 772.69, 773.75, 779.90, 797.85, 796.71, 774.10, 780.67, 764.38, 765.13, 751.01, 741.31, 749.98, 709.20, 711.09, 707.63, 712.93, 692.08, 686.97, 654.21, 647.52, 634.10, 634.19, 594.20, 553.93, 534.82, 494.78, 459.37, 428.30, 402.46]
                }
            },
            "5": {
                "scenarios": {
                    "p25": [277.19, 265.32, 256.77, 221.19, 217.73, 205.77, 168.32, 185.43, 165.60, 148.79, 154.94, 142.27, 133.71, 130.77, 130.92, 124.21, 122.66, 129.61, 135.59, 134.97, 140.47, 164.04, 180.13, 194.71, 241.85, 262.65, 334.38, 372.42, 436.43, 503.60, 567.09, 608.14, 641.45, 691.05, 694.44, 693.61, 713.88, 708.38, 726.24, 715.15, 728.88, 725.05, 696.65, 644.34, 604.35, 551.53, 513.00, 519.95, 560.08, 601.61, 636.36, 622.15, 623.49, 608.46, 621.54, 622.51, 624.84, 640.09, 618.82, 652.02, 638.73, 669.50, 690.74, 706.16, 645.27, 661.96, 662.76, 668.42, 670.85, 670.65, 670.50, 654.09, 658.30, 646.27, 639.72, 647.97, 624.82, 631.32, 600.96, 600.89, 587.69, 590.82, 572.54, 573.55, 542.28, 521.85, 514.71, 486.93, 453.67, 419.24, 419.82, 375.98, 338.98, 322.73, 289.09, 284.29],
                    "p50": [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77],
                    "p75": [439.15, 426.28, 409.73, 393.15, 375.69, 363.73, 334.28, 339.39, 317.56, 307.75, 309.90, 294.23, 287.67, 284.71, 295.88, 287.17, 289.62, 285.57, 288.55, 289.93, 299.43, 326.00, 337.09, 352.67, 406.81, 425.61, 494.34, 532.38, 601.39, 653.56, 710.05, 771.10, 799.41, 850.01, 853.40, 852.57, 877.84, 868.34, 891.20, 870.11, 895.84, 884.01, 859.61, 797.30, 762.31, 706.49, 668.96, 668.91, 719.04, 758.57, 784.32, 782.11, 786.45, 780.42, 785.50, 780.47, 785.80, 792.05, 783.78, 808.98, 796.69, 840.46, 840.70, 867.12, 812.23, 819.92, 799.72, 832.38, 829.81, 821.61, 820.46, 809.05, 810.26, 797.23, 794.68, 805.93, 773.78, 790.28, 758.40, 757.33, 748.13, 754.26, 734.98, 723.99, 703.24, 673.81, 664.67, 637.89, 603.63, 575.20, 576.78, 530.94, 491.94, 472.69, 442.05, 448.25]
                }
            }
        },
        "scenarios": ["p25", "p50", "p75"],
        "scenario_probabilities": {
            "p25": 0.25,
            "p50": 0.50,
            "p75": 0.25,
        },
        "risk_params": {
            "beta": 0.9,
            "alpha": 0.95,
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