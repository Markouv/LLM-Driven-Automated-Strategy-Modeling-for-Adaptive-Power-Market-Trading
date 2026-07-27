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
            - 'a' (dict[str, list[float]]): 古诺模型中节点电价与发电出力关系的截距, key为节点编号，value为古诺模型中节点电价与发电出力关系的截距列表
            - 'b' (dict[str, list[float]]): 古诺模型中节点电价与发电出力关系的斜率, key为节点编号，value为古诺模型中节点电价与发电出力关系的斜率列表
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price' (dict[str, list[float]]): 节点电价预测, key为节点编号，value为由古诺模型计算得到的节点电价列表
            - 'own_gen_units' (list[str]): 我方机组编号集合(与边界条件中的own_gen_units一致)
            - 'total_profit' (float): 企业总利润
            - 'gen_revenue' (dict[str, float]): 机组发电收益, key为我方机组编号，value为机组发电收益
            - 'gen_cost' (dict[str, float]): 机组发电成本, key为我方机组编号，value为机组发电成本
            - 'gen_profit' (dict[str, float]): 机组发电利润, key为我方机组编号，value为机组发电利润
            - 'gen_output' (dict[str, list[float]]): 机组分时出力, key为我方机组编号，value为机组分时出力列表
            - 'gen_status' (dict[str, list[int]]): 机组分时状态, key为我方机组编号，value为机组分时状态列表
    """
    
    # 1. 数据预处理
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    NODES = boundary_conditions['NODES']
    GEN_UNITS = boundary_conditions['own_gen_units']
    GEN_INFO = boundary_conditions['own_gen_info']
    
    a = boundary_conditions['a']
    b = boundary_conditions['b']
    Q_LT = boundary_conditions['Q_LT']
    P_LT = boundary_conditions['P_LT']

    # 创建节点到机组的映射
    GENS_IN_NODE = {j: [] for j in NODES}
    for g in GEN_UNITS:
        node = GEN_INFO[g]['node']
        if node in GENS_IN_NODE:
            GENS_IN_NODE[node].append(g)

    # 创建模型
    model = gp.Model("GeneratorBiddingStrategy")

    # 2. 定义变量
    u = model.addVars(GEN_UNITS, range(T), vtype=GRB.BINARY, name="u") # 机组运行状态
    y = model.addVars(GEN_UNITS, range(T), vtype=GRB.BINARY, name="y") # 机组启动决策
    z = model.addVars(GEN_UNITS, range(T), vtype=GRB.BINARY, name="z") # 机组停机决策
    q = model.addVars(GEN_UNITS, range(T), vtype=GRB.CONTINUOUS, name="q") # 机组计划出力
    
    # 机组分段出力变量
    q_seg = {}
    for g in GEN_UNITS:
        num_segments = GEN_INFO[g]['num_segments']
        q_seg[g] = model.addVars(range(T), range(num_segments), vtype=GRB.CONTINUOUS, name=f"q_seg_{g}")

    # 辅助变量
    q_total_node = model.addVars(NODES, range(T), vtype=GRB.CONTINUOUS, name="q_total_node") # 节点总出力

    # 3. 定义约束
    # 3.1 机组运行逻辑约束
    for g in GEN_UNITS:
        for t in range(T):
            # 启停状态关系
            u_prev = GEN_INFO[g]['initial_status'] if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            # 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

    # 3.2 机组物理约束
    for g in GEN_UNITS:
        info = GEN_INFO[g]
        for t in range(T):
            # 出力上下限约束
            model.addConstr(q[g, t] >= info['eco_min'] * u[g, t], name=f"min_power_{g}_{t}")
            model.addConstr(q[g, t] <= info['max_power'] * u[g, t], name=f"max_power_{g}_{t}")

            # 爬坡滑坡约束
            q_prev = 0 # 假设初始出力为0，因为初始状态可能为停机
            u_prev = info['initial_status']
            if t > 0:
                q_prev = q[g, t-1]
                u_prev = u[g, t-1]
            
            model.addConstr(q[g, t] - q_prev <= info['up_slope'] * u_prev + info['max_power'] * y[g, t], name=f"ramp_up_{g}_{t}")
            model.addConstr(q_prev - q[g, t] <= info['down_slope'] * u[g, t] + info['max_power'] * z[g, t], name=f"ramp_down_{g}_{t}")

        # 最小开/停机时间约束
        T_on_min = info['min_on_time']
        T_off_min = info['min_off_time']
        
        # 考虑初始状态对最小开停机时间的约束
        initial_on_violation = max(0, T_on_min - info['initial_on_time'])
        if info['initial_status'] == 1 and initial_on_violation > 0:
            for t in range(min(initial_on_violation, T)):
                model.addConstr(u[g, t] == 1, name=f"initial_min_on_{g}_{t}")

        initial_off_violation = max(0, T_off_min - info['initial_off_time'])
        if info['initial_status'] == 0 and initial_off_violation > 0:
            for t in range(min(initial_off_violation, T)):
                model.addConstr(u[g, t] == 0, name=f"initial_min_off_{g}_{t}")

        for t in range(T):
            if t >= T_on_min - 1:
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min + 1, t + 1)) >= T_on_min * y[g, t], name=f"min_on_{g}_{t}")
            if t >= T_off_min - 1:
                model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min + 1, t + 1)) >= T_off_min * z[g, t], name=f"min_off_{g}_{t}")

    # 3.3 出力与成本计算约束
    for g in GEN_UNITS:
        info = GEN_INFO[g]
        for t in range(T):
            # 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g][t, n] for n in range(info['num_segments'])), name=f"seg_sum_{g}_{t}")
            # 分段出力上限约束
            for n in range(info['num_segments']):
                seg_info = info['cost_segments'][n]
                seg_max_power = seg_info['power_upper_bound'] - seg_info['power_lower_bound']
                model.addConstr(q_seg[g][t, n] >= 0, name=f"seg_lower_{g}_{t}_{n}")
                model.addConstr(q_seg[g][t, n] <= seg_max_power, name=f"seg_upper_{g}_{t}_{n}")

    # 3.4 市场价格与出清电量内生化约束
    for j in NODES:
        for t in range(T):
            # 节点总出力计算
            model.addConstr(q_total_node[j, t] == gp.quicksum(q[g, t] for g in GENS_IN_NODE[j]), name=f"node_total_q_{j}_{t}")
    
    # 4. 定义目标函数
    # 4.1 中长期合约差价结算收益 (Pi_LT)
    pi_lt = gp.quicksum(
        (P_LT[g][t] - (a[GEN_INFO[g]['node']][t] - b[GEN_INFO[g]['node']][t] * q_total_node[GEN_INFO[g]['node'], t])) * Q_LT[g][t]
        for g in GEN_UNITS for t in range(T)
    )

    # 4.2 日前全量结算收益 (Pi_DA)
    pi_da = gp.quicksum(
        (a[j][t] * q_total_node[j, t] - b[j][t] * q_total_node[j, t] * q_total_node[j, t]) * dt
        for j in NODES for t in range(T)
    )

    # 4.3 总发电成本 (C_total)
    c_total = gp.quicksum(
        (gp.quicksum(GEN_INFO[g]['cost_segments'][n]['cost'] * q_seg[g][t, n] for n in range(GEN_INFO[g]['num_segments'])) * dt) +
        (GEN_INFO[g]['no_load_cost'] * u[g, t] * dt) +
        (GEN_INFO[g]['startup_cost'] * y[g, t])
        for g in GEN_UNITS for t in range(T)
    )

    # 最终目标函数
    model.setObjective(pi_lt + pi_da - c_total, GRB.MAXIMIZE)

    # 5. 求解
    model.optimize()

    # 6. 结果输出
    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        results = {
            'time': boundary_conditions['time'],
            'price': {j: [0.0] * T for j in NODES},
            'own_gen_units': GEN_UNITS,
            'total_profit': model.ObjVal,
            'gen_revenue': {g: 0.0 for g in GEN_UNITS},
            'gen_cost': {g: 0.0 for g in GEN_UNITS},
            'gen_profit': {g: 0.0 for g in GEN_UNITS},
            'gen_output': {g: [0.0] * T for g in GEN_UNITS},
            'gen_status': {g: [0] * T for g in GEN_UNITS},
        }

        # 计算并填充结果
        q_total_node_val = model.getAttr('x', q_total_node)
        
        for j in NODES:
            for t in range(T):
                results['price'][j][t] = a[j][t] - b[j][t] * q_total_node_val[j, t]

        for g in GEN_UNITS:
            node = GEN_INFO[g]['node']
            gen_total_revenue = 0
            gen_total_cost = 0
            
            for t in range(T):
                q_val = q[g, t].X
                u_val = u[g, t].X
                y_val = y[g, t].X
                
                results['gen_output'][g][t] = q_val
                results['gen_status'][g][t] = int(round(u_val))

                # 计算该机组的收益
                # 中长期合约差价收益
                lt_revenue = (P_LT[g][t] - results['price'][node][t]) * Q_LT[g][t]
                # 日前市场收益 (该机组出力部分)
                da_revenue = results['price'][node][t] * q_val * dt
                gen_total_revenue += (lt_revenue + da_revenue)

                # 计算该机组的成本
                var_cost = sum(GEN_INFO[g]['cost_segments'][n]['cost'] * q_seg[g][t, n].X for n in range(GEN_INFO[g]['num_segments'])) * dt
                no_load_cost = GEN_INFO[g]['no_load_cost'] * u_val * dt
                startup_cost = GEN_INFO[g]['startup_cost'] * y_val
                gen_total_cost += (var_cost + no_load_cost + startup_cost)

            results['gen_revenue'][g] = gen_total_revenue
            results['gen_cost'][g] = gen_total_cost
            results['gen_profit'][g] = gen_total_revenue - gen_total_cost
            
        return results
    else:
        print("模型求解失败，状态码:", model.status)
        # 在求解失败时返回一个空结构或抛出异常
        return None

if __name__ == "__main__":
    import json
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/data_type3.json", "r") as f:
        data = json.load(f)
    results = solve_generator_bidding_strategy(data)
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type3.json", "w") as f:
        json.dump(results, f, indent=4)