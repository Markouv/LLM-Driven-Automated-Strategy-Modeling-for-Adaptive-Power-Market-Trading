好的，作为电力市场和数学优化问题的专家，我将根据您提供的数学模型和代码结构要求，编写相应的Python代码。

以下是使用Gurobi求解器实现的策略优化模型代码。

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
            - 'NODES' (list[int]): 节点编号集合
            - 'time' (list[str]): 时间点集合
            - 'own_gen_units' (list[str]): 我方机组编号集合
            - 'own_gen_info' (dict[str, dict]): 我方机组信息, key为机组编号，value为机组信息
                - 'type' (str): 机组类型(coal/gas)
                - 'capacity' (int): 机组容量
                - 'node' (int): 机组所在节点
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
            - 'price_forecast' (dict[int, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price_forecast' (dict[int, list[float]]): 节点电价预测, key为节点编号，value为节点边际电价预测列表(与边界条件中的price_forecast一致)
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
    GENS = boundary_conditions['own_gen_units']
    gen_info = boundary_conditions['own_gen_info']
    price_forecast = boundary_conditions['price_forecast']
    Q_LT = boundary_conditions['Q_LT']
    P_LT = boundary_conditions['P_LT']
    
    # 提取机组成本分段信息
    C_seg = {}
    Q_seg_max = {}
    for g in GENS:
        num_segments = gen_info[g]['num_segments']
        for n_idx, seg in enumerate(gen_info[g]['cost_segments']):
            n = n_idx + 1 # 数学模型中分段从1开始
            C_seg[g, n] = seg['cost']
            Q_seg_max[g, n] = seg['power_upper_bound'] - seg['power_lower_bound']

    # 创建Gurobi模型
    m = gp.Model("GeneratorBiddingStrategy")

    # 2. 定义变量
    # 集合
    time_periods = range(T)
    
    # 机组启停与出力变量
    u = m.addVars(GENS, time_periods, vtype=GRB.BINARY, name="u") # 开机状态
    y = m.addVars(GENS, time_periods, vtype=GRB.BINARY, name="y") # 启动动作
    z = m.addVars(GENS, time_periods, vtype=GRB.BINARY, name="z") # 停机动作
    q = m.addVars(GENS, time_periods, vtype=GRB.CONTINUOUS, lb=0, name="q") # 总出力
    
    # 分段出力变量
    q_seg = {}
    for g in GENS:
        num_segments = gen_info[g]['num_segments']
        for t in time_periods:
            for n in range(1, num_segments + 1):
                q_seg[g, t, n] = m.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"q_seg_{g}_{t}_{n}")

    # 日前申报变量
    Q_bid = {}
    P_bid = {}
    for g in GENS:
        num_segments = gen_info[g]['num_segments']
        for t in time_periods:
            for n in range(1, num_segments + 1):
                Q_bid[g, t, n] = m.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"Q_bid_{g}_{t}_{n}")
                P_bid[g, t, n] = m.addVar(vtype=GRB.CONTINUOUS, lb=-200, ub=1000, name=f"P_bid_{g}_{t}_{n}")

    # 出清结果变量
    delta = {}
    for g in GENS:
        num_segments = gen_info[g]['num_segments']
        for t in time_periods:
            for n in range(1, num_segments + 1):
                delta[g, t, n] = m.addVar(vtype=GRB.BINARY, name=f"delta_{g}_{t}_{n}")

    P_clear = m.addVars(GENS, time_periods, vtype=GRB.CONTINUOUS, name="P_clear")
    Q_clear = m.addVars(GENS, time_periods, vtype=GRB.CONTINUOUS, lb=0, name="Q_clear")

    # 3. 定义约束
    # 约束1 & 2: 启停状态关系与互斥
    for g in GENS:
        for t in time_periods:
            # t=0 (即模型中的t=1)
            if t == 0:
                u_prev = gen_info[g]['initial_status']
            else:
                u_prev = u[g, t-1]
            
            m.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            m.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

    # 约束3: 出力上下限
    for g in GENS:
        for t in time_periods:
            m.addConstr(q[g, t] >= gen_info[g]['eco_min'] * u[g, t], name=f"min_power_{g}_{t}")
            m.addConstr(q[g, t] <= gen_info[g]['max_power'] * u[g, t], name=f"max_power_{g}_{t}")

    # 约束4: 爬坡/滑坡
    for g in GENS:
        for t in time_periods:
            # t=0 (即模型中的t=1)
            if t == 0:
                # 初始出力需要作为边界条件，这里假设初始出力为0
                q_prev = 0 
                u_prev = gen_info[g]['initial_status']
            else:
                q_prev = q[g, t-1]
                u_prev = u[g, t-1]
            
            m.addConstr(q[g, t] - q_prev <= gen_info[g]['up_slope'] * u_prev + gen_info[g]['max_power'] * y[g, t], name=f"ramp_up_{g}_{t}")
            m.addConstr(q_prev - q[g, t] <= gen_info[g]['down_slope'] * u[g, t] + gen_info[g]['max_power'] * z[g, t], name=f"ramp_down_{g}_{t}")

    # 约束5 & 6: 最小开停机时间
    for g in GENS:
        T_on_min = gen_info[g]['min_on_time']
        T_off_min = gen_info[g]['min_off_time']
        
        # 处理初始状态对最小开停机时间的约束
        # 如果初始是开机，在接下来的 T_on_min - T_on_0 时间内不能停机
        if gen_info[g]['initial_status'] > 0:
            for t in range(min(T, T_on_min - gen_info[g]['initial_on_time'])):
                m.addConstr(u[g, t] == 1, name=f"initial_on_{g}_{t}")
        # 如果初始是停机，在接下来的 T_off_min - T_off_0 时间内不能开机
        else:
            for t in range(min(T, T_off_min - gen_info[g]['initial_off_time'])):
                m.addConstr(u[g, t] == 0, name=f"initial_off_{g}_{t}")

        for t in time_periods:
            if t >= T_on_min -1:
                m.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min + 1, t + 1)) >= T_on_min * y[g, t], name=f"min_on_{g}_{t}")
            if t >= T_off_min -1:
                m.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min + 1, t + 1)) >= T_off_min * z[g, t], name=f"min_off_{g}_{t}")

    # 约束7 & 8: 出力与分段成本结构
    for g in GENS:
        num_segments = gen_info[g]['num_segments']
        for t in time_periods:
            m.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(1, num_segments + 1)), name=f"total_q_seg_{g}_{t}")
            for n in range(1, num_segments + 1):
                m.addConstr(q_seg[g, t, n] <= Q_seg_max[g, n], name=f"q_seg_max_{g}_{t}_{n}")

    # 约束9-17: 日前市场申报与出清关系
    for g in GENS:
        num_segments = gen_info[g]['num_segments']
        node = gen_info[g]['node']
        for t in time_periods:
            # 约束9: 申报电量与开机容量一致性
            m.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(1, num_segments + 1)) == gen_info[g]['max_power'] * u[g, t], name=f"bid_capacity_{g}_{t}")
            
            # 约束10 & 11: 申报价格边界与单调性 (约束10已在变量定义中体现)
            for n in range(1, num_segments):
                m.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_price_monotonic_{g}_{t}_{n}")

            # 约束12: 成本曲线报价
            for n in range(1, num_segments + 1):
                m.addConstr(P_bid[g, t, n] == C_seg[g, n], name=f"mc_bidding_{g}_{t}_{n}")

            # 约束13: 外生化日前节点边际电价
            m.addConstr(P_clear[g, t] == price_forecast[node][t], name=f"price_exogenous_{g}_{t}")

            # 约束14: 被出清电量与申报策略的关联
            m.addConstr(Q_clear[g, t] == gp.quicksum(delta[g, t, n] * gp.quicksum(Q_bid[g, t, k] for k in range(1, n + 1)) for n in range(1, num_segments + 1)), name=f"q_clear_{g}_{t}")

            # 约束15: 外生出清价格位于所选被出清分段价格区间内
            # 使用大M法进行线性化
            M = boundary_conditions.get('M', 10000) # 如果未提供M，使用一个默认大数
            P_bid_0 = -200 # 定义P_g,t,0
            for n in range(1, num_segments + 1):
                P_bid_prev = P_bid[g, t, n-1] if n > 1 else P_bid_0
                # P_clear >= P_bid_prev if delta=1  => P_clear >= P_bid_prev - M*(1-delta)
                m.addConstr(P_clear[g, t] >= P_bid_prev - M * (1 - delta[g, t, n]), name=f"price_range_lower_{g}_{t}_{n}")
                # P_clear <= P_bid_n if delta=1 => P_clear <= P_bid_n + M*(1-delta)
                m.addConstr(P_clear[g, t] <= P_bid[g, t, n] + M * (1 - delta[g, t, n]), name=f"price_range_upper_{g}_{t}_{n}")

            # 约束16: 分段选择唯一性
            m.addConstr(gp.quicksum(delta[g, t, n] for n in range(1, num_segments + 1)) == 1, name=f"delta_unique_{g}_{t}")

            # 约束17: 物理出力与被出清电量对齐
            m.addConstr(q[g, t] == Q_clear[g, t], name=f"q_align_q_clear_{g}_{t}")

    # 4. 定义目标函数
    # 中长期合约收益
    pi_lt = gp.quicksum((P_LT[g][t] - P_clear[g, t]) * Q_LT[g][t] for g in GENS for t in time_periods)
    
    # 日前市场收入
    pi_da = gp.quicksum(P_clear[g, t] * Q_clear[g, t] * dt for g in GENS for t in time_periods)
    
    # 总发电成本
    cost_total = gp.quicksum(
        (gp.quicksum(C_seg[g, n] * q_seg[g, t, n] for n in range(1, gen_info[g]['num_segments'] + 1)) * dt) +
        (gen_info[g]['no_load_cost'] * u[g, t] * dt) +
        (gen_info[g]['startup_cost'] * y[g, t])
        for g in GENS for t in time_periods
    )
    
    # 总利润
    total_profit_expr = pi_lt + pi_da - cost_total
    m.setObjective(total_profit_expr, GRB.MAXIMIZE)

    # 5. 求解
    m.optimize()

    # 6. 结果输出
    if m.status == GRB.OPTIMAL or m.status == GRB.SUBOPTIMAL:
        # 计算各项结果
        total_profit = m.objVal
        gen_revenue = {}
        gen_cost = {}
        gen_profit = {}
        gen_output = {}
        gen_status = {}

        for g in GENS:
            num_segments = gen_info[g]['num_segments']
            
            # 计算单机组收入
            revenue_lt_g = sum((P_LT[g][t] - P_clear[g, t].X) * Q_LT[g][t] for t in time_periods)
            revenue_da_g = sum(P_clear[g, t].X * Q_clear[g, t].X * dt for t in time_periods)
            gen_revenue[g] = revenue_lt_g + revenue_da_g
            
            # 计算单机组成本
            cost_var_g = sum(sum(C_seg[g, n] * q_seg[g, t, n].X for n in range(1, num_segments + 1)) * dt for t in time_periods)
            cost_nl_g = sum(gen_info[g]['no_load_cost'] * u[g, t].X * dt for t in time_periods)
            cost_su_g = sum(gen_info[g]['startup_cost'] * y[g, t].X for t in time_periods)
            gen_cost[g] = cost_var_g + cost_nl_g + cost_su_g
            
            # 计算单机组利润
            gen_profit[g] = gen_revenue[g] - gen_cost[g]
            
            # 提取分时出力和状态
            gen_output[g] = [q[g, t].X for t in time_periods]
            gen_status[g] = [int(round(u[g, t].X)) for t in time_periods]

        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'total_profit': total_profit,
            'gen_revenue': gen_revenue,
            'gen_cost': gen_cost,
            'gen_profit': gen_profit,
            'gen_output': gen_output,
            'gen_status': gen_status
        }
        return results
    else:
        print("模型求解失败，状态码:", m.status)
        return None

