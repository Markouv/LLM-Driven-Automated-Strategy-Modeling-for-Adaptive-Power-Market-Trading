import gurobipy as gp
from gurobipy import GRB
def solve_generator_bidding_strategy(boundary_conditions):
    # 1. 数据预处理
    # ==============================================================================
    # 集合
    T = boundary_conditions['T']
    G = boundary_conditions['own_gen_units']
    T_set = range(T) # 时段集合 {0, 1, ..., 95}

    # 参数
    dt = boundary_conditions['dt']
    gen_info = boundary_conditions['own_gen_info']
    price_forecast = boundary_conditions['price_forecast']
    Q_LT = boundary_conditions['Q_LT']
    P_LT = boundary_conditions['P_LT']

    # 预计算成本分段参数 C_seg, Q_seg_max
    C_seg = {}
    Q_seg_max = {}
    for g in G:
        num_segments = gen_info[g]['num_segments']
        for n in range(num_segments):
            segment_info = gen_info[g]['cost_segments'][n]
            C_seg[g, n] = segment_info['cost']
            Q_seg_max[g, n] = segment_info['power_upper_bound'] - segment_info['power_lower_bound']

    # 预计算 phi 参数
    phi = {}
    for g in G:
        node = gen_info[g]['node']
        lmp_da = price_forecast[node]
        num_segments = gen_info[g]['num_segments']
        for t in T_set:
            for n in range(num_segments):
                if lmp_da[t] >= C_seg[g, n]:
                    phi[g, t, n] = 1
                else:
                    phi[g, t, n] = 0

    # 创建模型
    model = gp.Model("GeneratorBiddingStrategy")

    # 2. 定义变量
    # ==============================================================================
    u = model.addVars(G, T_set, vtype=GRB.BINARY, name="u") # 开机状态
    y = model.addVars(G, T_set, vtype=GRB.BINARY, name="y") # 启动指示
    z = model.addVars(G, T_set, vtype=GRB.BINARY, name="z") # 停机指示
    q = model.addVars(G, T_set, vtype=GRB.CONTINUOUS, lb=0, name="q") # 总出力
    
    # 分段出力变量
    q_seg_keys = []
    for g in G:
        for t in T_set:
            for n in range(gen_info[g]['num_segments']):
                q_seg_keys.append((g, t, n))
    q_seg = model.addVars(q_seg_keys, vtype=GRB.CONTINUOUS, lb=0, name="q_seg")

    # 日前报价变量 (模型中实际为辅助变量，其值由约束确定)
    Q_da_bid = model.addVars(q_seg_keys, vtype=GRB.CONTINUOUS, lb=0, name="Q_da_bid")
    # P_da_bid, Q_da_clear, P_da_clear 在模型中由参数或其它变量表示，无需单独定义

    # 3. 定义约束
    # ==============================================================================
    for g in G:
        info = gen_info[g]
        num_segments = info['num_segments']
        
        # 初始状态
        u_prev = info['initial_status']
        q_prev = info['initial_status'] * info['eco_min'] # 假设初始出力为经济下限

        for t in T_set:
            # 3.1 机组运行逻辑约束
            # 启停状态关系
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_su_sd_{g}_{t}")
            # 启停互斥
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"logic_mutex_{g}_{t}")

            # 3.2 机组物理与动态约束
            # 出力上下限
            model.addConstr(q[g, t] >= info['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= info['max_power'] * u[g, t], name=f"max_power_{g}_{t}")
            
            # 爬坡/下坡
            model.addConstr(q[g, t] - q_prev <= info['up_slope'] * u_prev + info['max_power'] * y[g, t], name=f"ramp_up_{g}_{t}")
            model.addConstr(q_prev - q[g, t] <= info['down_slope'] * u[g, t] + info['max_power'] * z[g, t], name=f"ramp_down_{g}_{t}")

            # 3.3 出力分段与上限
            # 总出力与分段出力一致
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(num_segments)), name=f"power_balance_{g}_{t}")
            # 分段物理上限
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= Q_seg_max[g, n] * u[g, t], name=f"seg_max_{g}_{t}_{n}")

            # 3.4 日前报价与报量一致性
            # 报量与可用容量一致
            for n in range(num_segments):
                model.addConstr(Q_da_bid[g, t, n] <= Q_seg_max[g, n] * u[g, t], name=f"bid_qty_ub_{g}_{t}_{n}")
            model.addConstr(gp.quicksum(Q_da_bid[g, t, n] for n in range(num_segments)) == info['max_power'] * u[g, t], name=f"bid_qty_total_{g}_{t}")
            # 报价为成本基准 (P_g,t,n^DA,bid = C_g,n^seg) 是模型假设，不作为约束写入，在目标函数和phi参数中体现

            # 3.5 价格接受者清算映射
            # 分段可中标性
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= Q_da_bid[g, t, n], name=f"clear_le_bid_{g}_{t}_{n}")
                model.addConstr(q_seg[g, t, n] <= phi[g, t, n] * Q_seg_max[g, n], name=f"clear_by_phi_{g}_{t}_{n}")

            # 更新上一时段状态
            u_prev = u[g, t]
            q_prev = q[g, t]

        # 3.6 最小开停机时间约束
        # 最小开机时间
        for t in range(info['min_on_time'] - 1, T):
            # 考虑初始状态
            initial_on_periods = min(t + 1, info['initial_on_time']) if info['initial_status'] == 1 else 0
            if initial_on_periods > 0 and t < info['min_on_time'] - info['initial_on_time']:
                 model.addConstr(u[g, t] == 1, name=f"min_on_initial_{g}_{t}")
            else:
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - info['min_on_time'] + 1, t + 1)) >= info['min_on_time'] * y[g, t], name=f"min_on_{g}_{t}")

        # 最小停机时间
        for t in range(info['min_off_time'] - 1, T):
            # 考虑初始状态
            initial_off_periods = min(t + 1, info['initial_off_time']) if info['initial_status'] == 0 else 0
            if initial_off_periods > 0 and t < info['min_off_time'] - info['initial_off_time']:
                model.addConstr(u[g, t] == 0, name=f"min_off_initial_{g}_{t}")
            else:
                model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - info['min_off_time'] + 1, t + 1)) >= info['min_off_time'] * z[g, t], name=f"min_off_{g}_{t}")

    # 4. 定义目标函数
    # ==============================================================================
    # 中长期合约收益
    pi_lt = gp.quicksum((P_LT[g][t] - price_forecast[gen_info[g]['node']][t]) * Q_LT[g][t] for g in G for t in T_set)
    
    # 日前市场收益
    pi_da = gp.quicksum(price_forecast[gen_info[g]['node']][t] * q[g, t] * dt for g in G for t in T_set)
    
    # 发电成本
    cost_var = gp.quicksum(C_seg[g, n] * q_seg[g, t, n] * dt for g, t, n in q_seg_keys)
    cost_nl = gp.quicksum(gen_info[g]['no_load_cost'] * u[g, t] * dt for g in G for t in T_set)
    cost_su = gp.quicksum(gen_info[g]['startup_cost'] * y[g, t] for g in G for t in T_set)
    
    total_cost = cost_var + cost_nl + cost_su
    
    # 总利润
    total_profit_expr = pi_lt + pi_da - total_cost
    model.setObjective(total_profit_expr, GRB.MAXIMIZE)

    # 5. 求解
    # ==============================================================================
    model.optimize()

    # 6. 结果输出
    # ==============================================================================
    if model.status == GRB.OPTIMAL:
        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'own_gen_units': G,
            'total_profit': model.ObjVal,
            'gen_revenue': {},
            'gen_cost': {},
            'gen_profit': {},
            'gen_output': {},
            'gen_status': {}
        }
        
        for g in G:
            node = gen_info[g]['node']
            lmp_da = price_forecast[node]
            
            gen_output_list = [q[g, t].X for t in T_set]
            gen_status_list = [int(round(u[g, t].X)) for t in T_set]
            
            # 计算单机组的各项指标
            revenue_lt_g = sum((P_LT[g][t] - lmp_da[t]) * Q_LT[g][t] for t in T_set)
            revenue_da_g = sum(lmp_da[t] * q[g, t].X * dt for t in T_set)
            
            cost_var_g = sum(C_seg[g, n] * q_seg[g, t, n].X * dt for t in T_set for n in range(gen_info[g]['num_segments']))
            cost_nl_g = sum(gen_info[g]['no_load_cost'] * u[g, t].X * dt for t in T_set)
            cost_su_g = sum(gen_info[g]['startup_cost'] * y[g, t].X for t in T_set)
            
            total_revenue_g = revenue_lt_g + revenue_da_g
            total_cost_g = cost_var_g + cost_nl_g + cost_su_g
            
            results['gen_revenue'][g] = total_revenue_g
            results['gen_cost'][g] = total_cost_g
            results['gen_profit'][g] = total_revenue_g - total_cost_g
            results['gen_output'][g] = gen_output_list
            results['gen_status'][g] = gen_status_list
            
        return results
    else:
        print("模型求解失败，状态码: ", model.status)
        # 在求解失败时，可以考虑将模型写入文件以便调试
        # model.write("failed_model.lp")
        return None


if __name__ == "__main__":
    import json
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/data_type1.json", "r") as f:
        data = json.load(f)
    results = solve_generator_bidding_strategy(data)
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type1.json", "w") as f:
        json.dump(results, f, indent=4)