import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    根据给定的边界条件，求解发电机组在日前市场中的最优报价与启停策略。

    Args:
        boundary_conditions (dict): 包含所有模型所需参数的字典。
            - 'T' (int): 时段总数 (96)
            - 'dt' (float): 每个时段的小时数 (0.25)
            - 'NODES' (list[str]): 节点编号集合
            - 'FLOWS' (list[str]): 断面编号集合
            - 'time' (list[str]): 时间点集合
            - 'own_gen_units' (list[str]): 我方机组编号集合
            - 'own_gen_info' (dict[str, dict]): 我方机组信息, key为机组编号，value为机组信息
                - 'type' (str): 机组类型(coal/gas)
                - 'capacity' (int): 机组容量
                - 'node' (str): 机组所在节点
                - 'num_segments' (int): 机组边际成本分段数
                - 'cost_segments' (list[dict]): 机组边际成本分段
                    - 'power_lower_bound' (float): 边际成本功率下限
                    - 'power_upper_bound' (float): 边际成本功率上限
                    - 'cost' (float): 边际成本
                - 'no_load_cost' (float): 空载成本
                - 'startup_cost' (float): 启动成本
                - 'initial_status' (int): 初始状态(1为开机, 0为停机)
                - 'initial_on_time' (int): 初始连续开机时段数
                - 'initial_off_time' (int): 初始连续停机时段数
                - 'min_on_time' (int): 最小开机时段数
                - 'min_off_time' (int): 最小停机时段数
                - 'eco_min' (float): 经济出力下限
                - 'max_power' (float): 最大技术出力
                - 'up_slope' (float): 向上爬坡速率限制
                - 'down_slope' (float): 向下爬坡速率限制
            - 'price_forecast' (dict[str, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表
            - 'flows_capacity' (dict[str, float]): 断面容量, key为断面编号，value为断面容量
            - 'flows_sensitivity' (dict[str, dict[str, float]]): 断面灵敏度, key为断面编号，value为节点灵敏度字典, key为节点编号，value为节点灵敏度
            - 'load_forecast' (dict[str, list[float]]): 负荷预测, key为节点编号，value为负荷预测列表
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price_forecast' (dict[str, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表(与边界条件中的price_forecast一致)
            - 'load_forecast' (dict[str, list[float]]): 负荷预测, key为节点编号，value为负荷预测列表(与边界条件中的load_forecast一致)
            - 'own_gen_units' (list[str]): 我方机组编号集合(与边界条件中的own_gen_units一致)
            - 'total_profit' (float): 企业总利润
            - 'gen_revenue' (dict[str, float]): 机组发电收益, key为我方机组编号，value为机组发电收益
            - 'gen_cost' (dict[str, float]): 机组发电成本, key为我方机组编号，value为机组发电成本
            - 'gen_profit' (dict[str, float]): 机组发电利润, key为我方机组编号，value为机组发电利润
            - 'gen_output' (dict[str, list[float]]): 机组分时出力, key为我方机组编号，value为机组分时出力列表
            - 'gen_status' (dict[str, list[int]]): 机组分时状态, key为我方机组编号，value为机组分时状态列表
    """
    
    # 1. 数据预处理
    # =================================================================================
    # 集合与下标
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    G = boundary_conditions['own_gen_units']
    J = boundary_conditions['NODES']
    L = boundary_conditions['FLOWS']
    
    # 参数
    gen_info = boundary_conditions['own_gen_info']
    lambda_DA = boundary_conditions['price_forecast']
    P_LT = boundary_conditions['P_LT']
    Q_LT = boundary_conditions['Q_LT']
    D = boundary_conditions['load_forecast']
    PTDF = boundary_conditions['flows_sensitivity']
    F_max = boundary_conditions['flows_capacity']

    # 建立机组到节点的映射
    gen_to_node = {g: gen_info[g]['node'] for g in G}
    
    # 建立节点到机组的映射
    node_to_gen = {j: [] for j in J}
    for g in G:
        node_to_gen[gen_to_node[g]].append(g)

    # 2. 定义模型
    # =================================================================================
    m = gp.Model("GeneratorBiddingStrategy")

    # 3. 定义变量
    # =================================================================================
    q = m.addVars(G, range(T), name="q")  # 机组总出力
    u = m.addVars(G, range(T), vtype=GRB.BINARY, name="u")  # 机组运行状态
    y = m.addVars(G, range(T), vtype=GRB.BINARY, name="y")  # 机组启动决策
    z = m.addVars(G, range(T), vtype=GRB.BINARY, name="z")  # 机组停机决策
    
    # 分段出力变量
    q_seg = {}
    for g in G:
        num_segments = gen_info[g]['num_segments']
        q_seg[g] = m.addVars(range(T), range(num_segments), name=f"q_seg_{g}")

    # 辅助变量
    p_net = m.addVars(J, range(T), lb=-GRB.INFINITY, name="p_net") # 节点净注入功率
    f = m.addVars(L, range(T), lb=-GRB.INFINITY, name="f") # 断面潮流

    # 4. 定义约束
    # =================================================================================
    for g in G:
        # 获取机组参数
        info = gen_info[g]
        Q_eco_min = info['eco_min']
        Q_max = info['max_power']
        R_up = info['up_slope']
        R_down = info['down_slope']
        T_on_min = info['min_on_time']
        T_off_min = info['min_off_time']
        U0 = info['initial_status']
        
        # 获取初始出力 (假设初始出力为经济下限或0)
        q0 = Q_eco_min if U0 == 1 else 0.0

        for t in range(T):
            # 约束1 & 2: 启停状态关系与互斥约束
            if t == 0:
                m.addConstr(u[g, t] - U0 == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            else:
                m.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            m.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

            # 约束3: 出力上下限约束
            m.addConstr(q[g, t] >= Q_eco_min * u[g, t], name=f"min_power_{g}_{t}")
            m.addConstr(q[g, t] <= Q_max * u[g, t], name=f"max_power_{g}_{t}")

            # 约束4: 爬坡滑坡约束
            q_prev = q[g, t-1] if t > 0 else q0
            u_prev = u[g, t-1] if t > 0 else U0
            m.addConstr(q[g, t] - q_prev <= R_up * u_prev + Q_max * y[g, t], name=f"ramp_up_{g}_{t}")
            m.addConstr(q_prev - q[g, t] <= R_down * u[g, t] + Q_max * z[g, t], name=f"ramp_down_{g}_{t}")

            # 约束6 & 7: 总出力与分段出力关系及分段出力上限
            num_segments = info['num_segments']
            m.addConstr(q[g, t] == gp.quicksum(q_seg[g][t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")
            for n in range(num_segments):
                Q_seg_max = info['cost_segments'][n]['power_upper_bound'] - info['cost_segments'][n]['power_lower_bound']
                m.addConstr(q_seg[g][t, n] >= 0, name=f"seg_min_{g}_{t}_{n}")
                m.addConstr(q_seg[g][t, n] <= Q_seg_max, name=f"seg_max_{g}_{t}_{n}")

        # 约束5: 最小开停机时间约束
        for t in range(T_on_min - 1, T):
            m.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min + 1, t + 1)) >= T_on_min * y[g, t], name=f"min_on_{g}_{t}")
        for t in range(T_off_min - 1, T):
            m.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min + 1, t + 1)) >= T_off_min * z[g, t], name=f"min_off_{g}_{t}")

    for t in range(T):
        # 约束8: 我方总功率平衡约束
        m.addConstr(gp.quicksum(q[g, t] for g in G) == gp.quicksum(D[j][t] for j in J), name=f"power_balance_upper_bound_{t}")
        # m.addConstr(gp.quicksum(q[g, t] for g in G) >= gp.quicksum(0.8 * D[j][t] for j in J), name=f"power_balance_lower_bound_{t}")

        # 约束9: 节点净注入功率计算
        for j in J:
            m.addConstr(p_net[j, t] == gp.quicksum(q[g, t] for g in node_to_gen[j]) - D[j][t], name=f"net_injection_{j}_{t}")

        # 约束10: 断面潮流约束
        for l in L:
            m.addConstr(f[l, t] == gp.quicksum(PTDF[l][j] * p_net[j, t] for j in J), name=f"flow_calc_{l}_{t}")
            m.addConstr(f[l, t] <= F_max[l], name=f"flow_max_{l}_{t}")
            m.addConstr(f[l, t] >= -F_max[l], name=f"flow_min_{l}_{t}")

    # 5. 定义目标函数
    # =================================================================================
    # 日前市场售电收入
    pi_da = gp.quicksum(lambda_DA[gen_to_node[g]][t] * q[g, t] * dt for g in G for t in range(T))
    
    # 中长期合约差价结算收益
    pi_lt = gp.quicksum((P_LT[g][t] - lambda_DA[gen_to_node[g]][t]) * Q_LT[g][t] for g in G for t in range(T))
    
    # 总发电成本
    cost_total = gp.quicksum(
        (gp.quicksum(gen_info[g]['cost_segments'][n]['cost'] * q_seg[g][t, n] for n in range(gen_info[g]['num_segments'])) * dt) + \
        (gen_info[g]['no_load_cost'] * u[g, t] * dt) + \
        (gen_info[g]['startup_cost'] * y[g, t])
        for g in G for t in range(T)
    )
    
    # 目标：最大化总利润
    m.setObjective(pi_da + pi_lt - cost_total, GRB.MAXIMIZE)

    # 6. 求解
    # =================================================================================
    m.optimize()

    # 7. 结果输出
    # =================================================================================
    if m.status == GRB.OPTIMAL or m.status == GRB.SUBOPTIMAL:
        # 初始化结果字典
        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'load_forecast': boundary_conditions['load_forecast'],
            'own_gen_units': G,
            'total_profit': m.objVal,
            'gen_revenue': {g: 0.0 for g in G},
            'gen_cost': {g: 0.0 for g in G},
            'gen_profit': {g: 0.0 for g in G},
            'gen_output': {g: [0.0] * T for g in G},
            'gen_status': {g: [0] * T for g in G}
        }

        # 提取并计算各项结果
        for g in G:
            gen_node = gen_to_node[g]
            info = gen_info[g]
            
            revenue_g = 0
            cost_g = 0
            
            for t in range(T):
                q_val = q[g, t].X
                u_val = u[g, t].X
                y_val = y[g, t].X
                
                results['gen_output'][g][t] = q_val
                results['gen_status'][g][t] = int(round(u_val))
                
                # 计算单台机组的日前市场收入
                revenue_g += lambda_DA[gen_node][t] * q_val * dt
                
                # 计算单台机组的成本
                cost_var_t = 0
                for n in range(info['num_segments']):
                    cost_var_t += info['cost_segments'][n]['cost'] * q_seg[g][t, n].X
                
                cost_g += (cost_var_t * dt) + (info['no_load_cost'] * u_val * dt) + (info['startup_cost'] * y_val)

            # 计算单台机组的中长期合约收益
            lt_profit_g = sum((P_LT[g][t] - lambda_DA[gen_node][t]) * Q_LT[g][t] for t in range(T))
            
            # 存储机组级别的收益、成本和利润
            results['gen_revenue'][g] = revenue_g + lt_profit_g
            results['gen_cost'][g] = cost_g
            results['gen_profit'][g] = results['gen_revenue'][g] - results['gen_cost'][g]
            
        return results
    else:
        print("优化求解失败，状态码: ", m.status)
        # 在求解失败时，可以根据需要返回None或一个表示失败的字典
        return None

if __name__ == "__main__":
    import json
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/data_type4.json", "r") as f:
        data = json.load(f)
    results = solve_generator_bidding_strategy(data)
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type4.json", "w") as f:
        json.dump(results, f, indent=4)