```
好的，作为电力市场和数学优化问题的专家，我将根据您提供的数学模型和代码结构要求，编写相应的Python代码。

以下是使用Gurobi求解该发电公司日前市场报价策略优化模型的Python代码。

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
    
    # ### 1. 数据预处理 ###
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    GEN_UNITS = boundary_conditions['own_gen_units']
    GEN_INFO = boundary_conditions['own_gen_info']
    
    # 集合
    T_set = range(T)
    G_set = GEN_UNITS
    
    # 参数映射
    P_da_forecast = {g: boundary_conditions['price_forecast'][GEN_INFO[g]['node']] for g in G_set}
    P_lt = boundary_conditions['P_LT']
    Q_lt = boundary_conditions['Q_LT']
    P_rt = boundary_conditions['P_dev'] # 实时市场价格 P_rt 对应 P_dev
    
    C_seg = {g: [seg['cost'] for seg in GEN_INFO[g]['cost_segments']] for g in G_set}
    Q_seg_max = {g: [seg['power_upper_bound'] - seg['power_lower_bound'] for seg in GEN_INFO[g]['cost_segments']] for g in G_set}
    C_nl = {g: GEN_INFO[g]['no_load_cost'] for g in G_set}
    C_su = {g: GEN_INFO[g]['startup_cost'] for g in G_set}
    Q_eco_min = {g: GEN_INFO[g]['eco_min'] for g in G_set}
    Q_max = {g: GEN_INFO[g]['max_power'] for g in G_set}
    R_up = {g: GEN_INFO[g]['up_slope'] for g in G_set}
    R_down = {g: GEN_INFO[g]['down_slope'] for g in G_set}
    T_on_min = {g: GEN_INFO[g]['min_on_time'] for g in G_set}
    T_off_min = {g: GEN_INFO[g]['min_off_time'] for g in G_set}
    U0 = {g: GEN_INFO[g]['initial_status'] for g in G_set}
    T0_on = {g: GEN_INFO[g]['initial_on_time'] for g in G_set}
    T0_off = {g: GEN_INFO[g]['initial_off_time'] for g in G_set}
    
    # 创建模型
    model = gp.Model("GeneratorBiddingStrategy")

    # ### 2. 定义变量 ###
    # 决策变量
    Q_da_bid = {}
    P_da_bid = {}
    u = {}
    y = {}
    z = {}
    q = {}
    q_seg = {}
    delta = {}

    for g in G_set:
        num_segments = GEN_INFO[g]['num_segments']
        N_g_set = range(num_segments)
        for t in T_set:
            q[g, t] = model.addVar(vtype=GRB.CONTINUOUS, name=f"q_{g}_{t}")
            u[g, t] = model.addVar(vtype=GRB.BINARY, name=f"u_{g}_{t}")
            y[g, t] = model.addVar(vtype=GRB.BINARY, name=f"y_{g}_{t}")
            z[g, t] = model.addVar(vtype=GRB.BINARY, name=f"z_{g}_{t}")
            for n in N_g_set:
                Q_da_bid[g, t, n] = model.addVar(vtype=GRB.CONTINUOUS, name=f"Q_da_bid_{g}_{t}_{n}")
                P_da_bid[g, t, n] = model.addVar(vtype=GRB.CONTINUOUS, lb=-200, ub=1000, name=f"P_da_bid_{g}_{t}_{n}")
                q_seg[g, t, n] = model.addVar(vtype=GRB.CONTINUOUS, name=f"q_seg_{g}_{t}_{n}")
                delta[g, t, n] = model.addVar(vtype=GRB.BINARY, name=f"delta_{g}_{t}_{n}")

    # 中间变量 (用 Gurobi 的表达式表示，无需显式定义为变量)
    # Q_da_clear, Q_rt

    # ### 3. 定义约束 ###
    for g in G_set:
        num_segments = GEN_INFO[g]['num_segments']
        N_g_set = range(num_segments)
        
        # 初始状态处理
        q_prev = Q_eco_min[g] * U0[g] # 假设初始出力为经济下限
        u_prev = U0[g]

        for t in T_set:
            # 1. 启停状态关系
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"status_logic_{g}_{t}")
            
            # 2. 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"su_sd_exclusive_{g}_{t}")
            
            # 3. 出力上下限约束
            model.addConstr(q[g, t] >= Q_eco_min[g] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= Q_max[g] * u[g, t], name=f"max_power_{g}_{t}")
            
            # 4. 爬坡滑坡约束
            model.addConstr(q[g, t] - q_prev <= R_up[g] * u_prev + Q_max[g] * y[g, t], name=f"ramp_up_{g}_{t}")
            model.addConstr(q_prev - q[g, t] <= R_down[g] * u[g, t] + Q_max[g] * z[g, t], name=f"ramp_down_{g}_{t}")
            
            # 5. 最小开机时间约束
            if t >= T_on_min[g] - 1:
                # 考虑初始状态
                if t < T_on_min[g] - T0_on[g]:
                     model.addConstr(gp.quicksum(u[g, tau] for tau in range(t + 1)) + T0_on[g] >= (T_on_min[g]) * y[g, t], name=f"min_on_time_{g}_{t}")
                else:
                     model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min[g] + 1, t + 1)) >= T_on_min[g] * y[g, t], name=f"min_on_time_{g}_{t}")

            # 6. 最小停机时间约束
            if t >= T_off_min[g] - 1:
                # 考虑初始状态
                if t < T_off_min[g] - T0_off[g]:
                    model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t + 1)) + T0_off[g] >= (T_off_min[g]) * z[g, t], name=f"min_off_time_{g}_{t}")
                else:
                    model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min[g] + 1, t + 1)) >= T_off_min[g] * z[g, t], name=f"min_off_time_{g}_{t}")

            # 7. 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in N_g_set), name=f"total_output_{g}_{t}")
            
            # 8. 分段出力上限约束
            for n in N_g_set:
                model.addConstr(q_seg[g, t, n] >= 0, name=f"seg_output_lower_{g}_{t}_{n}")
                model.addConstr(q_seg[g, t, n] <= Q_seg_max[g][n], name=f"seg_output_upper_{g}_{t}_{n}")
            
            # 9. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_da_bid[g, t, n] for n in N_g_set) == Q_max[g] * u[g, t], name=f"bid_quantity_consistency_{g}_{t}")
            
            # 10. 申报价格限制 (已在变量定义中设置)
            
            # 11. 申报价格单调非递减
            for n in range(num_segments - 1):
                model.addConstr(P_da_bid[g, t, n] <= P_da_bid[g, t, n+1], name=f"bid_price_monotonic_{g}_{t}_{n}")
            
            # 12-14. 出清电量与申报策略的关联 (线性化)
            # 14. 分段选择唯一性
            model.addConstr(gp.quicksum(delta[g, t, n] for n in N_g_set) == 1, name=f"segment_choice_unique_{g}_{t}")
            
            # 13. 预测出清价格与申报策略的关联
            M = boundary_conditions.get('M', 10000) # 使用一个足够大的M
            P_bid_lower_bound = -200
            for n in N_g_set:
                P_prev_bid = P_da_bid[g, t, n-1] if n > 0 else P_bid_lower_bound
                model.addConstr(P_da_forecast[g][t] >= P_prev_bid - M * (1 - delta[g, t, n]), name=f"price_loc_lower_{g}_{t}_{n}")
                model.addConstr(P_da_forecast[g][t] <= P_da_bid[g, t, n] + M * (1 - delta[g, t, n]), name=f"price_loc_upper_{g}_{t}_{n}")

            # 更新上一时段的状态
            q_prev = q[g, t]
            u_prev = u[g, t]

    # ### 4. 定义目标函数 ###
    # 辅助表达式
    Q_da_clear = {}
    for g in G_set:
        num_segments = GEN_INFO[g]['num_segments']
        N_g_set = range(num_segments)
        for t in T_set:
            # 12. 出清电量与申报策略的关联
            cumulative_bid_quantity = [gp.quicksum(Q_da_bid[g, t, k] for k in range(n + 1)) for n in N_g_set]
            Q_da_clear[g, t] = gp.quicksum(delta[g, t, n] * cumulative_bid_quantity[n] for n in N_g_set) * dt

    # 15. 实时发电量定义
    Q_rt = { (g,t): q[g,t] * dt for g in G_set for t in T_set }

    # 1. 中长期合约差价结算收益 (Pi_LT)
    pi_lt = gp.quicksum((P_lt[g][t] - P_da_forecast[g][t]) * Q_lt[g][t] for g in G_set for t in T_set)
    
    # 2. 日前全量结算收益 (Pi_DA)
    pi_da = gp.quicksum(P_da_forecast[g][t] * Q_da_clear[g, t] for g in G_set for t in T_set)
    
    # 3. 实时差量结算 (Pi_RT)
    pi_rt = gp.quicksum(P_rt[g][t] * (Q_da_clear[g, t] - Q_rt[g, t]) for g in G_set for t in T_set)
    
    # 4. 总发电成本 (C_total)
    c_total = gp.quicksum(
        (gp.quicksum(C_seg[g][n] * q_seg[g, t, n] for n in range(GEN_INFO[g]['num_segments']))) * dt +
        C_nl[g] * u[g, t] * dt + # 模型中的空载成本应乘以dt
        C_su[g] * y[g, t]
        for g in G_set for t in T_set
    )
    
    # 目标函数: 最大化总收益
    model.setObjective(pi_lt + pi_da + pi_rt - c_total, GRB.MAXIMIZE)

    # ### 5. 求解 ###
    model.optimize()

    # ### 6. 结果输出 ###
    results = {
        'time': boundary_conditions['time'],
        'price_forecast': boundary_conditions['price_forecast'],
        'own_gen_units': G_set,
        'total_profit': 0,
        'gen_revenue': {g: 0 for g in G_set},
        'gen_cost': {g: 0 for g in G_set},
        'gen_profit': {g: 0 for g in G_set},
        'gen_output': {g: [0.0] * T for g in G_set},
        'gen_status': {g: [0] * T for g in G_set}
    }

    if model.status == GRB.OPTIMAL:
        results['total_profit'] = model.ObjVal
        
        for g in G_set:
            num_segments = GEN_INFO[g]['num_segments']
            N_g_set = range(num_segments)
            
            gen_total_revenue = 0
            gen_total_cost = 0
            
            for t in T_set:
                results['gen_output'][g][t] = q[g, t].X
                results['gen_status'][g][t] = int(round(u[g, t].X))
                
                # 计算每个机组的收益和成本
                q_da_clear_val = Q_da_clear[g, t].getValue()
                q_rt_val = Q_rt[g, t].getValue()
                
                # 机组t时段收益 = 日前收益 + 实时偏差结算 + 中长期差价结算(分摊到机组)
                revenue_t = P_da_forecast[g][t] * q_da_clear_val + \
                            P_rt[g][t] * (q_da_clear_val - q_rt_val) + \
                            (P_lt[g][t] - P_da_forecast[g][t]) * Q_lt[g][t]
                
                # 机组t时段成本 = 变动成本 + 空载成本 + 启动成本
                cost_t = (sum(C_seg[g][n] * q_seg[g, t, n].X for n in N_g_set)) * dt + \
                         C_nl[g] * u[g, t].X * dt + \
                         C_su[g] * y[g, t].X
                
                gen_total_revenue += revenue_t
                gen_total_cost += cost_t
            
            results['gen_revenue'][g] = gen_total_revenue
            results['gen_cost'][g] = gen_total_cost
            results['gen_profit'][g] = gen_total_revenue - gen_total_cost
    else:
        print("模型求解失败，状态码:", model.status)
        # 在求解失败时，可以考虑计算不可行集(IIS)来调试
        # model.computeIIS()
        # model.write("model.ilp")

    return results

```
