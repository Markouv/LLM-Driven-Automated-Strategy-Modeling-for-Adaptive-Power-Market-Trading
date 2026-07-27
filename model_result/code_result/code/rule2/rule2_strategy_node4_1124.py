import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    # 1. 数据预处理
    # =================
    # 集合与下标
    G = boundary_conditions['own_gen_units']
    T = boundary_conditions['T']
    T_set = range(1, T + 1)
    S = boundary_conditions['S']
    
    # 已知参数
    dt = boundary_conditions['dt']
    pi_s = boundary_conditions['pi_s']
    beta = boundary_conditions['beta']
    lambda_ = boundary_conditions['lambda']
    
    # 构建参数字典
    gen_info = boundary_conditions['own_gen_info']
    P_LT = {(g, t): boundary_conditions['P_LT'][g][t-1] for g in G for t in T_set}
    Q_LT = {(g, t): boundary_conditions['Q_LT'][g][t-1] for g in G for t in T_set}
    
    # 构建场景电价预测 P_DA_hat[g, t, s]
    # 假设场景 's1', 's2', 's3' 分别对应 'p25', 'p50', 'p75'
    price_map = {s: p for s, p in zip(sorted(S), ['p25', 'p50', 'p75'])}
    P_DA_hat = {}
    for g in G:
        node = gen_info[g]['node']
        for t in T_set:
            for s in S:
                percentile = price_map[s]
                P_DA_hat[g, t, s] = boundary_conditions['price_forecast'][node][percentile][t-1]

    # 构建分段成本和容量参数
    C_seg, Q_seg_max = {}, {}
    N_g = {}
    for g in G:
        N_g[g] = range(1, gen_info[g]['num_segments'] + 1)
        for i, seg in enumerate(gen_info[g]['cost_segments']):
            n = i + 1
            C_seg[g, n] = seg['cost']
            Q_seg_max[g, n] = seg['power_upper_bound'] - seg['power_lower_bound']

    # 2. 定义模型
    # =================
    model = gp.Model("Generator_Bidding_Strategy_CVaR")

    # 3. 定义变量
    # =================
    # 日前决策变量 (第一阶段)
    u = model.addVars(G, T_set, vtype=GRB.BINARY, name="u") # 机组运行状态
    y = model.addVars(G, T_set, vtype=GRB.BINARY, name="y") # 机组启动决策
    z = model.addVars(G, T_set, vtype=GRB.BINARY, name="z") # 机组停机决策

    # 场景相关变量 (第二阶段)
    q = model.addVars(G, T_set, S, vtype=GRB.CONTINUOUS, name="q") # 计划总出力
    q_seg = model.addVars([(g, t, n, s) for g in G for t in T_set for n in N_g[g] for s in S], vtype=GRB.CONTINUOUS, name="q_seg") # 分段出力

    # CVaR 相关变量
    eta = model.addVar(lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="eta") # VaR
    zeta = model.addVars(S, vtype=GRB.CONTINUOUS, name="zeta") # 辅助变量
    Pi = model.addVars(S, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="Pi_s") # 场景利润

    # 4. 定义约束
    # =================
    # 4.1 机组运行逻辑约束 (日前决策)
    for g in G:
        for t in T_set:
            # 1. 启停状态关系
            u_prev = gen_info[g]['initial_status'] if t == 1 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            
            # 2. 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

        # 3. 最小开机时间约束
        T_on_min = gen_info[g]['min_on_time']
        for t in range(T_on_min, T + 1):
            model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min + 1, t + 1)) >= T_on_min * y[g, t], name=f"min_on_{g}_{t}")
        # 初始状态对最小开机时间的约束
        initial_on_time = gen_info[g]['initial_on_time']
        initial_status = gen_info[g]['initial_status']
        if initial_status > 0 and initial_on_time < T_on_min:
            for t in range(1, T_on_min - initial_on_time + 1):
                model.addConstr(u[g, t] == 1, name=f"initial_min_on_{g}_{t}")

        # 4. 最小停机时间约束
        T_off_min = gen_info[g]['min_off_time']
        for t in range(T_off_min, T + 1):
            model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min + 1, t + 1)) >= T_off_min * z[g, t], name=f"min_off_{g}_{t}")
        # 初始状态对最小停机时间的约束
        initial_off_time = gen_info[g]['initial_off_time']
        if initial_status == 0 and initial_off_time < T_off_min:
            for t in range(1, T_off_min - initial_off_time + 1):
                model.addConstr(u[g, t] == 0, name=f"initial_min_off_{g}_{t}")

    # 4.2 机组物理与市场出清约束 (场景相关)
    for s in S:
        for g in G:
            for t in T_set:
                # 5. 出力上下限约束
                model.addConstr(q[g, t, s] >= gen_info[g]['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}_{s}")
                model.addConstr(q[g, t, s] <= gen_info[g]['max_power'] * u[g, t], name=f"max_power_{g}_{t}_{s}")

                # 6. 爬坡滑坡约束
                q_prev = 0 # 假设初始出力为0，因为初始状态不影响第一个时段的爬坡
                u_prev = gen_info[g]['initial_status'] if t == 1 else u[g, t-1]
                if t > 1:
                    q_prev = q[g, t-1, s]
                
                model.addConstr(q[g, t, s] - q_prev <= gen_info[g]['up_slope'] * u_prev + gen_info[g]['max_power'] * y[g, t], name=f"ramp_up_{g}_{t}_{s}")
                model.addConstr(q_prev - q[g, t, s] <= gen_info[g]['down_slope'] * u[g, t] + gen_info[g]['max_power'] * z[g, t], name=f"ramp_down_{g}_{t}_{s}")

                # 7. 总出力与分段出力关系
                model.addConstr(q[g, t, s] == gp.quicksum(q_seg[g, t, n, s] for n in N_g[g]), name=f"total_q_{g}_{t}_{s}")

                # 8. 分段出力上限约束
                for n in N_g[g]:
                    model.addConstr(q_seg[g, t, n, s] >= 0, name=f"seg_min_{g}_{t}_{n}_{s}")
                    model.addConstr(q_seg[g, t, n, s] <= Q_seg_max[g, n], name=f"seg_max_{g}_{t}_{n}_{s}")

                # 10. 经济调度原则 (成本报价)
                # 如果预测电价低于某段的边际成本，则该段出力为0
                for n in N_g[g]:
                    if P_DA_hat[g, t, s] < C_seg[g, n]:
                        model.addConstr(q_seg[g, t, n, s] == 0, name=f"eco_dispatch_{g}_{t}_{n}_{s}")

    # 4.3 CVaR计算约束
    for s in S:
        # 11. 场景利润定义
        # 收入项
        revenue_s = gp.quicksum(
            (P_DA_hat[g, t, s] - P_LT[g, t]) * Q_LT[g, t] + P_DA_hat[g, t, s] * q[g, t, s] * dt
            for g in G for t in T_set
        )
        # 成本项
        cost_s = gp.quicksum(
            (gp.quicksum(C_seg[g, n] * q_seg[g, t, n, s] for n in N_g[g]) * dt) + 
            (gen_info[g]['no_load_cost'] * u[g, t] * dt) + 
            (gen_info[g]['startup_cost'] * y[g, t])
            for g in G for t in T_set
        )
        model.addConstr(Pi[s] == revenue_s - cost_s, name=f"profit_def_{s}")

        # 12. CVaR辅助约束
        model.addConstr(eta - Pi[s] <= zeta[s], name=f"cvar_aux1_{s}")
        model.addConstr(zeta[s] >= 0, name=f"cvar_aux2_{s}")

    # 5. 定义目标函数
    # =================
    expected_profit = gp.quicksum(pi_s[s] * Pi[s] for s in S)
    cvar_term = eta - (1 / (1 - beta)) * gp.quicksum(pi_s[s] * zeta[s] for s in S)
    
    objective = lambda_ * expected_profit + (1 - lambda_) * cvar_term
    model.setObjective(objective, GRB.MAXIMIZE)

    # 6. 求解模型
    # =================
    model.optimize()

    # 7. 结果输出
    # =================
    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        # 提取日前决策结果
        gen_status_val = {g: [int(u[g, t].X) for t in T_set] for g in G}
        
        # 计算期望出力 (按概率加权)
        gen_output_val = {}
        for g in G:
            output_t = []
            for t in T_set:
                expected_q = sum(pi_s[s] * float(q[g, t, s].X) for s in S)
                output_t.append(float(expected_q))
            gen_output_val[g] = output_t
            
        # 计算各项期望收益与成本
        total_profit_val = float(expected_profit.getValue())
        total_profit_cvar_val = float(cvar_term.getValue())
        
        gen_revenue_val = {}
        gen_cost_val = {}
        gen_profit_val = {}

        for g in G:
            # 期望收入
            expected_revenue_g = sum(
                pi_s[s] * sum(
                    (P_DA_hat[g, t, s] - P_LT[g, t]) * Q_LT[g, t] + P_DA_hat[g, t, s] * float(q[g, t, s].X) * dt
                    for t in T_set
                ) for s in S
            )
            # 期望成本
            expected_cost_g = sum(
                pi_s[s] * sum(
                    sum(C_seg[g, n] * float(q_seg[g, t, n, s].X) for n in N_g[g]) * dt
                    for t in T_set
                ) for s in S
            ) + sum( # 固定成本不依赖场景
                (gen_info[g]['no_load_cost'] * float(u[g, t].X) * dt) + (gen_info[g]['startup_cost'] * float(y[g, t].X))
                for t in T_set
            )
            
            gen_revenue_val[g] = float(expected_revenue_g)
            gen_cost_val[g] = float(expected_cost_g)
            gen_profit_val[g] = float(expected_revenue_g - expected_cost_g)

        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'own_gen_units': G,
            'total_profit': total_profit_val,
            'total_profit_cvar': total_profit_cvar_val,
            'gen_revenue': gen_revenue_val,
            'gen_cost': gen_cost_val,
            'gen_profit': gen_profit_val,
            'gen_output': gen_output_val,
            'gen_status': gen_status_val,
        }
        return results
    else:
        print("模型求解失败，状态码:", model.status)
        # 在求解失败时返回一个空字典或None，以便调用者处理
        return None


if __name__ == "__main__":
    import json
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/data_type2.json", "r") as f:
        data = json.load(f)
    results = solve_generator_bidding_strategy(data)
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type2.json", "w") as f:
        json.dump(results, f, indent=4)