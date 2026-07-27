好的，作为一位专注于电力市场和数学优化问题的专家，我将根据您提供的数学模型和代码结构要求，编写相应的Python代码。

以下是使用Gurobi求解该日前报价—报量与开停机协同优化模型的Python代码实现。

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
            - 'price_forecast' (dict[str, dict[str, list[float]]]): 节点电价概率预测, key为节点编号，value为节点边际电价概率预测字典(包括25%、50%和75%分位数预测值)
                - 'p25' (list[float]): 25%分位数预测值列表
                - 'p50' (list[float]): 50%分位数预测值列表
                - 'p75' (list[float]): 75%分位数预测值列表
            - 'S' (list[str]): 场景编号集合
            - 'pi_s' (dict[str, float]): 场景概率, key为场景编号，分别对应25%、50%和75%分位数预测值，value为场景概率
            - 'beta' (float): 下行风险(CVaR)置信水平
            - 'lambda' (float): 风险厌恶系数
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
    
    # ### 1. 数据预处理 ###
    
    # 从边界条件中提取参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    G = boundary_conditions['own_gen_units']
    gen_info = boundary_conditions['own_gen_info']
    S = boundary_conditions['S']
    pi_s = boundary_conditions['pi_s']
    beta = boundary_conditions['beta']
    lambda_risk = boundary_conditions['lambda']
    P_LT = boundary_conditions['P_LT']
    Q_LT = boundary_conditions['Q_LT']
    
    # 市场参数
    P_floor = -200
    P_cap = 1000
    
    # 集合
    T_set = range(T)
    G_set = G
    S_set = S
    
    # 预处理机组分段信息
    C_seg = {}
    Q_seg_max = {}
    N_g = {}
    N_g_min = {}
    N_g_res = {}
    
    for g in G_set:
        N_g[g] = range(gen_info[g]['num_segments'])
        C_seg[g] = [seg['cost'] for seg in gen_info[g]['cost_segments']]
        Q_seg_max[g] = [seg['power_upper_bound'] - seg['power_lower_bound'] for seg in gen_info[g]['cost_segments']]
        
        # 确定必发最小出力分段前缀 L_g
        cumulative_q = 0
        L_g = -1
        for n in N_g[g]:
            cumulative_q += Q_seg_max[g][n]
            if cumulative_q >= gen_info[g]['eco_min']:
                L_g = n + 1
                break
        if L_g == -1: # 如果所有段加起来都不够最小出力，则全部设为必发
            L_g = len(N_g[g])
            
        N_g_min[g] = range(L_g)
        N_g_res[g] = range(L_g, len(N_g[g]))

    # 预处理电价场景数据
    P_DA_s = {}
    for s in S_set:
        P_DA_s[s] = {}
        for node_id, prices in boundary_conditions['price_forecast'].items():
            # 场景名称 '25', '50', '75' 对应 'p25', 'p50', 'p75'
            P_DA_s[s][node_id] = prices[f'p{s}']

    # 预处理成本-电价接受指示参数 a_g,t,n,s^res
    a_res = {}
    for g in G_set:
        node = gen_info[g]['node']
        for t in T_set:
            for n in N_g_res[g]:
                for s in S_set:
                    if C_seg[g][n] <= P_DA_s[s][node][t]:
                        a_res[g, t, n, s] = 1
                    else:
                        a_res[g, t, n, s] = 0

    # 创建模型
    model = gp.Model("GeneratorBiddingStrategy")

    # ### 2. 定义变量 ###
    
    # 日前报价报量
    Q_DA_bid = model.addVars(G_set, T_set, N_g, vtype=GRB.CONTINUOUS, name="Q_DA_bid")
    P_DA_bid = model.addVars(G_set, T_set, N_g, vtype=GRB.CONTINUOUS, name="P_DA_bid")
    
    # 机组运行与启停
    u = model.addVars(G_set, T_set, vtype=GRB.BINARY, name="u")
    y = model.addVars(G_set, T_set, vtype=GRB.BINARY, name="y")
    z = model.addVars(G_set, T_set, vtype=GRB.BINARY, name="z")
    
    # 出清与计划出力 (场景相关)
    Q_DA_clear_s = model.addVars(G_set, T_set, S_set, vtype=GRB.CONTINUOUS, name="Q_DA_clear_s")
    q_s = model.addVars(G_set, T_set, S_set, vtype=GRB.CONTINUOUS, name="q_s")
    
    # 风险度量与利润
    Pi_s = model.addVars(S_set, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="Pi_s")
    eta = model.addVar(vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="eta")
    xi_s = model.addVars(S_set, vtype=GRB.CONTINUOUS, name="xi_s")

    # ### 3. 定义约束 ###
    
    # 3.1 机组运行逻辑与动态约束
    for g in G_set:
        # 初始状态
        U_g0 = gen_info[g]['initial_status']
        T_on_g0 = gen_info[g]['initial_on_time']
        T_off_g0 = gen_info[g]['initial_off_time']
        T_on_min_g = gen_info[g]['min_on_time']
        T_off_min_g = gen_info[g]['min_off_time']
        
        for t in T_set:
            # 启停状态关系
            u_prev = u[g, t-1] if t > 0 else U_g0
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            
            # 启停互斥
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")
            
            # 最小开机时间
            if t >= T_on_min_g:
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min_g + 1, t + 1)) >= T_on_min_g * y[g, t], name=f"min_on_{g}_{t}")
            # 考虑初始状态的最小开机时间
            if U_g0 == 1 and T_on_g0 < T_on_min_g and t < T_on_min_g - T_on_g0:
                model.addConstr(u[g, t] == 1, name=f"initial_min_on_{g}_{t}")

            # 最小停机时间
            if t >= T_off_min_g:
                model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min_g + 1, t + 1)) >= T_off_min_g * z[g, t], name=f"min_off_{g}_{t}")
            # 考虑初始状态的最小停机时间
            if U_g0 == 0 and T_off_g0 < T_off_min_g and t < T_off_min_g - T_off_g0:
                model.addConstr(u[g, t] == 0, name=f"initial_min_off_{g}_{t}")

    # 3.2 日前报价规则
    for g in G_set:
        Q_eco_min_g = gen_info[g]['eco_min']
        Q_max_g = gen_info[g]['max_power']
        
        for t in T_set:
            # 分段电量上下限与总可用容量
            for n in N_g[g]:
                model.addConstr(Q_DA_bid[g, t, n] >= 0, name=f"bid_q_min_{g}_{t}_{n}")
                model.addConstr(Q_DA_bid[g, t, n] <= Q_seg_max[g][n] * u[g, t], name=f"bid_q_max_{g}_{t}_{n}")
            
            model.addConstr(gp.quicksum(Q_DA_bid[g, t, n] for n in N_g[g]) <= Q_max_g * u[g, t], name=f"bid_q_total_{g}_{t}")
            
            # 申报价格单调与边界
            for n in N_g[g]:
                model.addConstr(P_DA_bid[g, t, n] >= P_floor, name=f"bid_p_floor_{g}_{t}_{n}")
                model.addConstr(P_DA_bid[g, t, n] <= P_cap, name=f"bid_p_cap_{g}_{t}_{n}")
            
            for n in range(len(N_g[g]) - 1):
                model.addConstr(P_DA_bid[g, t, n] <= P_DA_bid[g, t, n+1], name=f"bid_p_mono_{g}_{t}_{n}")
            
            # 最小技术出力“必发块”价格与电量
            for n in N_g_min[g]:
                model.addConstr(P_DA_bid[g, t, n] == P_floor, name=f"bid_p_min_block_{g}_{t}_{n}")
            
            model.addConstr(gp.quicksum(Q_DA_bid[g, t, n] for n in N_g_min[g]) == Q_eco_min_g * u[g, t], name=f"bid_q_min_block_{g}_{t}")
            
            # 其余分段成本一致报价
            for n in N_g_res[g]:
                model.addConstr(P_DA_bid[g, t, n] == C_seg[g][n], name=f"bid_p_cost_based_{g}_{t}_{n}")

    # 3.3 出清与物理一致性 (场景维度)
    for s in S_set:
        for g in G_set:
            Q_eco_min_g = gen_info[g]['eco_min']
            Q_max_g = gen_info[g]['max_power']
            R_up_g = gen_info[g]['up_slope']
            R_down_g = gen_info[g]['down_slope']
            
            for t in T_set:
                # 日前中标功率
                bid_min_block = gp.quicksum(Q_DA_bid[g, t, n] for n in N_g_min[g])
                bid_res_block = gp.quicksum(a_res[g, t, n, s] * Q_DA_bid[g, t, n] for n in N_g_res[g])
                model.addConstr(Q_DA_clear_s[g, t, s] == bid_min_block + bid_res_block, name=f"clear_q_{g}_{t}_{s}")
                
                # 出力与中标一致
                model.addConstr(q_s[g, t, s] == Q_DA_clear_s[g, t, s], name=f"output_match_clear_{g}_{t}_{s}")
                
                # 出力上下限
                model.addConstr(q_s[g, t, s] >= Q_eco_min_g * u[g, t], name=f"output_min_{g}_{t}_{s}")
                model.addConstr(q_s[g, t, s] <= Q_max_g * u[g, t], name=f"output_max_{g}_{t}_{s}")
                
                # 爬坡/滑坡约束
                q_prev = q_s[g, t-1, s] if t > 0 else Q_eco_min_g * gen_info[g]['initial_status'] # 假设初始出力为经济下限
                u_prev = u[g, t-1] if t > 0 else gen_info[g]['initial_status']
                
                model.addConstr(q_s[g, t, s] - q_prev <= R_up_g * u_prev + Q_max_g * y[g, t], name=f"ramp_up_{g}_{t}_{s}")
                model.addConstr(q_prev - q_s[g, t, s] <= R_down_g * u[g, t] + Q_max_g * z[g, t], name=f"ramp_down_{g}_{t}_{s}")

    # 3.4 场景利润与CVaR下行风险刻画
    for s in S_set:
        # 场景利润定义
        revenue_DA = gp.quicksum(P_DA_s[s][gen_info[g]['node']][t] * q_s[g, t, s] * dt for g in G_set for t in T_set)
        settlement_LT = gp.quicksum((P_LT[g][t] - P_DA_s[s][gen_info[g]['node']][t]) * Q_LT[g][t] for g in G_set for t in T_set)
        
        cost_var_min_block = gp.quicksum(C_seg[g][n] * Q_DA_bid[g, t, n] for g in G_set for t in T_set for n in N_g_min[g])
        cost_var_res_block = gp.quicksum(C_seg[g][n] * a_res[g, t, n, s] * Q_DA_bid[g, t, n] for g in G_set for t in T_set for n in N_g_res[g])
        cost_variable = (cost_var_min_block + cost_var_res_block) * dt
        
        cost_no_load = gp.quicksum(gen_info[g]['no_load_cost'] * u[g, t] * dt for g in G_set for t in T_set)
        cost_startup = gp.quicksum(gen_info[g]['startup_cost'] * y[g, t] for g in G_set for t in T_set)
        
        model.addConstr(Pi_s[s] == revenue_DA + settlement_LT - cost_variable - cost_no_load - cost_startup, name=f"profit_def_{s}")
        
        # CVaR约束
        Loss_s = -Pi_s[s]
        model.addConstr(xi_s[s] >= Loss_s - eta, name=f"cvar_aux1_{s}")
        model.addConstr(xi_s[s] >= 0, name=f"cvar_aux2_{s}")

    # ### 4. 定义目标函数 ###
    
    expected_profit = gp.quicksum(pi_s[s] * Pi_s[s] for s in S_set)
    cvar_loss = eta + (1 / (1 - beta)) * gp.quicksum(pi_s[s] * xi_s[s] for s in S_set)
    
    objective = expected_profit - lambda_risk * cvar_loss
    model.setObjective(objective, GRB.MAXIMIZE)

    # ### 5. 求解 ###
    
    model.optimize()

    # ### 6. 结果输出 ###
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        # 使用期望值计算结果指标
        # 计算期望出力
        expected_q = {}
        for g in G_set:
            expected_q[g] = [sum(pi_s[s] * q_s[g, t, s].X for s in S_set) for t in T_set]
        
        # 计算期望收益、成本和利润
        gen_revenue = {}
        gen_cost = {}
        gen_profit = {}
        
        for g in G_set:
            node = gen_info[g]['node']
            # 期望日前收入
            rev_da_g = sum(pi_s[s] * sum(P_DA_s[s][node][t] * q_s[g, t, s].X * dt for t in T_set) for s in S_set)
            # 期望中长期结算
            settle_lt_g = sum(pi_s[s] * sum((P_LT[g][t] - P_DA_s[s][node][t]) * Q_LT[g][t] for t in T_set) for s in S_set)
            gen_revenue[g] = rev_da_g + settle_lt_g
            
            # 期望变动成本
            cost_var_g = sum(pi_s[s] * sum(
                (gp.quicksum(C_seg[g][n] * Q_DA_bid[g, t, n].X for n in N_g_min[g]) + 
                 gp.quicksum(C_seg[g][n] * a_res[g, t, n, s] * Q_DA_bid[g, t, n].X for n in N_g_res[g])) * dt
                for t in T_set) for s in S_set)
            # 固定成本（与场景无关）
            cost_nl_g = sum(gen_info[g]['no_load_cost'] * u[g, t].X * dt for t in T_set)
            cost_su_g = sum(gen_info[g]['startup_cost'] * y[g, t].X for t in T_set)
            gen_cost[g] = cost_var_g + cost_nl_g + cost_su_g
            
            gen_profit[g] = gen_revenue[g] - gen_cost[g]
            
        total_profit = sum(gen_profit.values())

        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'own_gen_units': G_set,
            'total_profit': total_profit,
            'gen_revenue': gen_revenue,
            'gen_cost': gen_cost,
            'gen_profit': gen_profit,
            'gen_output': expected_q,
            'gen_status': {g: [int(round(u[g, t].X)) for t in T_set] for g in G_set}
        }
    else:
        print("模型求解失败，状态码:", model.status)
        # 返回一个空字典或包含错误信息的字典
        results = {"error": f"Solver failed with status code {model.status}"}

    return results

