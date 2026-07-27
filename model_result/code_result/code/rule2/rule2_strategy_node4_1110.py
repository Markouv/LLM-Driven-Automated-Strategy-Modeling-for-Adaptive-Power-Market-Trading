import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

def solve_bidding_strategy(boundary_conditions):
    """
    基于双层优化模型求解发电公司的最优报价策略。

    Args:
        boundary_conditions (dict): 包含所有边界条件数据的字典。
                                    - 'my_units': 我方机组信息
                                    - 'opponent_units': 对手机组信息
                                    - 'all_units': 所有机组信息
                                    - 'nodes': 节点负荷信息
                                    - 'transmission': 断面限值和灵敏度信息
                                    - 'load_curve': 竞赛负荷曲线
                                    - 'params': 其他参数如时间点数等
    Returns:
        dict: 包含求解结果的字典。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 从边界条件中提取数据
    my_units_info = boundary_conditions['my_units']
    opponent_units_info = boundary_conditions['opponent_units']
    all_units_info = boundary_conditions['all_units']
    nodes_info = boundary_conditions['nodes']
    transmission_info = boundary_conditions['transmission']
    load_curve = boundary_conditions['load_curve']
    params = boundary_conditions['params']

    # 集合定义
    T = range(params['T'])  # 时间点集合
    MY_UNITS = list(my_units_info.keys())
    OPPONENT_UNITS = list(opponent_units_info.keys())
    ALL_UNITS = list(all_units_info.keys())
    NODES = list(nodes_info.keys())
    LINES = list(transmission_info['limits'].keys())
    
    # 时间步长
    dt = 0.25  # 0.25 小时

    # 提取负荷数据
    total_load = {}
    for t in T:
        total_load[t] = sum(nodes_info[j]['non_comp_load_factor'] * load_curve[t] * 2 + \
                            nodes_info[j]['comp_load_factor'] * load_curve[t] for j in NODES)

    # 假设的中长期和实时市场数据 (根据实际情况填充)
    # 这里我们用随机数或合理假设进行填充
    np.random.seed(42)
    P_LT = {g: np.random.uniform(250, 350, params['T']) for g in MY_UNITS}
    Q_LT = {g: my_units_info[g]['capacity'] * 0.5 for g in MY_UNITS} # 假设签订50%容量的中长期合约
    P_RT = {g: np.random.uniform(200, 800, params['T']) for g in MY_UNITS}
    Q_RT = {g: np.zeros(params['T']) for g in MY_UNITS} # 假设实时市场偏差为0，简化模型

    # 对手机组报价策略 (假设按真实成本报价)
    P_bid_opp = {}
    Q_bid_opp = {}
    for i in OPPONENT_UNITS:
        unit_info = opponent_units_info[i]
        P_bid_opp[i] = {}
        Q_bid_opp[i] = {}
        for t in T:
            P_bid_opp[i][t] = [seg['cost'] for seg in unit_info['cost_segments']]
            Q_bid_opp[i][t] = [seg['mw'] for seg in unit_info['cost_segments']]

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining optimization model and variables...")
    
    model = gp.Model("Bilevel_Bidding_Strategy")

    # --- 上层变量 (我方决策) ---
    # 报价决策
    P_bid = model.addVars(MY_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="P_bid", lb=-200, ub=1000)
    
    # 机组运行状态 (补充信息说不考虑，但模型中有，这里保留以保持模型完整性)
    u = model.addVars(MY_UNITS, T, vtype=GRB.BINARY, name="u")
    y = model.addVars(MY_UNITS, T, vtype=GRB.BINARY, name="y")
    z = model.addVars(MY_UNITS, T, vtype=GRB.BINARY, name="z")

    # 计划出力
    q = model.addVars(MY_UNITS, T, vtype=GRB.CONTINUOUS, name="q")
    q_seg = model.addVars(MY_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="q_seg")

    # --- 下层变量 (市场出清结果) ---
    # 所有机组各分段出清电量
    Q_clear_seg = model.addVars(ALL_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="Q_clear_seg")
    # 所有机组总出清电量
    Q_clear = model.addVars(ALL_UNITS, T, vtype=GRB.CONTINUOUS, name="Q_clear")

    # --- 下层对偶变量 (用于KKT条件) ---
    lambda_ = model.addVars(T, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lambda") # 功率平衡约束对偶
    mu_pos = model.addVars(LINES, T, vtype=GRB.CONTINUOUS, name="mu_pos") # 断面约束对偶 (+)
    mu_neg = model.addVars(LINES, T, vtype=GRB.CONTINUOUS, name="mu_neg") # 断面约束对偶 (-)
    # 分段出力上限约束的对偶变量
    nu_my = model.addVars(MY_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="nu_my")
    nu_opp = model.addVars(OPPONENT_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="nu_opp")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    # --- 上层约束 (我方机组) ---
    for g in MY_UNITS:
        unit_info = my_units_info[g]
        for t in T:
            # 初始状态 (t=0)
            u_prev = 1 if t == 0 else u[g, t-1]
            q_prev = unit_info['capacity'] * 0.8 if t == 0 else q[g, t-1] # 假设初始出力80%

            # 运行逻辑 (补充信息说不考虑，但模型中有，这里保留)
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"logic_on_off_{g}_{t}")
            
            # 物理约束 (出力上下限)
            model.addConstr(q[g, t] >= unit_info['p_min'] * u[g, t], name=f"pmin_{g}_{t}")
            model.addConstr(q[g, t] <= unit_info['capacity'] * u[g, t], name=f"pmax_{g}_{t}")
            
            # 出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(10)), name=f"q_seg_sum_{g}_{t}")
            for n in range(10):
                model.addConstr(q_seg[g, t, n] <= unit_info['cost_segments'][n]['mw'], name=f"q_seg_max_{g}_{t}_{n}")

            # 申报价格单调性
            for n in range(9):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_monotonic_{g}_{t}_{n}")

    # --- 下层KKT条件 (替换市场出清模型) ---
    M = 1e5 # 大M用于互补松弛条件线性化
    
    for t in T:
        # 1. 下层原问题约束 (Primal Feasibility)
        # 功率平衡
        model.addConstr(gp.quicksum(Q_clear[i, t] for i in ALL_UNITS) == total_load[t], name=f"power_balance_{t}")
        
        # 机组总出力与分段出力
        for i in ALL_UNITS:
            model.addConstr(Q_clear[i, t] == gp.quicksum(Q_clear_seg[i, t, n] for n in range(10)), name=f"q_clear_sum_{i}_{t}")

        # 分段出力上限
        for g in MY_UNITS:
            for n in range(10):
                # 我方机组的申报容量是其成本段容量
                model.addConstr(Q_clear_seg[g, t, n] <= my_units_info[g]['cost_segments'][n]['mw'], name=f"q_clear_seg_max_my_{g}_{t}_{n}")
        for i in OPPONENT_UNITS:
            for n in range(10):
                model.addConstr(Q_clear_seg[i, t, n] <= Q_bid_opp[i][t][n], name=f"q_clear_seg_max_opp_{i}_{t}_{n}")

        # 输电断面约束
        for l in LINES:
            line_info = transmission_info['limits'][l]
            gsf = transmission_info['gsf'][l]
            
            flow = gp.quicksum(gsf[j] * (gp.quicksum(Q_clear[i, t] for i in ALL_UNITS if all_units_info[i]['node'] == j) - \
                                         (nodes_info[j]['non_comp_load_factor'] * load_curve[t] * 2 + \
                                          nodes_info[j]['comp_load_factor'] * load_curve[t])) for j in NODES)
            
            model.addConstr(flow <= line_info, name=f"line_max_{l}_{t}")
            model.addConstr(flow >= -line_info, name=f"line_min_{l}_{t}")

        # 2. 对偶可行性 (Dual Feasibility)
        for i in ALL_UNITS:
            node_j = all_units_info[i]['node']
            lmp_expr = lambda_[t] + gp.quicksum(transmission_info['gsf'][l][node_j] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
            
            for n in range(10):
                if i in MY_UNITS:
                    # 拉格朗日函数对 Q_clear_seg[g,t,n] 的偏导 = 0
                    model.addConstr(P_bid[i, t, n] - lmp_expr + nu_my[i, t, n] >= 0, name=f"kkt_dual_my_{i}_{t}_{n}")
                else: # i in OPPONENT_UNITS
                    model.addConstr(P_bid_opp[i][t][n] - lmp_expr + nu_opp[i, t, n] >= 0, name=f"kkt_dual_opp_{i}_{t}_{n}")

        # 3. 互补松弛条件 (Complementary Slackness) - 使用大M法线性化
        # 断面约束
        for l in LINES:
            line_info = transmission_info['limits'][l]
            gsf = transmission_info['gsf'][l]
            flow = gp.quicksum(gsf[j] * (gp.quicksum(Q_clear[i, t] for i in ALL_UNITS if all_units_info[i]['node'] == j) - \
                                         (nodes_info[j]['non_comp_load_factor'] * load_curve[t] * 2 + \
                                          nodes_info[j]['comp_load_factor'] * load_curve[t])) for j in NODES)
            
            # mu_pos[l,t] * (F_l^max - flow) = 0
            model.addConstr(line_info - flow <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_mu_pos_1_{l}_{t}")
            model.addConstr(mu_pos[l, t] <= M * model.getVars()[-1], name=f"cs_mu_pos_2_{l}_{t}")
            
            # mu_neg[l,t] * (flow + F_l^max) = 0
            model.addConstr(flow + line_info <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_mu_neg_1_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * model.getVars()[-1], name=f"cs_mu_neg_2_{l}_{t}")

        # 分段出力上限约束
        for g in MY_UNITS:
            for n in range(10):
                # nu_my[g,t,n] * (Q_bid - Q_clear_seg) = 0
                q_bid_val = my_units_info[g]['cost_segments'][n]['mw']
                model.addConstr(q_bid_val - Q_clear_seg[g, t, n] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_nu_my_1_{g}_{t}_{n}")
                model.addConstr(nu_my[g, t, n] <= M * model.getVars()[-1], name=f"cs_nu_my_2_{g}_{t}_{n}")
        
        for i in OPPONENT_UNITS:
            for n in range(10):
                # nu_opp[i,t,n] * (Q_bid_opp - Q_clear_seg) = 0
                q_bid_val = Q_bid_opp[i][t][n]
                model.addConstr(q_bid_val - Q_clear_seg[i, t, n] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_nu_opp_1_{i}_{t}_{n}")
                model.addConstr(nu_opp[i, t, n] <= M * model.getVars()[-1], name=f"cs_nu_opp_2_{i}_{t}_{n}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining the objective function...")

    # 计算各节点LMP
    lmp = {}
    for t in T:
        for j in NODES:
            lmp[j, t] = lambda_[t] + gp.quicksum(transmission_info['gsf'][l][j] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)

    # 计算我方机组出清价格
    P_clear_my = {}
    for g in MY_UNITS:
        node_j = my_units_info[g]['node']
        for t in T:
            P_clear_my[g, t] = lmp[node_j, t]

    # 各部分收益与成本
    pi_LT = gp.quicksum((P_LT[g][t] - P_clear_my[g, t]) * Q_LT[g] for g in MY_UNITS for t in T)
    pi_DA = gp.quicksum(P_clear_my[g, t] * Q_clear[g, t] for g in MY_UNITS for t in T)
    pi_RT = gp.quicksum(P_RT[g][t] * (Q_clear[g, t] - Q_RT[g][t]) for g in MY_UNITS for t in T)
    
    cost_var = gp.quicksum(gp.quicksum(my_units_info[g]['cost_segments'][n]['cost'] * q_seg[g, t, n] for n in range(10)) * dt for g in MY_UNITS for t in T)
    cost_nl = gp.quicksum(my_units_info[g]['no_load_cost'] * u[g, t] * dt for g in MY_UNITS for t in T)
    cost_su = gp.quicksum(my_units_info[g]['startup_cost'] * y[g, t] for g in MY_UNITS for t in T)
    
    total_cost = cost_var + cost_nl + cost_su
    
    # 总利润
    total_profit = pi_LT + pi_DA + pi_RT - total_cost
    
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the model...")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.01) # 设置1%的MIP gap
    model.setParam('TimeLimit', 600) # 设置10分钟求解时间限制
    model.setParam('NonConvex', 2) # 允许求解包含互补松弛条件的非凸二次模型
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Result Output)
    # =============================================================================
    print("6. Outputting results...")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Objective value (Total Profit): {model.ObjVal:.2f}")
        
        results['status'] = 'Success'
        results['total_profit'] = model.ObjVal
        
        # 提取关键结果
        results['my_bids'] = {}
        results['my_cleared_power'] = {}
        results['my_unit_status'] = {}
        results['lmp'] = {}

        for g in MY_UNITS:
            results['my_bids'][g] = pd.DataFrame([[P_bid[g, t, n].X for n in range(10)] for t in T])
            results['my_cleared_power'][g] = pd.Series([Q_clear[g, t].X for t in T])
            results['my_unit_status'][g] = pd.Series([u[g, t].X for t in T])

        lmp_df = pd.DataFrame(index=T, columns=NODES)
        for t in T:
            for j in NODES:
                lmp_df.loc[t, j] = lmp[j, t].getValue()
        results['lmp'] = lmp_df

        # 打印第一个机组在第一个时段的报价
        g_sample = MY_UNITS[0]
        print(f"\n--- Sample Result for Unit {g_sample} at t=0 ---")
        print("Bid Prices:")
        for n in range(10):
            print(f"  Segment {n+1}: {P_bid[g_sample, 0, n].X:.2f} Yuan/MWh")
        print(f"Total Cleared Power: {Q_clear[g_sample, 0].X:.2f} MW")
        print(f"Node {my_units_info[g_sample]['node']} LMP: {lmp[my_units_info[g_sample]['node'], 0].getValue():.2f} Yuan/MWh")

    else:
        print(f"Optimization failed with status: {model.status}")
        results['status'] = 'Failure'

    # =============================================================================
    # 7. 绘图 (Plotting)
    # =============================================================================
    if results['status'] == 'Success':
        print("7. Plotting results...")
        
        # 生成时间轴
        time_index = [datetime(2023, 1, 1, 0, 0) + timedelta(minutes=15*t) for t in T]

        # 图1: 我方机组中标电量 vs 所在节点电价
        fig, axes = plt.subplots(len(MY_UNITS), 1, figsize=(15, 5 * len(MY_UNITS)), sharex=True)
        if len(MY_UNITS) == 1: axes = [axes] # 保证axes是可迭代的
        
        for i, g in enumerate(MY_UNITS):
            ax1 = axes[i]
            ax2 = ax1.twinx()
            
            node_j = my_units_info[g]['node']
            
            # 绘制中标电量
            ax1.bar(time_index, results['my_cleared_power'][g], width=0.01, color='skyblue', label=f'Unit {g} Cleared Power (MW)')
            ax1.set_ylabel('Cleared Power (MW)', color='skyblue')
            ax1.tick_params(axis='y', labelcolor='skyblue')
            ax1.set_ylim(0, my_units_info[g]['capacity'] * 1.1)

            # 绘制节点电价
            ax2.plot(time_index, results['lmp'][node_j], color='red', linestyle='-', marker='.', markersize=3, label=f'Node {node_j} LMP (Yuan/MWh)')
            ax2.set_ylabel('LMP (Yuan/MWh)', color='red')
            ax2.tick_params(axis='y', labelcolor='red')
            
            ax1.set_title(f'Cleared Power and Nodal Price for Unit {g}')
            ax1.grid(True, linestyle='--', alpha=0.6)
            
        plt.xlabel('Time')
        fig.tight_layout()
        plt.show()

        # 图2: 所有节点电价对比
        plt.figure(figsize=(15, 7))
        for j in NODES:
            plt.plot(time_index, results['lmp'][j], label=f'Node {j} LMP', marker='.', markersize=2)
        
        plt.title('Locational Marginal Prices (LMP) at All Nodes')
        plt.xlabel('Time')
        plt.ylabel('LMP (Yuan/MWh)')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()

    return results

if __name__ == '__main__':
    # =============================================================================
    # 模拟边界条件输入
    # =============================================================================
    # 定义机组成本分段结构
    def create_cost_segments(capacity, costs):
        segments = []
        num_segments = len(costs)
        # 第一个分段特殊处理
        if capacity == 300:
            mw_per_seg = [150] + [16.67] * 9
        elif capacity == 600:
            mw_per_seg = [300] + [33.33] * 9
        elif capacity == 100:
            mw_per_seg = [50] + [5.56] * 9
        else: # 非竞赛机组的通用逻辑
            mw_per_seg = [capacity / num_segments] * num_segments

        for i in range(num_segments):
            segments.append({'mw': mw_per_seg[i], 'cost': costs[i]})
        return segments

    # 我方机组 (假设为节点4的发电公司)
    my_units_data = {
        'C4_1': {'type': 'coal', 'capacity': 300, 'node': 4, 'p_min': 150, 'no_load_cost': 80, 'startup_cost': 450000,
                 'cost_segments': create_cost_segments(300, [280, 300, 320, 340, 360, 380, 400, 420, 440, 460])},
        'C4_2': {'type': 'coal', 'capacity': 600, 'node': 4, 'p_min': 300, 'no_load_cost': 100, 'startup_cost': 600000,
                 'cost_segments': create_cost_segments(600, [230, 250, 270, 290, 310, 330, 350, 370, 390, 410])},
        'G4_1': {'type': 'gas', 'capacity': 100, 'node': 5, 'p_min': 50, 'no_load_cost': 50, 'startup_cost': 50000,
                 'cost_segments': create_cost_segments(100, [550, 570, 590, 610, 630, 650, 670, 690, 710, 730])}
    }

    # 对手机组 (4个对手)
    opponent_units_data = {}
    opp_nodes = {1:1, 2:2, 3:3, 5:2} # 队伍1在节点1，队伍2、5在节点2，队伍3在节点3
    for team_id in [1, 2, 3, 5]:
        node_id = opp_nodes[team_id]
        opponent_units_data[f'C{team_id}_1'] = {'type': 'coal', 'capacity': 300, 'node': node_id, 'p_min': 150, 'cost_segments': create_cost_segments(300, [280, 300, 320, 340, 360, 380, 400, 420, 440, 460])}
        opponent_units_data[f'C{team_id}_2'] = {'type': 'coal', 'capacity': 600, 'node': node_id, 'p_min': 300, 'cost_segments': create_cost_segments(600, [230, 250, 270, 290, 310, 330, 350, 370, 390, 410])}
        opponent_units_data[f'G{team_id}_1'] = {'type': 'gas', 'capacity': 100, 'node': 5, 'p_min': 50, 'cost_segments': create_cost_segments(100, [550, 570, 590, 610, 630, 650, 670, 690, 710, 730])}

    # 非竞赛机组 (简化表示)
    non_comp_units = {
        'NC_C1': {'type': 'coal', 'capacity': 3010, 'node': 1, 'p_min': 1500, 'cost_segments': create_cost_segments(3010, np.linspace(200, 400, 10))},
        'NC_C2': {'type': 'coal', 'capacity': 3910, 'node': 2, 'p_min': 1900, 'cost_segments': create_cost_segments(3910, np.linspace(200, 400, 10))},
        'NC_C3': {'type': 'coal', 'capacity': 3120, 'node': 3, 'p_min': 1500, 'cost_segments': create_cost_segments(3120, np.linspace(200, 400, 10))},
        'NC_C4': {'type': 'coal', 'capacity': 3010, 'node': 4, 'p_min': 1500, 'cost_segments': create_cost_segments(3010, np.linspace(200, 400, 10))},
        'NC_C5': {'type': 'coal', 'capacity': 2000, 'node': 5, 'p_min': 1000, 'cost_segments': create_cost_segments(2000, np.linspace(200, 400, 10))},
    }
    opponent_units_data.update(non_comp_units)
    
    all_units_data = {**my_units_data, **opponent_units_data}

    # 节点信息
    nodes_data = {
        1: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        2: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        3: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        4: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        5: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
    }

    # 断面信息
    transmission_data = {
        'limits': {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        'gsf': {
            '1-2': {1: 0.365435, 2: -0.17845, 3: 0.114856, 4: 0.002083, 5: 0},
            '3-1': {1: -0.48744, 2: -0.16137, 3: 0.134451, 4: -0.00255, 5: 0.003625},
            '4-1': {1: -0.14419, 2: -0.01784, 3: -0.02017, 4: 0.00474, 5: -0.00288},
            '4-2': {1: -0.36583, 2: -0.81848, 3: -0.11501, 4: -0.00211, 5: 0},
            '4-3': {1: -0.48757, 2: -0.1616, 3: -0.86251, 4: -0.00274, 5: 0.003655}, # Corrected typo from ..86251
            '4-5': {1: 0, 2: 0, 3: 0, 4: 0, 5: -0.99645}
        }
    }

    # 负荷曲线
    load_data = [
        797.1276, 793.894, 786.5441, 774.7282, 771.7163, 764.1612, 755.2444, 757.24,
        750.6881, 746.6748, 743.7327, 740.6529, 738.7653, 735.6136, 739.1668, 736.0828,
        734.3405, 736.9103, 736.2777, 738.1591, 743.4193, 751.6267, 760.6268, 766.8515,
        786.4654, 799.9669, 825.3609, 846.731, 869.0839, 900.5043, 926.2074, 950.9055,
        964.6518, 981.7484, 989.1703, 988.0574, 993.7503, 995.5525, 998.9463, 995.712,
        1000.257, 997.7708, 991.2205, 960.2665, 945.1954, 921.7768, 905.2902, 907.3183,
        923.2239, 941.8349, 955.6689, 955.5683, 955.5588, 952.1439, 959.0636, 952.4401,
        953.577, 958.952, 959.7296, 953.7838, 965.9529, 962.8362, 977.3198, 979.2609,
        992.9179, 985.7811, 990.2856, 968.8051, 967.4703, 968.4291, 978.0475, 975.6211,
        969.696, 971.2895, 966.944, 967.733, 962.0304, 951.7896, 955.1929, 942.8567,
        944.5985, 939.5265, 940.9933, 933.0049, 930.7312, 920.7206, 911.1244, 904.355,
        908.3428, 890.4441, 876.6101, 862.199, 844.1612, 826.3678, 816.5604, 803.965
    ]

    # 组合成最终的边界条件字典
    boundary_conditions_input = {
        'my_units': my_units_data,
        'opponent_units': opponent_units_data,
        'all_units': all_units_data,
        'nodes': nodes_data,
        'transmission': transmission_data,
        'load_curve': load_data,
        'params': {'T': 96}
    }

    # 调用主函数求解
    final_results = solve_bidding_strategy(boundary_conditions_input)
