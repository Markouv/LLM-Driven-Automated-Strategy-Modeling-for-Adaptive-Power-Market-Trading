好的，作为电力市场和数学优化专家，我将为您编写该自调度优化模型的Python代码。

以下是基于您提供的数学模型和代码结构的完整Python实现。代码使用了`gurobipy`库来构建和求解这个混合整数线性规划（MILP）问题。

```python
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
                - 'initial_power' (float): 初始出力
                - 'initial_on_time' (int): 初始连续开机时段数
                - 'initial_off_time' (int): 初始连续停机时段数
                - 'min_on_time' (int): 最小开机时段数
                - 'min_off_time' (int): 最小停机时段数
                - 'eco_min' (float): 经济出力下限
                - 'max_power' (float): 最大技术出力
                - 'up_slope' (float): 向上爬坡速率限制
                - 'down_slope' (float): 向下爬坡速率限制
            - 'price_forecast' (dict[str, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price_forecast' (dict[int, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表(与边界条件中的price_forecast一致)
            - 'own_gen_units' (list[str]): 我方机组编号集合(与边界条件中的own_gen_units一致)
            - 'total_profit' (float): 企业总利润
            - 'gen_revenue' (dict[str, float]): 机组发电收益, key为我方机组编号，value为机组发电收益
            - 'gen_cost' (dict[str, float]): 机组发电成本, key为我方机组编号，value为机组发电成本
            - 'gen_profit' (dict[str, float]): 机组发电利润, key为我方机组编号，value为机组发电利润
            - 'gen_output' (dict[str, list[float]]): 机组分时出力, key为我方机组编号，value为机组分时出力列表
            - 'gen_status' (dict[str, list[int]]): 机组分时状态, key为我方机组编号，value为机组分时状态列表
    """
    
    # --- 1. 数据预处理 ---
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    GEN_UNITS = boundary_conditions['own_gen_units']
    GEN_INFO = boundary_conditions['own_gen_info']
    PRICE_FORECAST = boundary_conditions['price_forecast']
    Q_LT = boundary_conditions['Q_LT']
    P_LT = boundary_conditions['P_LT']

    # 创建模型
    model = gp.Model("Generator_Self_Scheduling")

    # --- 2. 定义变量 ---
    u = model.addVars(GEN_UNITS, range(1, T + 1), vtype=GRB.BINARY, name="u") # 机组运行状态
    y = model.addVars(GEN_UNITS, range(1, T + 1), vtype=GRB.BINARY, name="y") # 机组启动决策
    z = model.addVars(GEN_UNITS, range(1, T + 1), vtype=GRB.BINARY, name="z") # 机组停机决策
    q = model.addVars(GEN_UNITS, range(1, T + 1), vtype=GRB.CONTINUOUS, name="q") # 机组总出力
    
    # 分段出力变量
    q_seg = {}
    for g in GEN_UNITS:
        num_segments = GEN_INFO[g]['num_segments']
        q_seg[g] = model.addVars(range(1, T + 1), range(1, num_segments + 1), vtype=GRB.CONTINUOUS, name=f"q_seg_{g}")

    # --- 3. 定义约束 ---
    for g in GEN_UNITS:
        info = GEN_INFO[g]
        # 初始条件
        u_0 = info['initial_status']
        q_0 = info['initial_power']
        T_on_0 = info['initial_on_time']
        T_off_0 = info['initial_off_time']
        
        # 最小开停机时间初始约束
        # 如果机组初始是开机状态，则在开始的一段时间内不能停机
        if u_0 == 1 and T_on_0 < info['min_on_time']:
            for t in range(1, info['min_on_time'] - T_on_0 + 1):
                model.addConstr(u[g, t] == 1, name=f"InitialOnTime_{g}_{t}")
        # 如果机组初始是停机状态，则在开始的一段时间内不能开机
        elif u_0 == 0 and T_off_0 < info['min_off_time']:
            for t in range(1, info['min_off_time'] - T_off_0 + 1):
                model.addConstr(u[g, t] == 0, name=f"InitialOffTime_{g}_{t}")

        for t in range(1, T + 1):
            # 3.1 机组运行逻辑约束
            # 启停状态关系
            u_prev = u[g, t-1] if t > 1 else u_0
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"StateLogic_{g}_{t}")
            
            # 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"Mutex_{g}_{t}")

            # 3.2 机组物理约束
            # 出力上下限约束
            model.addConstr(q[g, t] >= info['eco_min'] * u[g, t], name=f"EcoMin_{g}_{t}")
            model.addConstr(q[g, t] <= info['max_power'] * u[g, t], name=f"MaxPower_{g}_{t}")

            # 爬坡滑坡约束
            q_prev = q[g, t-1] if t > 1 else q_0
            u_prev = u[g, t-1] if t > 1 else u_0
            model.addConstr(q[g, t] - q_prev <= info['up_slope'] * u_prev + info['max_power'] * y[g, t], name=f"RampUp_{g}_{t}")
            model.addConstr(q_prev - q[g, t] <= info['down_slope'] * u[g, t] + info['max_power'] * z[g, t], name=f"RampDown_{g}_{t}")

            # 最小开机时间约束
            if t >= info['min_on_time']:
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - info['min_on_time'] + 1, t + 1)) >= info['min_on_time'] * y[g, t], name=f"MinOnTime_{g}_{t}")

            # 最小停机时间约束
            if t >= info['min_off_time']:
                model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - info['min_off_time'] + 1, t + 1)) >= info['min_off_time'] * z[g, t], name=f"MinOffTime_{g}_{t}")

            # 3.3 出力与成本计算约束
            # 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g][t, n] for n in range(1, info['num_segments'] + 1)), name=f"TotalOutput_{g}_{t}")

            # 分段出力上限约束
            for n_idx, seg_info in enumerate(info['cost_segments']):
                n = n_idx + 1
                seg_max_power = seg_info['power_upper_bound'] - seg_info['power_lower_bound']
                model.addConstr(q_seg[g][t, n] >= 0, name=f"SegMin_{g}_{t}_{n}")
                model.addConstr(q_seg[g][t, n] <= seg_max_power, name=f"SegMax_{g}_{t}_{n}")

    # --- 4. 定义目标函数 ---
    # 日前市场收入
    pi_da = gp.quicksum(PRICE_FORECAST[GEN_INFO[g]['node']][t-1] * q[g, t] * dt 
                        for g in GEN_UNITS for t in range(1, T + 1))

    # 中长期合约差价结算收益 (这是一个常数项，但为了完整性包含在内)
    pi_lt = gp.quicksum((P_LT[g][t-1] - PRICE_FORECAST[GEN_INFO[g]['node']][t-1]) * Q_LT[g][t-1]
                       for g in GEN_UNITS for t in range(1, T + 1))

    # 总发电成本
    # 变动成本
    cost_var = gp.quicksum(GEN_INFO[g]['cost_segments'][n-1]['cost'] * q_seg[g][t, n] * dt
                           for g in GEN_UNITS for t in range(1, T + 1) for n in range(1, GEN_INFO[g]['num_segments'] + 1))
    # 空载成本
    cost_nl = gp.quicksum(GEN_INFO[g]['no_load_cost'] * u[g, t] * dt
                          for g in GEN_UNITS for t in range(1, T + 1))
    # 启动成本
    cost_su = gp.quicksum(GEN_INFO[g]['startup_cost'] * y[g, t]
                          for g in GEN_UNITS for t in range(1, T + 1))
    
    total_cost = cost_var + cost_nl + cost_su

    # 目标：最大化总利润
    model.setObjective(pi_da + pi_lt - total_cost, GRB.MAXIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果输出 ---
    if model.status == GRB.OPTIMAL:
        # 初始化结果字典
        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'own_gen_units': GEN_UNITS,
            'total_profit': model.ObjVal,
            'gen_revenue': {g: 0 for g in GEN_UNITS},
            'gen_cost': {g: 0 for g in GEN_UNITS},
            'gen_profit': {g: 0 for g in GEN_UNITS},
            'gen_output': {g: [0.0] * T for g in GEN_UNITS},
            'gen_status': {g: [0] * T for g in GEN_UNITS}
        }

        # 提取并计算每个机组的详细结果
        for g in GEN_UNITS:
            gen_da_revenue = 0
            gen_lt_settlement = 0
            gen_var_cost = 0
            gen_nl_cost = 0
            gen_su_cost = 0
            
            for t in range(1, T + 1):
                t_idx = t - 1
                # 提取决策变量的值
                q_val = q[g, t].X
                u_val = int(round(u[g, t].X))
                y_val = int(round(y[g, t].X))
                
                results['gen_output'][g][t_idx] = q_val
                results['gen_status'][g][t_idx] = u_val
                
                # 计算各项收入和成本
                gen_da_revenue += PRICE_FORECAST[GEN_INFO[g]['node']][t_idx] * q_val * dt
                gen_lt_settlement += (P_LT[g][t_idx] - PRICE_FORECAST[GEN_INFO[g]['node']][t_idx]) * Q_LT[g][t_idx]
                
                for n_idx, seg_info in enumerate(GEN_INFO[g]['cost_segments']):
                    n = n_idx + 1
                    gen_var_cost += seg_info['cost'] * q_seg[g][t, n].X * dt
                
                gen_nl_cost += GEN_INFO[g]['no_load_cost'] * u_val * dt
                gen_su_cost += GEN_INFO[g]['startup_cost'] * y_val

            # 填充结果字典
            # 注意：这里的“收益”定义为日前市场收入+中长期结算
            results['gen_revenue'][g] = gen_da_revenue + gen_lt_settlement
            results['gen_cost'][g] = gen_var_cost + gen_nl_cost + gen_su_cost
            results['gen_profit'][g] = results['gen_revenue'][g] - results['gen_cost'][g]
            
        return results
    else:
        print("模型求解失败，状态码:", model.status)
        # 在求解失败时，可以返回一个空字典或抛出异常
        return None

```
好的，作为电力市场和数学优化专家，我将为您编写该策略优化模型的Python代码。代码将严格遵循您提供的数学模型，并使用Gurobi求解器。

```python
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
            - 'price_forecast' (dict[str, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price_forecast' (dict[int, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表(与边界条件中的price_forecast一致)
            - 'own_gen_units' (list[str]): 我方机组编号集合(与边界条件中的own_gen_units一致)
            - 'total_profit' (float): 企业总利润
            - 'gen_revenue' (dict[str, float]): 机组发电收益, key为我方机组编号，value为机组发电收益
            - 'gen_cost' (dict[str, float]): 机组发电成本, key为我方机组编号，value为机组发电成本
            - 'gen_profit' (dict[str, float]): 机组发电利润, key为我方机组编号，value为机组发电利润
            - 'gen_output' (dict[str, list[float]]): 机组分时出力, key为我方机组编号，value为机组分时出力列表
            - 'gen_status' (dict[str, list[int]]): 机组分时状态, key为我方机组编号，value为机组分时状态列表
    """
    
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

```