```
好的，遵照您的指示，我将基于您提供的数学优化模型，编写相应的Python代码。代码将严格遵循模型结构，并封装在指定的函数`solve_generator_bidding_strategy`中，使用Gurobi求解器。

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
            - 'price_forecast' (dict[str, dict[str, list[float]]]): 节点电价概率预测, key为节点编号，value为节点边际电价概率预测字典(包括25%、50%和75%分位数预测值)
                - 'p25' (list[float]): 25%分位数预测值列表
                - 'p50' (list[float]): 50%分位数预测值列表
                - 'p75' (list[float]): 75%分位数预测值列表
            - 'S' (list[str]): 场景编号集合
            - 'pi_s' (dict[str, float]): 场景概率, key为场景编号，分别对应25%、50%和75%分位数预测值，value为场景概率
            - 'beta' (float): 下行风险(CVaR)置信水平
            - 'lambda' (float): 风险厌恶系数
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price_forecast' (dict[int, dict[str, list[float]]]): 节点电价概率预测, key为节点编号，value为节点边际电价概率预测字典(包括25%、50%和75%分位数预测值)
                - 'p25' (list[float]): 25%分位数预测值列表(与边界条件中的price_forecast一致)
                - 'p50' (list[float]): 50%分位数预测值列表(与边界条件中的price_forecast一致)
                - 'p75' (list[float]): 75%分位数预测值列表(与边界条件中的price_forecast一致)
            - 'own_gen_units' (list[str]): 我方机组编号集合(与边界条件中的own_gen_units一致)
            - 'total_profit' (float): 企业期望总利润
            - 'total_profit_cvar' (float): 企业下行风险(CVaR)总利润
            - 'gen_revenue' (dict[str, float]): 机组发电收益, key为我方机组编号，value为机组发电收益
            - 'gen_cost' (dict[str, float]): 机组发电成本, key为我方机组编号，value为机组发电成本
            - 'gen_profit' (dict[str, float]): 机组发电利润, key为我方机组编号，value为机组发电利润
            - 'gen_output' (dict[str, list[float]]): 机组分时出力, key为我方机组编号，value为机组分时出力列表
            - 'gen_status' (dict[str, list[int]]): 机组分时状态, key为我方机组编号，value为机组分时状态列表
    """
    
    # 1. 数据预处理
    # ==============================================================================
    # 集合与下标
    G = boundary_conditions['own_gen_units']
    T = range(boundary_conditions['T'])
    S = boundary_conditions['S']
    
    # 参数
    dt = boundary_conditions['dt']
    pi_s = boundary_conditions['pi_s']
    beta = boundary_conditions['beta']
    lambda_ = boundary_conditions['lambda']
    P_floor = -200
    
    # 预处理机组参数
    gen_params = {}
    for g in G:
        info = boundary_conditions['own_gen_info'][g]
        params = {
            'b': info['node'],
            'Q_eco_min': info['eco_min'],
            'Q_max': info['max_power'],
            'C_nl': info['no_load_cost'],
            'C_su': info['startup_cost'],
            'R_up': info['up_slope'],
            'R_down': info['down_slope'],
            'T_on_min': info['min_on_time'],
            'T_off_min': info['min_off_time'],
            'U0': info['initial_status'],
            'T0_on': info['initial_on_time'],
            'T0_off': info['initial_off_time'],
            'C_seg': [seg['cost'] for seg in info['cost_segments']],
            'Q_seg_max': [seg['power_upper_bound'] - seg['power_lower_bound'] for seg in info['cost_segments']],
            'N_seg': range(info['num_segments'])
        }
        
        # 确定必发最小出力分段
        cumulative_q = 0
        params['Lg'] = 0
        for q_max in params['Q_seg_max']:
            cumulative_q += q_max
            params['Lg'] += 1
            if cumulative_q >= params['Q_eco_min']:
                break
        params['N_min'] = range(params['Lg'])
        params['N_res'] = range(params['Lg'], info['num_segments'])
        
        gen_params[g] = params

    # 预处理电价与合约
    P_DA = {(b, t, s): boundary_conditions['price_forecast'][b][s][t] for b in boundary_conditions['NODES'] for t in T for s in S}
    Q_LT = {(g, t): boundary_conditions['Q_LT'][g][t] for g in G for t in T}
    P_LT = {(g, t): boundary_conditions['P_LT'][g][t] for g in G for t in T}

    # 预计算成本-电价接受指示参数 a_res
    a_res = {}
    for g in G:
        b = gen_params[g]['b']
        for t in T:
            for n in gen_params[g]['N_res']:
                C_seg_n = gen_params[g]['C_seg'][n]
                for s in S:
                    a_res[g, t, n, s] = 1 if C_seg_n <= P_DA[b, t, s] else 0

    # 创建模型
    model = gp.Model("GeneratorBiddingStrategy")

    # 2. 定义变量
    # ==============================================================================
    # 机组运行与启停
    u = model.addVars(G, T, vtype=GRB.BINARY, name="u")
    y = model.addVars(G, T, vtype=GRB.BINARY, name="y")
    z = model.addVars(G, T, vtype=GRB.BINARY, name="z")

    # 日前报价报量
    Q_DA_bid = model.addVars(G, T, gen_params[g]['N_seg'], vtype=GRB.CONTINUOUS, lb=0, name="Q_DA_bid")

    # 出清与计划出力 (场景相关)
    q = model.addVars(G, T, S, vtype=GRB.CONTINUOUS, lb=0, name="q")
    
    # 风险度量与利润
    Pi_s = model.addVars(S, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="Pi_s")
    eta = model.addVar(vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="eta")
    xi_s = model.addVars(S, vtype=GRB.CONTINUOUS, lb=0, name="xi_s")

    # 3. 定义约束
    # ==============================================================================
    # 3.1 机组运行逻辑与动态约束
    for g in G:
        p = gen_params[g]
        for t in T:
            # 启停状态关系
            u_prev = p['U0'] if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"uc_mutex_{g}_{t}")

            # 最小开机时间
            if t >= p['T_on_min'] - 1:
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - p['T_on_min'] + 1, t + 1)) >= p['T_on_min'] * y[g, t], name=f"min_on_{g}_{t}")
            # 初始状态约束
            if p['U0'] == 1 and p['T0_on'] > 0 and t < p['T_on_min'] - p['T0_on']:
                 model.addConstr(u[g, t] == 1, name=f"initial_on_{g}_{t}")

            # 最小停机时间
            if t >= p['T_off_min'] - 1:
                model.addConstr(gp.quicksum(1 - u[g, tau] for tau in range(t - p['T_off_min'] + 1, t + 1)) >= p['T_off_min'] * z[g, t], name=f"min_off_{g}_{t}")
            # 初始状态约束
            if p['U0'] == 0 and p['T0_off'] > 0 and t < p['T_off_min'] - p['T0_off']:
                model.addConstr(u[g, t] == 0, name=f"initial_off_{g}_{t}")

    # 3.2 日前报价规则
    for g in G:
        p = gen_params[g]
        for t in T:
            # 分段电量上下限
            for n in p['N_seg']:
                model.addConstr(Q_DA_bid[g, t, n] <= p['Q_seg_max'][n] * u[g, t], name=f"bid_q_ub_{g}_{t}_{n}")
            
            # 总可用容量
            model.addConstr(gp.quicksum(Q_DA_bid[g, t, n] for n in p['N_seg']) <= p['Q_max'] * u[g, t], name=f"bid_q_total_{g}_{t}")

            # 最小技术出力“必发块”电量覆盖
            model.addConstr(gp.quicksum(Q_DA_bid[g, t, n] for n in p['N_min']) == p['Q_eco_min'] * u[g, t], name=f"bid_q_min_eco_{g}_{t}")

    # 3.3 出清与物理一致性 (场景维度)
    for s in S:
        for g in G:
            p = gen_params[g]
            for t in T:
                # 日前中标功率
                Q_DA_clear_s = gp.quicksum(Q_DA_bid[g, t, n] for n in p['N_min']) + \
                               gp.quicksum(a_res[g, t, n, s] * Q_DA_bid[g, t, n] for n in p['N_res'])
                
                # 出力与中标一致
                model.addConstr(q[g, t, s] == Q_DA_clear_s, name=f"power_cleared_{g}_{t}_{s}")

                # 出力上下限
                model.addConstr(q[g, t, s] >= p['Q_eco_min'] * u[g, t], name=f"power_min_{g}_{t}_{s}")
                model.addConstr(q[g, t, s] <= p['Q_max'] * u[g, t], name=f"power_max_{g}_{t}_{s}")

                # 爬坡/滑坡约束
                q_prev = p['U0'] * p['Q_eco_min'] if t == 0 else q[g, t-1, s] # 简化假设：初始出力为经济下限
                u_prev = p['U0'] if t == 0 else u[g, t-1]
                
                model.addConstr(q[g, t, s] - q_prev <= p['R_up'] * u_prev + p['Q_max'] * y[g, t], name=f"ramp_up_{g}_{t}_{s}")
                model.addConstr(q_prev - q[g, t, s] <= p['R_down'] * u[g, t] + p['Q_max'] * z[g, t], name=f"ramp_down_{g}_{t}_{s}")

    # 3.4 场景利润与CVaR下行风险刻画
    for s in S:
        # 场景利润定义
        revenue_DA = gp.quicksum(P_DA[gen_params[g]['b'], t, s] * q[g, t, s] * dt for g in G for t in T)
        settlement_LT = gp.quicksum((P_LT[g, t] - P_DA[gen_params[g]['b'], t, s]) * Q_LT[g, t] for g in G for t in T)
        
        cost_var = gp.quicksum(
            (gp.quicksum(gen_params[g]['C_seg'][n] * Q_DA_bid[g, t, n] for n in gen_params[g]['N_min']) +
             gp.quicksum(gen_params[g]['C_seg'][n] * a_res[g, t, n, s] * Q_DA_bid[g, t, n] for n in gen_params[g]['N_res'])) * dt
            for g in G for t in T
        )
        cost_nl = gp.quicksum(gen_params[g]['C_nl'] * u[g, t] * dt for g in G for t in T)
        cost_su = gp.quicksum(gen_params[g]['C_su'] * y[g, t] for g in G for t in T)
        
        model.addConstr(Pi_s[s] == revenue_DA + settlement_LT - cost_var - cost_nl - cost_su, name=f"profit_def_{s}")

        # CVaR约束
        Loss_s = -Pi_s[s]
        model.addConstr(xi_s[s] >= Loss_s - eta, name=f"cvar_aux1_{s}")
        # xi_s >= 0 is handled by variable definition

    # 4. 定义目标函数
    # ==============================================================================
    expected_profit = gp.quicksum(pi_s[s] * Pi_s[s] for s in S)
    cvar_loss = eta + (1 / (1 - beta)) * gp.quicksum(pi_s[s] * xi_s[s] for s in S)
    
    objective = expected_profit - lambda_ * cvar_loss
    model.setObjective(objective, GRB.MAXIMIZE)

    # 5. 求解
    # ==============================================================================
    model.optimize()

    # 6. 结果输出
    # ==============================================================================
    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        # 计算期望出力和状态
        gen_output_expected = {}
        for g in G:
            gen_output_expected[g] = [sum(pi_s[s] * q[g, t, s].X for s in S) for t in T]
        
        gen_status_val = {}
        for g in G:
            gen_status_val[g] = [int(round(u[g, t].X)) for t in T]

        # 计算期望收益、成本和利润
        gen_revenue_expected = {}
        gen_cost_expected = {}
        gen_profit_expected = {}
        
        for g in G:
            p = gen_params[g]
            b = p['b']
            
            # 期望日前收入 + 期望中长期结算
            revenue_g = sum(pi_s[s] * sum(P_DA[b, t, s] * q[g, t, s].X * dt + (P_LT[g, t] - P_DA[b, t, s]) * Q_LT[g, t] for t in T) for s in S)
            
            # 期望变动成本
            cost_var_g = sum(pi_s[s] * sum(
                (sum(p['C_seg'][n] * Q_DA_bid[g, t, n].X for n in p['N_min']) +
                 sum(p['C_seg'][n] * a_res[g, t, n, s] * Q_DA_bid[g, t, n].X for n in p['N_res'])) * dt
                for t in T) for s in S)
            
            # 固定成本 (与场景无关)
            cost_nl_g = sum(p['C_nl'] * u[g, t].X * dt for t in T)
            cost_su_g = sum(p['C_su'] * y[g, t].X for t in T)
            
            total_cost_g = cost_var_g + cost_nl_g + cost_su_g
            
            gen_revenue_expected[g] = revenue_g
            gen_cost_expected[g] = total_cost_g
            gen_profit_expected[g] = revenue_g - total_cost_g

        results = {
            'time': boundary_conditions['time'],
            'price_forecast': boundary_conditions['price_forecast'],
            'own_gen_units': G,
            'total_profit': expected_profit.getValue(),
            'total_profit_cvar': objective.getValue(),
            'gen_revenue': gen_revenue_expected,
            'gen_cost': gen_cost_expected,
            'gen_profit': gen_profit_expected,
            'gen_output': gen_output_expected,
            'gen_status': gen_status_val,
        }
        return results
    else:
        print("模型求解失败，状态码: ", model.status)
        # 在求解失败时返回一个空字典或None，以便调用者处理
        return None

```
Gemini网络连接错误：[Errno 54] Connection reset by peer
好的，作为一位专注于电力市场和数学优化问题的专家，我将为您构建的数学优化模型编写相应的Python代码。

代码将严格遵循您提供的数学模型，并按照要求的输入输出结构进行组织。我将使用`gurobipy`库来构建和求解这个混合整数线性规划（MILP）问题。

以下是完整的Python代码实现：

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
            - 'price_forecast' (dict[str, dict[str, list[float]]]): 节点电价概率预测, key为节点编号，value为节点边际电价概率预测字典(包括25%、50%和75%分位数预测值)
                - 'p25' (list[float]): 25%分位数预测值列表
                - 'p50' (list[float]): 50%分位数预测值列表
                - 'p75' (list[float]): 75%分位数预测值列表
            - 'S' (list[str]): 场景编号集合
            - 'pi_s' (dict[str, float]): 场景概率, key为场景编号，分别对应25%、50%和75%分位数预测值，value为场景概率
            - 'beta' (float): 下行风险(CVaR)置信水平
            - 'lambda' (float): 风险厌恶系数
            - 'Q_LT' (dict[str, list[float]]): 中长期合约电量, key为我方机组编号，value为中长期合约电量列表
            - 'P_LT' (dict[str, list[float]]): 中长期合约电价, key为我方机组编号，value为中长期合约电价列表
            - 'Q_dev' (dict[str, list[float]]): 实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表
            - 'P_dev' (dict[str, list[float]]): 实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表
            - 'M' (int): 大M法线性化中使用的常数(用于线性化非线性约束)

    Returns:
        results (dict): 包含求解结果的字典，包含总利润、机组发电收益、机组发电成本、机组发电利润、机组分时出力、机组分时状态。
            - 'time' (list[str]): 时间点集合(与边界条件中的time一致)
            - 'price_forecast' (dict[int, dict[str, list[float]]]): 节点电价概率预测, key为节点编号，value为节点边际电价概率预测字典(包括25%、50%和75%分位数预测值)
                - 'p25' (list[float]): 25%分位数预测值列表(与边界条件中的price_forecast一致)
                - 'p50' (list[float]): 50%分位数预测值列表(与边界条件中的price_forecast一致)
                - 'p75' (list[float]): 75%分位数预测值列表(与边界条件中的price_forecast一致)
            - 'own_gen_units' (list[str]): 我方机组编号集合(与边界条件中的own_gen_units一致)
            - 'total_profit' (float): 企业期望总利润
            - 'total_profit_cvar' (float): 企业下行风险(CVaR)总利润
            - 'gen_revenue' (dict[str, float]): 机组发电收益, key为我方机组编号，value为机组发电收益
            - 'gen_cost' (dict[str, float]): 机组发电成本, key为我方机组编号，value为机组发电成本
            - 'gen_profit' (dict[str, float]): 机组发电利润, key为我方机组编号，value为机组发电利润
            - 'gen_output' (dict[str, list[float]]): 机组分时出力, key为我方机组编号，value为机组分时出力列表
            - 'gen_status' (dict[str, list[int]]): 机组分时状态, key为我方机组编号，value为机组分时状态列表
    """
    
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
                expected_q = sum(pi_s[s] * q[g, t, s].X for s in S)
                output_t.append(expected_q)
            gen_output_val[g] = output_t
            
        # 计算各项期望收益与成本
        total_profit_val = expected_profit.getValue()
        total_profit_cvar_val = cvar_term.getValue()
        
        gen_revenue_val = {}
        gen_cost_val = {}
        gen_profit_val = {}

        for g in G:
            # 期望收入
            expected_revenue_g = sum(
                pi_s[s] * sum(
                    (P_DA_hat[g, t, s] - P_LT[g, t]) * Q_LT[g, t] + P_DA_hat[g, t, s] * q[g, t, s].X * dt
                    for t in T_set
                ) for s in S
            )
            # 期望成本
            expected_cost_g = sum(
                pi_s[s] * sum(
                    gp.quicksum(C_seg[g, n] * q_seg[g, t, n, s].X for n in N_g[g]) * dt
                    for t in T_set
                ) for s in S
            ) + sum( # 固定成本不依赖场景
                (gen_info[g]['no_load_cost'] * u[g, t].X * dt) + (gen_info[g]['startup_cost'] * y[g, t].X)
                for t in T_set
            )
            
            gen_revenue_val[g] = expected_revenue_g
            gen_cost_val[g] = expected_cost_g
            gen_profit_val[g] = expected_revenue_g - expected_cost_g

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

```
