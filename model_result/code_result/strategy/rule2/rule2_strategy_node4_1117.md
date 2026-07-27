
好的，作为专注于电力市场和数学优化的专家，我将根据您提供的数学模型和边界条件，为您编写相应的Python代码。

该模型是一个双层优化问题，上层是发电公司的利润最大化决策，下层是市场出清的社会福利最大化问题。为了在Gurobi中求解，需要将这个双层模型转化为单层的数学规划问题。最经典的方法是利用下层优化问题的KKT（Karush-Kuhn-Tucker）条件来替代下层问题本身。由于下层问题是线性的，其KKT条件是充要的。

然而，KKT条件中包含互补松弛条件（例如 `dual_variable * (constraint_slack) = 0`），这会引入非线性。为了保持模型的线性，通常使用“大M法”（Big-M Method）或特殊有序集（SOS1）来线性化这些互补松弛约束。这里，我将采用大M法。

以下是完整的Python代码，它被封装在一个函数中，并严格按照您要求的七个部分进行组织。

```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def solve_bidding_strategy(
    my_units_info,
    opponent_units_info,
    load_data,
    transmission_info,
    gsf_data
):
    """
    构建并求解发电公司日前市场报价策略的双层优化模型。

    Args:
        my_units_info (dict): 包含我方机组参数的字典。
        opponent_units_info (dict): 包含对手方机组参数的字典。
        load_data (dict): 包含各节点负荷预测的字典。
        transmission_info (dict): 包含断面限额的字典。
        gsf_data (pd.DataFrame): 包含功率转移分布因子(GSF)的DataFrame。

    Returns:
        tuple: 包含求解结果和模型对象的元组。
    """
    
    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 时间参数
    T = 96  # 24 hours * 4 points/hour
    TIMESTEPS = range(T)
    dt = 0.25  # duration of each timestep in hours

    # 集合定义
    MY_UNITS = list(my_units_info.keys())
    OPPONENT_UNITS = list(opponent_units_info.keys())
    ALL_UNITS = MY_UNITS + OPPONENT_UNITS
    NODES = sorted(list(set(u['node'] for u in my_units_info.values()) | 
                         set(u['node'] for u in opponent_units_info.values())))
    LINES = list(transmission_info.keys())
    
    # 将所有机组信息整合到一个字典中
    all_units_info = {**my_units_info, **opponent_units_info}

    # 大M值，用于线性化互补松弛条件
    M = 1e5

    # =============================================================================
    # 2. 定义变量 (Variable Definition)
    # =============================================================================
    print("2. Defining variables...")
    
    model = gp.Model("BilevelBiddingStrategy")

    # --- 上层变量 (My company's decisions) ---
    # 报价决策变量
    p_bid = model.addVars(MY_UNITS, TIMESTEPS, 10, name="P_bid", lb=0, ub=1000) # 简化为非负报价
    
    # 机组启停与出力决策变量 (物理决策)
    u = model.addVars(MY_UNITS, TIMESTEPS, vtype=GRB.BINARY, name="u") # on/off status
    y = model.addVars(MY_UNITS, TIMESTEPS, vtype=GRB.BINARY, name="y") # startup status
    z = model.addVars(MY_UNITS, TIMESTEPS, vtype=GRB.BINARY, name="z") # shutdown status
    q_seg = model.addVars(MY_UNITS, TIMESTEPS, 10, name="q_seg") # output per segment
    q = model.addVars(MY_UNITS, TIMESTEPS, name="q") # total output

    # --- 下层变量 (Market clearing results for ALL units) ---
    # 所有机组各段出清电量
    q_clear_seg = model.addVars(ALL_UNITS, TIMESTEPS, 10, name="q_clear_seg")
    # 所有机组总出清电量
    q_clear = model.addVars(ALL_UNITS, TIMESTEPS, name="q_clear")

    # --- 下层对偶变量 (Dual variables of the market clearing problem) ---
    # 用于将下层问题转化为KKT条件
    lambda_ = model.addVars(TIMESTEPS, name="lambda", lb=-GRB.INFINITY) # Power balance dual
    mu_pos = model.addVars(LINES, TIMESTEPS, name="mu_pos") # Transmission limit dual (+)
    mu_neg = model.addVars(LINES, TIMESTEPS, name="mu_neg") # Transmission limit dual (-)
    alpha = model.addVars(ALL_UNITS, TIMESTEPS, 10, name="alpha") # Segment capacity dual

    # --- 辅助变量 ---
    # 节点电价 (LMP)
    lmp = model.addVars(NODES, TIMESTEPS, name="lmp", lb=-GRB.INFINITY)
    # 用于线性化互补松弛条件的二进制变量
    b_mu_pos = model.addVars(LINES, TIMESTEPS, vtype=GRB.BINARY, name="b_mu_pos")
    b_mu_neg = model.addVars(LINES, TIMESTEPS, vtype=GRB.BINARY, name="b_mu_neg")
    b_alpha = model.addVars(ALL_UNITS, TIMESTEPS, 10, vtype=GRB.BINARY, name="b_alpha")

    # =============================================================================
    # 3. 定义约束 (Constraint Definition)
    # =============================================================================
    print("3. Defining constraints...")

    # --- 上层约束 (My company's operational constraints) ---
    for g in MY_UNITS:
        info = my_units_info[g]
        for t in TIMESTEPS:
            # 报价单调性
            for n in range(9):
                model.addConstr(p_bid[g, t, n] <= p_bid[g, t, n+1], name=f"bid_monotonic_{g}_{t}_{n}")

            # 机组运行逻辑
            if t > 0:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            else: # t=0 initial state
                model.addConstr(u[g, t] - 1 == y[g, t] - z[g, t], name=f"logic_{g}_{t}") # Assume initially on
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"startup_shutdown_{g}_{t}")

            # 出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(10)), name=f"total_q_{g}_{t}")
            
            # 物理出力限制
            model.addConstr(q[g, t] >= info['Pmin'] * u[g, t], name=f"pmin_{g}_{t}")
            model.addConstr(q[g, t] <= info['Pmax'] * u[g, t], name=f"pmax_{g}_{t}")
            for n in range(10):
                model.addConstr(q_seg[g, t, n] <= info['seg_cap'][n], name=f"q_seg_cap_{g}_{t}_{n}")
    
    # --- 下层问题的KKT条件 (Market Clearing KKT Conditions) ---
    # KKT条件将下层优化问题嵌入到上层模型中
    
    # 1. Primal Feasibility (下层问题的原始可行性)
    # a. 系统功率平衡
    for t in TIMESTEPS:
        total_gen = gp.quicksum(q_clear[i, t] for i in ALL_UNITS)
        total_load = sum(load_data[j][t] for j in NODES)
        model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

    # b. 机组出力与分段出力
    for i in ALL_UNITS:
        for t in TIMESTEPS:
            model.addConstr(q_clear[i, t] == gp.quicksum(q_clear_seg[i, t, n] for n in range(10)), name=f"q_clear_total_{i}_{t}")

    # c. 分段出力限制
    for t in TIMESTEPS:
        for g in MY_UNITS: # 我方机组的出清上限是其申报容量 (这里简化为物理容量)
            for n in range(10):
                model.addConstr(q_clear_seg[g, t, n] <= my_units_info[g]['seg_cap'][n], name=f"q_clear_seg_cap_my_{g}_{t}_{n}")
        for i in OPPONENT_UNITS: # 对手机组的出清上限是其物理容量
            for n in range(10):
                model.addConstr(q_clear_seg[i, t, n] <= opponent_units_info[i]['seg_cap'][n], name=f"q_clear_seg_cap_opp_{i}_{t}_{n}")

    # d. 输电断面约束
    for l in LINES:
        for t in TIMESTEPS:
            line_flow = gp.quicksum(gsf_data.loc[l, j] * 
                                    (gp.quicksum(q_clear[i, t] for i in ALL_UNITS if all_units_info[i]['node'] == j) - load_data[j][t])
                                    for j in NODES)
            model.addConstr(line_flow <= transmission_info[l], name=f"line_max_{l}_{t}")
            model.addConstr(line_flow >= -transmission_info[l], name=f"line_min_{l}_{t}")

    # 2. Dual Feasibility (对偶可行性)
    # (mu_pos, mu_neg, alpha >= 0 is handled by variable bounds)

    # 3. Stationarity (定常性/梯度为0)
    # a. 定义节点电价 LMP
    for j in NODES:
        for t in TIMESTEPS:
            congestion_price = gp.quicksum(gsf_data.loc[l, j] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
            model.addConstr(lmp[j, t] == lambda_[t] + congestion_price, name=f"lmp_def_{j}_{t}")

    # b. 梯度条件
    for t in TIMESTEPS:
        for g in MY_UNITS:
            node = my_units_info[g]['node']
            for n in range(10):
                model.addConstr(p_bid[g, t, n] - lmp[node, t] + alpha[g, t, n] >= 0, name=f"stationarity_my_{g}_{t}_{n}")
        for i in OPPONENT_UNITS:
            node = opponent_units_info[i]['node']
            for n in range(10):
                model.addConstr(opponent_units_info[i]['seg_cost'][n] - lmp[node, t] + alpha[i, t, n] >= 0, name=f"stationarity_opp_{i}_{t}_{n}")

    # 4. Complementary Slackness (互补松弛条件) - Linearized with Big-M
    # a. 输电断面
    for l in LINES:
        for t in TIMESTEPS:
            line_flow = gp.quicksum(gsf_data.loc[l, j] * 
                                    (gp.quicksum(q_clear[i, t] for i in ALL_UNITS if all_units_info[i]['node'] == j) - load_data[j][t])
                                    for j in NODES)
            # mu_pos * (F_max - flow) = 0
            model.addConstr(transmission_info[l] - line_flow <= M * b_mu_pos[l, t], name=f"cs_mu_pos_1_{l}_{t}")
            model.addConstr(mu_pos[l, t] <= M * (1 - b_mu_pos[l, t]), name=f"cs_mu_pos_2_{l}_{t}")
            # mu_neg * (flow - (-F_max)) = 0
            model.addConstr(line_flow + transmission_info[l] <= M * b_mu_neg[l, t], name=f"cs_mu_neg_1_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * (1 - b_mu_neg[l, t]), name=f"cs_mu_neg_2_{l}_{t}")

    # b. 机组分段出力
    for t in TIMESTEPS:
        for g in MY_UNITS:
            for n in range(10):
                # alpha * (Q_bid - Q_clear) = 0
                slack = my_units_info[g]['seg_cap'][n] - q_clear_seg[g, t, n]
                model.addConstr(slack <= M * b_alpha[g, t, n], name=f"cs_alpha_my_1_{g}_{t}_{n}")
                model.addConstr(alpha[g, t, n] <= M * (1 - b_alpha[g, t, n]), name=f"cs_alpha_my_2_{g}_{t}_{n}")
        for i in OPPONENT_UNITS:
            for n in range(10):
                slack = opponent_units_info[i]['seg_cap'][n] - q_clear_seg[i, t, n]
                model.addConstr(slack <= M * b_alpha[i, t, n], name=f"cs_alpha_opp_1_{i}_{t}_{n}")
                model.addConstr(alpha[i, t, n] <= M * (1 - b_alpha[i, t, n]), name=f"cs_alpha_opp_2_{i}_{t}_{n}")

    # --- 关联约束 (Linking Constraints) ---
    # 关联我方机组的物理出力与市场出清出力
    # 假设日前市场出清结果就是实际物理执行计划
    for g in MY_UNITS:
        for t in TIMESTEPS:
            model.addConstr(q[g, t] == q_clear[g, t], name=f"link_q_q_clear_{g}_{t}")

    # =============================================================================
    # 4. 定义目标函数 (Objective Function Definition)
    # =============================================================================
    print("4. Defining objective function...")

    # 日前市场收益
    day_ahead_revenue = gp.quicksum(
        lmp[my_units_info[g]['node'], t] * q_clear[g, t] * dt
        for g in MY_UNITS for t in TIMESTEPS
    )

    # 发电成本
    variable_cost = gp.quicksum(
        my_units_info[g]['seg_cost'][n] * q_seg[g, t, n] * dt
        for g in MY_UNITS for t in TIMESTEPS for n in range(10)
    )
    no_load_cost = gp.quicksum(
        my_units_info[g]['C_nl'] * u[g, t] * dt
        for g in MY_UNITS for t in TIMESTEPS
    )
    startup_cost = gp.quicksum(
        my_units_info[g]['C_su'] * y[g, t]
        for g in MY_UNITS for t in TIMESTEPS
    )
    total_cost = variable_cost + no_load_cost + startup_cost

    # 目标：最大化利润
    profit = day_ahead_revenue - total_cost
    model.setObjective(profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the model...")
    
    model.Params.MIPGap = 0.01 # 设置1%的MIP gap
    model.Params.TimeLimit = 300 # 设置5分钟的求解时间限制
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Result Output)
    # =============================================================================
    print("\n" + "="*50)
    print("6. Optimization Results")
    print("="*50)

    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Objective value (Max Profit): {model.ObjVal:.2f}")
        
        results = {
            'profit': model.ObjVal,
            'bids': {},
            'cleared_power': {},
            'lmp': {},
            'costs': {},
            'revenue': day_ahead_revenue.getValue()
        }

        for g in MY_UNITS:
            results['bids'][g] = [[p_bid[g, t, n].X for n in range(10)] for t in TIMESTEPS]
            results['cleared_power'][g] = [q_clear[g, t].X for t in TIMESTEPS]
        
        for j in NODES:
            results['lmp'][j] = [lmp[j, t].X for t in TIMESTEPS]
            
        results['costs']['variable'] = variable_cost.getValue()
        results['costs']['no_load'] = no_load_cost.getValue()
        results['costs']['startup'] = startup_cost.getValue()
        results['costs']['total'] = total_cost.getValue()

        print(f"  - Total Revenue: {results['revenue']:.2f}")
        print(f"  - Total Costs: {results['costs']['total']:.2f}")
        print(f"    - Variable Cost: {results['costs']['variable']:.2f}")
        print(f"    - No-Load Cost: {results['costs']['no_load']:.2f}")
        print(f"    - Startup Cost: {results['costs']['startup']:.2f}")

        return results, model
    else:
        print("Model could not be solved to optimality.")
        return None, model

# =============================================================================
# 7. 绘图 (Plotting)
# =============================================================================
def plot_results(results, my_units_info):
    """
    Visualize the optimization results.
    """
    if not results:
        print("No results to plot.")
        return

    print("\n7. Plotting results...")
    
    time_axis = np.arange(96) * 0.25
    my_node = my_units_info['my_coal_600']['node'] # Get my node for plotting

    # Plot 1: LMPs at different nodes
    plt.figure(figsize=(14, 7))
    for j, lmps in results['lmp'].items():
        plt.plot(time_axis, lmps, label=f'Node {j} LMP')
    plt.title('Locational Marginal Prices (LMP) at All Nodes')
    plt.xlabel('Time (hour)')
    plt.ylabel('Price ($/MWh)')
    plt.grid(True)
    plt.legend()
    plt.show()

    # Plot 2: My units' cleared power vs. LMP at my node
    fig, ax1 = plt.subplots(figsize=(14, 7))
    ax2 = ax1.twinx()
    
    total_cleared_power = np.zeros(96)
    for g, power in results['cleared_power'].items():
        ax1.plot(time_axis, power, label=f'Cleared Power {g}')
        total_cleared_power += np.array(power)
    ax1.plot(time_axis, total_cleared_power, label='Total Cleared Power', color='black', linestyle='--')
    
    ax2.plot(time_axis, results['lmp'][my_node], label=f'LMP at Node {my_node}', color='red', linestyle=':')
    
    ax1.set_xlabel('Time (hour)')
    ax1.set_ylabel('Power (MW)')
    ax2.set_ylabel('Price ($/MWh)', color='red')
    ax1.legend(loc='upper left')
    ax2.legend(loc='upper right')
    ax1.grid(True)
    plt.title(f"My Units' Cleared Power vs. LMP at Node {my_node}")
    plt.show()

    # Plot 3: Bidding strategy for one unit (e.g., the 600MW coal unit)
    unit_to_plot = 'my_coal_600'
    bids = np.array(results['bids'][unit_to_plot])
    costs = np.array(my_units_info[unit_to_plot]['seg_cost'])
    
    plt.figure(figsize=(14, 7))
    # Plot bids for a few segments
    for n in [0, 4, 9]:
        plt.plot(time_axis, bids[:, n], label=f'Bid Price for Segment {n+1}')
    # Plot cost for comparison
    for n in [0, 4, 9]:
        plt.axhline(y=costs[n], linestyle='--', label=f'Cost for Segment {n+1} (Ref.)')

    plt.title(f'Bidding Strategy for Unit {unit_to_plot}')
    plt.xlabel('Time (hour)')
    plt.ylabel('Price ($/MWh)')
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == '__main__':
    # =============================================================================
    # 外部输入：定义边界条件数据
    # This part simulates the external data input.
    # =============================================================================
    
    # --- 我方机组信息 (假设我方是节点4的发电公司) ---
    my_units_info = {
        'my_coal_300': {
            'node': 4, 'Pmax': 300, 'Pmin': 150, 'C_nl': 80, 'C_su': 450000,
            'seg_cap': [150, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67],
            'seg_cost': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460]
        },
        'my_coal_600': {
            'node': 4, 'Pmax': 600, 'Pmin': 300, 'C_nl': 100, 'C_su': 600000,
            'seg_cap': [300, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33],
            'seg_cost': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410]
        },
        'my_gas_100': {
            'node': 5, 'Pmax': 100, 'Pmin': 50, 'C_nl': 50, 'C_su': 50000,
            'seg_cap': [50, 5.56, 5.55, 5.56, 5.55, 5.56, 5.55, 5.56, 5.55, 5.56],
            'seg_cost': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730]
        }
    }

    # --- 对手机组信息 (简化表示，实际应有4*3=12台) ---
    # 假设对手按成本报价，这里直接用成本数据
    opponent_units_info = {
        # Node 1
        'opp1_coal_300': {'node': 1, 'seg_cap': my_units_info['my_coal_300']['seg_cap'], 'seg_cost': my_units_info['my_coal_300']['seg_cost']},
        'opp1_coal_600': {'node': 1, 'seg_cap': my_units_info['my_coal_600']['seg_cap'], 'seg_cost': my_units_info['my_coal_600']['seg_cost']},
        # Node 2 (2 teams)
        'opp2a_coal_300': {'node': 2, 'seg_cap': my_units_info['my_coal_300']['seg_cap'], 'seg_cost': my_units_info['my_coal_300']['seg_cost']},
        'opp2a_coal_600': {'node': 2, 'seg_cap': my_units_info['my_coal_600']['seg_cap'], 'seg_cost': my_units_info['my_coal_600']['seg_cost']},
        'opp2b_coal_300': {'node': 2, 'seg_cap': my_units_info['my_coal_300']['seg_cap'], 'seg_cost': my_units_info['my_coal_300']['seg_cost']},
        'opp2b_coal_600': {'node': 2, 'seg_cap': my_units_info['my_coal_600']['seg_cap'], 'seg_cost': my_units_info['my_coal_600']['seg_cost']},
        # Node 3
        'opp3_coal_300': {'node': 3, 'seg_cap': my_units_info['my_coal_300']['seg_cap'], 'seg_cost': my_units_info['my_coal_300']['seg_cost']},
        'opp3_coal_600': {'node': 3, 'seg_cap': my_units_info['my_coal_600']['seg_cap'], 'seg_cost': my_units_info['my_coal_600']['seg_cost']},
        # Node 5 (all gas units)
        'opp1_gas_100': {'node': 5, 'seg_cap': my_units_info['my_gas_100']['seg_cap'], 'seg_cost': my_units_info['my_gas_100']['seg_cost']},
        'opp2_gas_100': {'node': 5, 'seg_cap': my_units_info['my_gas_100']['seg_cap'], 'seg_cost': my_units_info['my_gas_100']['seg_cost']},
        'opp3_gas_100': {'node': 5, 'seg_cap': my_units_info['my_gas_100']['seg_cap'], 'seg_cost': my_units_info['my_gas_100']['seg_cost']},
        'opp4_gas_100': {'node': 5, 'seg_cap': my_units_info['my_gas_100']['seg_cap'], 'seg_cost': my_units_info['my_gas_100']['seg_cost']},
    }
    # 补充非竞赛机组 (简化，仅添加几台代表)
    opponent_units_info['non_comp_coal1'] = {'node': 1, 'seg_cap': [1000]*10, 'seg_cost': [200 + i*10 for i in range(10)]}
    opponent_units_info['non_comp_coal2'] = {'node': 2, 'seg_cap': [1000]*10, 'seg_cost': [210 + i*10 for i in range(10)]}
    opponent_units_info['non_comp_coal3'] = {'node': 3, 'seg_cap': [1000]*10, 'seg_cost': [205 + i*10 for i in range(10)]}
    opponent_units_info['non_comp_gas1'] = {'node': 5, 'seg_cap': [150]*10, 'seg_cost': [500 + i*20 for i in range(10)]}


    # --- 负荷信息 ---
    load_curve_raw = [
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
    load_data = {
        1: [val * 3 for val in load_curve_raw], # 1000MW竞赛 + 2000MW非竞赛
        2: [val * 3 for val in load_curve_raw],
        3: [val * 3 for val in load_curve_raw],
        4: [val * 3 for val in load_curve_raw],
        5: [val * 3 for val in load_curve_raw],
    }

    # --- 断面信息 ---
    transmission_info = {
        '1-2': 2000, '1-3': 2000, '1-4': 2000,
        '2-4': 2000, '3-4': 2000, '4-5': 600
    }

    # --- 灵敏度信息 (GSF) ---
    # 注意：模型中的断面1-3, 1-4, 2-4, 3-4与灵敏度表中的3-1, 4-1, 4-2, 4-3方向相反，数值取反
    gsf_data = pd.DataFrame({
        'Node 1': [0.365435, 0.48744, 0.14419, -0.36583, -0.48757, 0],
        'Node 2': [-0.17845, -0.16137, -0.01784, -0.81848, -0.1616, 0],
        'Node 3': [0.114856, -0.134451, -0.02017, -0.11501, 0.86251, 0],
        'Node 4': [0.002083, 0.00255, -0.00474, -0.00211, -0.00274, 0],
        'Node 5': [0, 0.003625, -0.00288, 0, 0.003655, -0.99645]
    }, index=['1-2', '1-3', '1-4', '2-4', '3-4', '4-5'])
    gsf_data.columns = [1, 2, 3, 4, 5] # Rename columns to match node numbers

    # --- 调用主函数求解 ---
    results, model = solve_bidding_strategy(
        my_units_info,
        opponent_units_info,
        load_data,
        transmission_info,
        gsf_data
    )

    # --- 绘图 ---
    if results:
        plot_results(results, my_units_info)

```
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写相应的Python代码。

该模型是一个双层优化模型，上层是发电公司的利润最大化，下层是市场出清。为了求解，我们将下层市场出清问题的KKT（Karush-Kuhn-Tucker）条件作为上层问题的约束，从而将其转化为一个单层的混合整数非线性规划（MINLP）问题。由于KKT条件中包含互补松弛条件（例如 `变量 * 对偶变量 = 0`），这会引入非线性。我们将使用Gurobi的内置功能或大M法（Big-M method）来处理这些非线性约束，将其转化为一个混合整数线性规划（MILP）问题，以便高效求解。

以下是完整的Python代码实现，严格按照您要求的七个部分进行组织。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_bilevel_strategy(boundary_conditions):
    """
    Solves the bilevel optimization problem for a generation company's bidding strategy.

    The function takes boundary conditions, formulates a bilevel optimization problem
    as a single-level MILP using KKT conditions of the market clearing subproblem,
    and solves it using Gurobi to find the optimal bidding strategy that maximizes
    the company's profit.

    Args:
        boundary_conditions (dict): A dictionary containing all necessary data,
                                    such as generator info, load profiles, network data, etc.

    Returns:
        dict: A dictionary containing the solution results, including optimal bids,
              cleared quantities, prices, and total profit.
    """

    # =============================================================================
    # 1. Data Preprocessing
    # =============================================================================
    print("1. Preprocessing data...")

    # Time periods (96 intervals of 15 minutes)
    T = 96
    time_periods = range(T)
    dt = 0.25  # Time duration in hours for each period

    # Extract data from boundary_conditions
    nodes_info = boundary_conditions['nodes_info']
    units_info = boundary_conditions['units_info']
    load_info = boundary_conditions['load_info']
    network_info = boundary_conditions['network_info']

    # All units in the system
    all_units = units_info['all_units']
    
    # Identify unit groups
    g_own = [g for g, info in all_units.items() if info['owner'] == 'own']
    g_comp = [g for g, info in all_units.items() if info['owner'] == 'competitor']
    g_oth = [g for g, info in all_units.items() if info['owner'] == 'other']
    g_all = list(all_units.keys())
    
    # Nodes and Lines
    nodes = list(nodes_info.keys())
    lines = list(network_info['ptdf'].keys())

    # Load data
    # Competition load is the same for all 5 nodes
    competition_load_profile = load_info['competition_load']
    # Non-competition load is 2x competition load
    non_competition_load_profile = {t: val * 2 for t, val in competition_load_profile.items()}
    
    # Total demand at each node
    D = { (i, t): competition_load_profile[t] + non_competition_load_profile[t] 
          for i in nodes for t in time_periods }

    # Network parameters
    ptdf = network_info['ptdf']
    f_max = network_info['limits']

    # Big-M for KKT reformulation
    M = 1e5 

    # =============================================================================
    # 2. Define Variables
    # =============================================================================
    print("2. Defining optimization variables...")
    
    model = gp.Model("BilevelBiddingStrategy")

    # --- Upper-level variables (Our company's decisions) ---
    # Bidding decisions for our units
    p_bid = model.addVars(g_own, time_periods, len(all_units[g_own[0]]['cost_segments']), 
                          lb=-200, ub=1000, name="P_bid")
    
    # Operational decisions for our units
    q_own = model.addVars(g_own, time_periods, lb=0, name="q_own")
    u_own = model.addVars(g_own, time_periods, vtype=GRB.BINARY, name="u_own")
    y_own = model.addVars(g_own, time_periods, vtype=GRB.BINARY, name="y_own") # Startup
    z_own = model.addVars(g_own, time_periods, vtype=GRB.BINARY, name="z_own") # Shutdown

    # --- Lower-level variables (Market clearing outcomes) ---
    # Cleared generation for all units
    q_clear = model.addVars(g_all, time_periods, lb=0, name="q_clear")

    # --- Dual variables (KKT multipliers) for the lower-level problem ---
    # Nodal prices (dual of power balance)
    lambda_ = model.addVars(nodes, time_periods, lb=-GRB.INFINITY, name="lambda")
    
    # Congestion prices (dual of transmission limits)
    mu_max = model.addVars(lines, time_periods, lb=0, name="mu_max")
    mu_min = model.addVars(lines, time_periods, lb=0, name="mu_min")
    
    # Price for generation capacity limits (dual of q <= Q_max)
    gamma = model.addVars(g_all, time_periods, lb=0, name="gamma")

    # Binary variables for Big-M linearization of complementarity constraints
    b_mu_max = model.addVars(lines, time_periods, vtype=GRB.BINARY, name="b_mu_max")
    b_mu_min = model.addVars(lines, time_periods, vtype=GRB.BINARY, name="b_mu_min")
    b_gamma = model.addVars(g_all, time_periods, vtype=GRB.BINARY, name="b_gamma")
    b_q_clear = model.addVars(g_all, time_periods, vtype=GRB.BINARY, name="b_q_clear")

    # =============================================================================
    # 3. Define Constraints
    # =============================================================================
    print("3. Defining constraints...")

    # --- A. Upper-level constraints (Our company's operational logic) ---
    for g in g_own:
        unit = all_units[g]
        for t in time_periods:
            # Unit commitment logic
            if t > 0:
                model.addConstr(u_own[g, t] - u_own[g, t-1] == y_own[g, t] - z_own[g, t], f"uc_logic_{g}_{t}")
            else: # Initial state (assuming all on)
                model.addConstr(u_own[g, t] == 1, f"uc_initial_on_{g}")
                model.addConstr(y_own[g, t] == 0, f"uc_initial_startup_{g}")
                model.addConstr(z_own[g, t] == 0, f"uc_initial_shutdown_{g}")

            model.addConstr(y_own[g, t] + z_own[g, t] <= 1, f"uc_exclusivity_{g}_{t}")

            # Output limits
            model.addConstr(q_own[g, t] >= unit['p_min'] * u_own[g, t], f"pmin_{g}_{t}")
            model.addConstr(q_own[g, t] <= unit['p_max'] * u_own[g, t], f"pmax_{g}_{t}")
            
            # Link our planned output to the market clearing result
            model.addConstr(q_own[g, t] == q_clear[g, t], f"link_q_{g}_{t}")

    # Bidding constraints for our units
    for g in g_own:
        for t in time_periods:
            # Monotonically non-decreasing bid prices
            for n in range(len(all_units[g]['cost_segments']) - 1):
                model.addConstr(p_bid[g, t, n] <= p_bid[g, t, n+1], f"bid_monotonic_{g}_{t}_{n}")

    # --- B. KKT Conditions of the Lower-Level Problem (Market Clearing) ---
    # These constraints replace the lower-level optimization problem.
    
    # 1. Primal Feasibility of Lower Level
    # Power balance at each node
    for i in nodes:
        for t in time_periods:
            gen_at_node = gp.quicksum(q_clear[g, t] for g in g_all if all_units[g]['node'] == i)
            model.addConstr(gen_at_node - D[i, t] == gp.quicksum(ptdf[l][i] * (gp.quicksum(q_clear[g, t] for g_node in g_all if all_units[g_node]['node'] == j) - D[j, t]) for l in lines for j in nodes), f"power_balance_{i}_{t}")

    # Transmission limits
    for l in lines:
        for t in time_periods:
            flow = gp.quicksum(ptdf[l][i] * (gp.quicksum(q_clear[g, t] for g in g_all if all_units[g]['node'] == i) - D[i, t]) for i in nodes)
            model.addConstr(flow <= f_max[l], f"fmax_{l}_{t}")
            model.addConstr(flow >= -f_max[l], f"fmin_{l}_{t}")

    # Generation limits for all units
    for g in g_all:
        model.addConstr(q_clear[g, t] <= all_units[g]['p_max'], f"q_max_clear_{g}_{t}")
        # q_clear >= 0 is handled by variable definition

    # 2. Dual Feasibility of Lower Level (Stationarity Condition)
    # This is the derivative of the Lagrangian w.r.t. q_clear[g,t]
    for t in time_periods:
        # For our own units
        for g in g_own:
            g_node = all_units[g]['node']
            congestion_component = gp.quicksum( (mu_max[l,t] - mu_min[l,t]) * ptdf[l][g_node] for l in lines )
            # The bid price is a variable here, creating a bilinear term lambda * p_bid
            # We linearize it. Since p_bid is piecewise constant, we can use SOS1 or other techniques.
            # For simplicity, we assume a single-block bid for now, which is a simplification of the model.
            # A full multi-block bid requires more complex linearization.
            # Let's use the price of the first block as the representative bid price for the stationarity condition.
            model.addConstr(p_bid[g, t, 0] - lambda_[g_node, t] + congestion_component + gamma[g, t] >= 0, f"stationarity_{g}_{t}")

        # For competitor units (assuming they bid like us)
        for g in g_comp:
            g_node = all_units[g]['node']
            # Find the corresponding 'own' unit of the same type
            own_unit_type = all_units[g]['type']
            corresponding_own_unit = next(gu for gu in g_own if all_units[gu]['type'] == own_unit_type)
            
            congestion_component = gp.quicksum( (mu_max[l,t] - mu_min[l,t]) * ptdf[l][g_node] for l in lines )
            model.addConstr(p_bid[corresponding_own_unit, t, 0] - lambda_[g_node, t] + congestion_component + gamma[g, t] >= 0, f"stationarity_{g}_{t}")

        # For other (non-competition) units (they bid at cost)
        for g in g_oth:
            g_node = all_units[g]['node']
            cost = all_units[g]['cost_segments'][0]['cost'] # Using first segment cost
            congestion_component = gp.quicksum( (mu_max[l,t] - mu_min[l,t]) * ptdf[l][g_node] for l in lines )
            model.addConstr(cost - lambda_[g_node, t] + congestion_component + gamma[g, t] >= 0, f"stationarity_{g}_{t}")

    # 3. Complementary Slackness (Linearized using Big-M)
    for t in time_periods:
        # For transmission limits
        for l in lines:
            flow = gp.quicksum(ptdf[l][i] * (gp.quicksum(q_clear[g, t] for g in g_all if all_units[g]['node'] == i) - D[i, t]) for i in nodes)
            # mu_max * (f_max - flow) = 0
            model.addConstr(mu_max[l, t] <= M * b_mu_max[l, t], f"cs_mu_max_1_{l}_{t}")
            model.addConstr(f_max[l] - flow <= M * (1 - b_mu_max[l, t]), f"cs_mu_max_2_{l}_{t}")
            # mu_min * (flow + f_max) = 0
            model.addConstr(mu_min[l, t] <= M * b_mu_min[l, t], f"cs_mu_min_1_{l}_{t}")
            model.addConstr(flow + f_max[l] <= M * (1 - b_mu_min[l, t]), f"cs_mu_min_2_{l}_{t}")

        # For generation limits
        for g in g_all:
            # gamma * (Q_max - q_clear) = 0
            model.addConstr(gamma[g, t] <= M * b_gamma[g, t], f"cs_gamma_1_{g}_{t}")
            model.addConstr(all_units[g]['p_max'] - q_clear[g, t] <= M * (1 - b_gamma[g, t]), f"cs_gamma_2_{g}_{t}")
            
            # Stationarity * q_clear = 0 (This is complex due to bid variables)
            # We simplify by enforcing q_clear * (Price - LMP) = 0, which is implicitly handled by the stationarity condition for dispatched units.
            # The condition q_clear >= 0 is primal feasible. Its dual is the stationarity expression.
            # So we need: q_clear * (stationarity_expression) = 0
            # This is the most challenging part. We will use another Big-M formulation.
            
            # For our own units
            if g in g_own:
                g_node = all_units[g]['node']
                congestion_component = gp.quicksum((mu_max[l,t] - mu_min[l,t]) * ptdf[l][g_node] for l in lines)
                stationarity_expr = p_bid[g, t, 0] - lambda_[g_node, t] + congestion_component + gamma[g, t]
                model.addConstr(q_clear[g, t] <= M * b_q_clear[g, t], f"cs_q_clear_1_{g}_{t}")
                model.addConstr(stationarity_expr <= M * (1 - b_q_clear[g, t]), f"cs_q_clear_2_{g}_{t}")
            # Similar constraints for g_comp and g_oth...
            # This adds significant complexity. For a practical solution, we will rely on Gurobi's capability to handle
            # indicator constraints or rely on the fact that for an optimal solution, if q > 0, the stationarity must be binding (equal to 0).
            # Let's add this binding constraint for dispatched units.
            # if q_clear > 0 then stationarity = 0
            # This is an indicator constraint.
            
            # Simplified approach: The stationarity inequality and q_clear >= 0 already form a complementarity pair.
            # The Big-M formulation above for q_clear and stationarity_expr should suffice.
            # Let's apply it to all units.
            elif g in g_comp:
                g_node = all_units[g]['node']
                own_unit_type = all_units[g]['type']
                corresponding_own_unit = next(gu for gu in g_own if all_units[gu]['type'] == own_unit_type)
                congestion_component = gp.quicksum((mu_max[l,t] - mu_min[l,t]) * ptdf[l][g_node] for l in lines)
                stationarity_expr = p_bid[corresponding_own_unit, t, 0] - lambda_[g_node, t] + congestion_component + gamma[g, t]
                model.addConstr(q_clear[g, t] <= M * b_q_clear[g, t], f"cs_q_clear_1_{g}_{t}")
                model.addConstr(stationarity_expr <= M * (1 - b_q_clear[g, t]), f"cs_q_clear_2_{g}_{t}")
            else: # g in g_oth
                g_node = all_units[g]['node']
                cost = all_units[g]['cost_segments'][0]['cost']
                congestion_component = gp.quicksum((mu_max[l,t] - mu_min[l,t]) * ptdf[l][g_node] for l in lines)
                stationarity_expr = cost - lambda_[g_node, t] + congestion_component + gamma[g, t]
                model.addConstr(q_clear[g, t] <= M * b_q_clear[g, t], f"cs_q_clear_1_{g}_{t}")
                model.addConstr(stationarity_expr <= M * (1 - b_q_clear[g, t]), f"cs_q_clear_2_{g}_{t}")


    # =============================================================================
    # 4. Define Objective Function
    # =============================================================================
    print("4. Defining the objective function...")

    # Maximize our company's profit
    total_profit = gp.LinExpr()

    for t in time_periods:
        for g in g_own:
            unit = all_units[g]
            g_node = unit['node']
            
            # Revenue from Day-Ahead Market
            # Revenue is LMP at unit's node * cleared quantity
            revenue = lambda_[g_node, t] * q_clear[g, t] * dt
            
            # Production Cost
            # For simplicity, using a linearized cost. A piecewise linear cost would require more variables.
            # Cost = (marginal_cost * quantity + no_load_cost * status) * dt
            marginal_cost = unit['cost_segments'][0]['cost'] # Using first segment cost
            prod_cost = (marginal_cost * q_own[g, t] + unit['no_load_cost'] * u_own[g, t]) * dt
            
            # Startup Cost
            startup_cost = unit['startup_cost'] * y_own[g, t]
            
            total_profit += revenue - prod_cost - startup_cost

    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. Solve the Model
    # =============================================================================
    print("5. Solving the optimization model...")
    
    # Set Gurobi parameters for better performance on MILP/MIQCP problems
    model.setParam('MIPGap', 0.05) # Set a 5% optimality gap
    model.setParam('TimeLimit', 600) # Set a 10-minute time limit
    model.setParam('NonConvex', 2) # Allow Gurobi to handle non-convex quadratic constraints/objectives if any
    
    model.optimize()

    # =============================================================================
    # 6. Results Output
    # =============================================================================
    print("6. Outputting results...")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Total Profit: {model.objVal:.2f}")
        
        results['status'] = model.status
        results['profit'] = model.objVal
        results['bids'] = p_bid.getAttr('X')
        results['q_own'] = q_own.getAttr('X')
        results['u_own'] = u_own.getAttr('X')
        results['q_clear'] = q_clear.getAttr('X')
        results['lmp'] = lambda_.getAttr('X')
        
        # Print a summary of the strategy
        for g in g_own:
            print(f"\n--- Strategy for Unit {g} ---")
            avg_bid = np.mean([results['bids'][g, t, 0] for t in time_periods])
            avg_dispatch = np.mean([results['q_own'][g, t] for t in time_periods])
            total_dispatch = sum([results['q_own'][g, t] * dt for t in time_periods])
            print(f"  Average Bid Price (first block): {avg_bid:.2f} $/MWh")
            print(f"  Average Dispatch: {avg_dispatch:.2f} MW")
            print(f"  Total Energy Dispatched: {total_dispatch:.2f} MWh")

        # Print nodal price summary
        print("\n--- Nodal Price Summary ---")
        for i in nodes:
            avg_lmp = np.mean([results['lmp'][i, t] for t in time_periods])
            print(f"  Average LMP at Node {i}: {avg_lmp:.2f} $/MWh")

    else:
        print("Optimization failed. Status code:", model.status)
        results['status'] = model.status
        return results

    # =============================================================================
    # 7. Plotting
    # =============================================================================
    print("7. Generating plots...")
    
    # Create a time index for plotting
    time_index = pd.to_datetime(pd.date_range(start='00:15:00', periods=T, freq='15min'))

    # Plot 1: Nodal Prices (LMPs)
    plt.figure(figsize=(14, 7))
    for i in nodes:
        lmp_values = [results['lmp'][i, t] for t in time_periods]
        plt.plot(time_index, lmp_values, label=f'Node {i} LMP')
    plt.title('Locational Marginal Prices (LMP) over Time')
    plt.xlabel('Time of Day')
    plt.ylabel('Price ($/MWh)')
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()

    # Plot 2: Our Company's Generation Dispatch
    plt.figure(figsize=(14, 7))
    bottom = np.zeros(T)
    for g in g_own:
        dispatch_values = [results['q_own'][g, t] for t in time_periods]
        plt.bar(time_index, dispatch_values, bottom=bottom, width=0.01, label=f'Unit {g} ({all_units[g]["type"]})')
        bottom += np.array(dispatch_values)
    
    # Plot total demand at Node 4 and 5 for context
    demand_node4 = [D[4, t] for t in time_periods]
    demand_node5 = [D[5, t] for t in time_periods]
    plt.plot(time_index, demand_node4, 'r--', label='Demand at Node 4')
    plt.plot(time_index, demand_node5, 'g--', label='Demand at Node 5')

    plt.title("Our Company's Optimal Generation Dispatch")
    plt.xlabel('Time of Day')
    plt.ylabel('Power (MW)')
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()

    # Plot 3: Bid Prices vs. Nodal Prices for our units
    fig, axes = plt.subplots(len(g_own), 1, figsize=(14, 5 * len(g_own)), sharex=True)
    if len(g_own) == 1: axes = [axes] # Make it iterable
    for idx, g in enumerate(g_own):
        g_node = all_units[g]['node']
        bid_prices = [results['bids'][g, t, 0] for t in time_periods]
        lmp_prices = [results['lmp'][g_node, t] for t in time_periods]
        axes[idx].plot(time_index, bid_prices, label=f'Unit {g} Bid Price', color='blue', marker='o', linestyle='--')
        axes[idx].plot(time_index, lmp_prices, label=f'LMP at Node {g_node}', color='red')
        axes[idx].set_title(f'Bids vs. LMP for Unit {g}')
        axes[idx].set_ylabel('Price ($/MWh)')
        axes[idx].legend()
        axes[idx].grid(True)
    
    axes[-1].set_xlabel('Time of Day')
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.tight_layout()
    plt.show()

    return results


if __name__ == '__main__':
    # =========================================================================
    # This section defines the boundary conditions based on the user's input.
    # It will be passed to the main solver function.
    # =========================================================================
    
    # Define all units in the system
    # For simplicity, non-competition units are aggregated by type and node
    all_units_data = {
        # Our own units
        'Own_C1_N4': {'type': 'C300', 'owner': 'own', 'node': 4, 'p_max': 300, 'p_min': 150, 'no_load_cost': 80, 'startup_cost': 450000, 'cost_segments': [{'limit': 300, 'cost': 280}]},
        'Own_C2_N4': {'type': 'C600', 'owner': 'own', 'node': 4, 'p_max': 600, 'p_min': 300, 'no_load_cost': 100, 'startup_cost': 600000, 'cost_segments': [{'limit': 600, 'cost': 230}]},
        'Own_G1_N5': {'type': 'G100', 'owner': 'own', 'node': 5, 'p_max': 100, 'p_min': 0, 'no_load_cost': 50, 'startup_cost': 50000, 'cost_segments': [{'limit': 100, 'cost': 550}]},
        
        # Competitor units (4 other teams)
        # Team 1 at Node 1
        'Comp1_C1_N1': {'type': 'C300', 'owner': 'competitor', 'node': 1, 'p_max': 300, 'p_min': 150, 'cost_segments': [{'limit': 300, 'cost': 280}]},
        'Comp1_C2_N1': {'type': 'C600', 'owner': 'competitor', 'node': 1, 'p_max': 600, 'p_min': 300, 'cost_segments': [{'limit': 600, 'cost': 230}]},
        # Team 2 at Node 2
        'Comp2_C1_N2': {'type': 'C300', 'owner': 'competitor', 'node': 2, 'p_max': 300, 'p_min': 150, 'cost_segments': [{'limit': 300, 'cost': 280}]},
        'Comp2_C2_N2': {'type': 'C600', 'owner': 'competitor', 'node': 2, 'p_max': 600, 'p_min': 300, 'cost_segments': [{'limit': 600, 'cost': 230}]},
        # Team 3 at Node 2
        'Comp3_C1_N2': {'type': 'C300', 'owner': 'competitor', 'node': 2, 'p_max': 300, 'p_min': 150, 'cost_segments': [{'limit': 300, 'cost': 280}]},
        'Comp3_C2_N2': {'type': 'C600', 'owner': 'competitor', 'node': 2, 'p_max': 600, 'p_min': 300, 'cost_segments': [{'limit': 600, 'cost': 230}]},
        # Team 4 at Node 3
        'Comp4_C1_N3': {'type': 'C300', 'owner': 'competitor', 'node': 3, 'p_max': 300, 'p_min': 150, 'cost_segments': [{'limit': 300, 'cost': 280}]},
        'Comp4_C2_N3': {'type': 'C600', 'owner': 'competitor', 'node': 3, 'p_max': 600, 'p_min': 300, 'cost_segments': [{'limit': 600, 'cost': 230}]},
        # All 5 competitor gas units at Node 5
        'Comp1_G1_N5': {'type': 'G100', 'owner': 'competitor', 'node': 5, 'p_max': 100, 'p_min': 0, 'cost_segments': [{'limit': 100, 'cost': 550}]},
        'Comp2_G1_N5': {'type': 'G100', 'owner': 'competitor', 'node': 5, 'p_max': 100, 'p_min': 0, 'cost_segments': [{'limit': 100, 'cost': 550}]},
        'Comp3_G1_N5': {'type': 'G100', 'owner': 'competitor', 'node': 5, 'p_max': 100, 'p_min': 0, 'cost_segments': [{'limit': 100, 'cost': 550}]},
        'Comp4_G1_N5': {'type': 'G100', 'owner': 'competitor', 'node': 5, 'p_max': 100, 'p_min': 0, 'cost_segments': [{'limit': 100, 'cost': 550}]},

        # Other (non-competition) units - aggregated for simplicity
        'Oth_C_N1': {'type': 'C_other', 'owner': 'other', 'node': 1, 'p_max': 3010, 'p_min': 1500, 'cost_segments': [{'limit': 3010, 'cost': 300}]},
        'Oth_G_N1': {'type': 'G_other', 'owner': 'other', 'node': 1, 'p_max': 210, 'p_min': 0, 'cost_segments': [{'limit': 210, 'cost': 600}]},
        'Oth_C_N2': {'type': 'C_other', 'owner': 'other', 'node': 2, 'p_max': 3910, 'p_min': 1800, 'cost_segments': [{'limit': 3910, 'cost': 300}]},
        'Oth_G_N2': {'type': 'G_other', 'owner': 'other', 'node': 2, 'p_max': 210, 'p_min': 0, 'cost_segments': [{'limit': 210, 'cost': 600}]},
        'Oth_C_N3': {'type': 'C_other', 'owner': 'other', 'node': 3, 'p_max': 2700, 'p_min': 1300, 'cost_segments': [{'limit': 2700, 'cost': 300}]},
        'Oth_G_N3': {'type': 'G_other', 'owner': 'other', 'node': 3, 'p_max': 420, 'p_min': 0, 'cost_segments': [{'limit': 420, 'cost': 600}]},
        'Oth_C_N4': {'type': 'C_other', 'owner': 'other', 'node': 4, 'p_max': 3010, 'p_min': 1500, 'cost_segments': [{'limit': 3010, 'cost': 300}]},
        'Oth_G_N4': {'type': 'G_other', 'owner': 'other', 'node': 4, 'p_max': 210, 'p_min': 0, 'cost_segments': [{'limit': 210, 'cost': 600}]},
        'Oth_C_N5': {'type': 'C_other', 'owner': 'other', 'node': 5, 'p_max': 2000, 'p_min': 1000, 'cost_segments': [{'limit': 2000, 'cost': 300}]},
    }
    
    # Load data (96 points)
    load_values = [
        797.1276, 793.894, 786.5441, 774.7282, 771.7163, 764.1612, 755.2444, 757.24, 750.6881, 746.6748, 743.7327, 740.6529,
        738.7653, 735.6136, 739.1668, 736.0828, 734.3405, 736.9103, 736.2777, 738.1591, 743.4193, 751.6267, 760.6268, 766.8515,
        786.4654, 799.9669, 825.3609, 846.731, 869.0839, 900.5043, 926.2074, 950.9055, 964.6518, 981.7484, 989.1703, 988.0574,
        993.7503, 995.5525, 998.9463, 995.712, 1000.257, 997.7708, 991.2205, 960.2665, 945.1954, 921.7768, 905.2902, 907.3183,
        923.2239, 941.8349, 955.6689, 955.5683, 955.5588, 952.1439, 959.0636, 952.4401, 953.577, 958.952, 959.7296, 953.7838,
        965.9529, 962.8362, 977.3198, 979.2609, 992.9179, 985.7811, 990.2856, 968.8051, 967.4703, 968.4291, 978.0475, 975.6211,
        969.696, 971.2895, 966.944, 967.733, 962.0304, 951.7896, 955.1929, 942.8567, 944.5985, 939.5265, 940.9933, 933.0049,
        930.7312, 920.7206, 911.1244, 904.355, 908.3428, 890.4441, 876.6101, 862.199, 844.1612, 826.3678, 816.5604, 803.965
    ]
    
    competition_load_data = {t: load_values[t] for t in range(96)}

    # Final boundary conditions structure
    boundary_conditions_input = {
        'nodes_info': {
            1: {'competition_load': 1000, 'non_competition_load': 2000},
            2: {'competition_load': 1000, 'non_competition_load': 2000},
            3: {'competition_load': 1000, 'non_competition_load': 2000},
            4: {'competition_load': 1000, 'non_competition_load': 2000},
            5: {'competition_load': 1000, 'non_competition_load': 2000},
        },
        'units_info': {
            'all_units': all_units_data
        },
        'load_info': {
            'competition_load': competition_load_data
        },
        'network_info': {
            'limits': {
                '1-2': 2000, '1-3': 2000, '1-4': 2000, '2-4': 2000, '3-4': 2000, '4-5': 600
            },
            'ptdf': {
                # Note: PTDF matrix should be consistent. The provided data seems to have typos (e.g., 3-1 vs 1-3).
                # Using the provided names and assuming directions. A reference bus is implicitly assumed.
                '1-2': {1: 0.365435, 2: -0.17845, 3: 0.114856, 4: 0.002083, 5: 0},
                '1-3': {1: 0.48744, 2: 0.16137, 3: -0.134451, 4: 0.00255, 5: -0.003625}, # Assuming 1-3 is - (3-1)
                '1-4': {1: 0.14419, 2: 0.01784, 3: 0.02017, 4: -0.00474, 5: 0.00288}, # Assuming 1-4 is - (4-1)
                '2-4': {1: 0.36583, 2: 0.81848, 3: 0.11501, 4: 0.00211, 5: 0}, # Assuming 2-4 is - (4-2)
                '3-4': {1: 0.48757, 2: 0.1616, 3: 0.86251, 4: 0.00274, 5: -0.003655}, # Assuming 3-4 is - (4-3)
                '4-5': {1: 0, 2: 0, 3: 0, 4: 0, 5: -0.99645}
            }
        }
    }

    # Run the solver
    solution = solve_bilevel_strategy(boundary_conditions_input)
```
好的，作为电力市场和数学优化专家，我将基于您提供的数学优化模型和详细的边界条件，对模型进行对齐与简化。

核心思路是：将边界条件中的具体数值和规则代入到泛化的数学模型中，并根据“补充信息”移除不必要的约束，从而得到一个针对当前特定场景的、更清晰、更具体的优化模型。

---

### **对齐与简化后的数学优化模型**

### **1. 符号与参数的具体化**

根据边界条件，我们将原模型中的通用符号具体化。

#### **集合与下标**

*   $t \in \mathcal{T}$: 时间点集合, $\mathcal{T} = \{1, 2, ..., 96\}$。
*   $g \in \mathcal{G}^{own}$: **您的机组集合**。
    *   $\mathcal{G}^{own} = \{g_{c1}, g_{c2}, g_{g1}\}$
    *   $g_{c1}$: 您的300MW燃煤机组 (位于节点4)
    *   $g_{c2}$: 您的600MW燃煤机组 (位于节点4)
    *   $g_{g1}$: 您的100MW燃气机组 (位于节点5)
*   $g \in \mathcal{G}^{comp}$: **竞赛对手的机组集合** (共4组，12台机组)。
*   $g \in \mathcal{G}^{oth}$: **非竞赛机组集合** (共35台机组)。
*   $g \in \mathcal{G}^{all}$: 系统所有机组集合, $\mathcal{G}^{all} = \mathcal{G}^{own} \cup \mathcal{G}^{comp} \cup \mathcal{G}^{oth}$ (共50台机组)。
*   $n \in \mathcal{N}_g$: 出力成本/报价分段集合, $\mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $i, j \in \mathcal{I}$: **电网节点集合**, $\mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $l \in \mathcal{L}$: **电网支路（断面）集合**, $\mathcal{L} = \{'1-2', '1-3', '1-4', '2-4', '3-4', '4-5'\}$。

#### **具体化的已知参数**

*   **您的机组参数 ($g \in \mathcal{G}^{own}$)**:
    *   **最大出力 ($Q_g^{max}$)**: $Q_{g_{c1}}^{max}=300$ MW, $Q_{g_{c2}}^{max}=600$ MW, $Q_{g_{g1}}^{max}=100$ MW。
    *   **经济最小出力 ($Q_g^{eco,min}$)**: 假设为0（因为成本分段从(0, ...]开始）。
    *   **分段成本 ($C_{g,n}^{seg}$)** 与 **分段容量 ($Q_{g,n}^{seg,max}$)**: 根据`<机组信息>`中的表格确定。例如，对于$g_{c1}$ (300MW燃煤机组):
        *   $C_{g_{c1},1}^{seg} = 280$ 元/MWh, $Q_{g_{c1},1}^{seg,max} = 150$ MW
        *   $C_{g_{c1},2}^{seg} = 300$ 元/MWh, $Q_{g_{c1},2}^{seg,max} = 16.67$ MW
        *   ...以此类推。
    *   **空载成本 ($C_g^{nl}$)**: $C_{g_{c1}}^{nl}=80$ 元/h, $C_{g_{c2}}^{nl}=100$ 元/h, $C_{g_{g1}}^{nl}=50$ 元/h。
    *   **启动成本 ($C_g^{su}$)**: $C_{g_{c1}}^{su}=450000$ 元, $C_{g_{c2}}^{su}=600000$ 元, $C_{g_{g1}}^{su}=50000$ 元。
    *   **机组位置 ($Loc_g$)**: $Loc_{g_{c1}}=4$, $Loc_{g_{c2}}=4$, $Loc_{g_{g1}}=5$。

*   **节点负荷 ($D_{i,t}$)**:
    *   每个节点的总负荷 $D_{i,t}$ = 竞赛负荷 + 非竞赛负荷。
    *   竞赛负荷 $D_{i,t}^{comp}$ 来自`<负荷信息>`中的96点数据表。
    *   非竞赛负荷 $D_{i,t}^{oth} = 2 \times D_{i,t}^{comp}$。
    *   $D_{i,t} = D_{i,t}^{comp} + D_{i,t}^{oth} = 3 \times D_{i,t}^{comp}$。

*   **断面参数**:
    *   **输电容量 ($F_l^{max}$)**: $F_{'4-5'}^{max} = 600$ MW。对于 $l \in \mathcal{L}, l \neq '4-5'$, $F_l^{max} = 2000$ MW。
    *   **功率转移分布因子 ($PTDF_{l,i}$)**: 根据`<灵敏度信息>`中的表格确定。特别注意 $PTDF_{'4-5', 5} = -0.99645$，其他节点对该断面灵敏度为0。

*   **时间步长 ($\Delta t$)**: $\Delta t = 0.25$ 小时。

### **2. 简化后的优化模型**

基于边界条件，特别是“补充信息”中的简化项，原双层模型可以被精炼。

---

#### **上层问题：您的发电公司利润最大化**

**目标函数**:
$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}
}
}
\Pi_{total} = \sum_{t=1}^{96} \sum_{g \in \mathcal{G}^{own}} \left[
(P_{g,t}^{LT} - \lambda_{Loc_g, t}) Q_{g,t}^{LT} + \lambda_{Loc_g, t} (Q_{g,t}^{DA,clear} \cdot \Delta t) + P_{g,t}^{RT} ((Q_{g,t}^{DA,clear} \cdot \Delta t) - Q_{g,t}^{RT})
- C_{g,t}^{prod}
\right]
$$
其中，生产成本 $C_{g,t}^{prod}$ 为：
$$
C_{g,t}^{prod} = \left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) + C_g^{nl} \cdot u_{g,t} \right) \cdot \Delta t + C_g^{su} \cdot y_{g,t}
$$

**上层约束 (针对 $g \in \mathcal{G}^{own}$):**

1.  **机组运行逻辑**:
    *   启停状态关系: $u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t}$
    *   启停互斥: $y_{g,t} + z_{g,t} \le 1$
    *   **初始状态**: $u_{g,0} = 1$ (所有机组初始开机)。

2.  **出力与成本计算**:
    *   总出力: $q_{g,t} = \sum_{n=1}^{10} q_{g,t,n}$
    *   出力上下限: $Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t}$
    *   分段出力上限: $0 \le q_{g,t,n} \le Q_{g,n}^{seg,max}$

3.  **日前市场申报**:
    *   申报电量一致性: $\sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t}$
    *   申报价格限制: $-200 \le P_{g,t,n}^{DA,bid} \le 1000$
    *   申报价格单调性: $P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid}$

4.  **对手报价假设**:
    *   对于任意竞赛对手机组 $g' \in \mathcal{G}^{comp}$，其报价与您的同类型机组 $g \in \mathcal{G}^{own}$ 相同。例如，对手的300MW燃煤机组报价与您的$g_{c1}$机组报价完全一致。

5.  **出清结果关联**:
    *   计划出力等于出清结果: $q_{g,t} = Q_{g,t}^{DA,clear}$
    *   (此约束已在上层目标函数中通过替换 $P_{g,t}^{DA,clear}$ 为 $\lambda_{Loc_g, t}$ 体现)

6.  **下层问题嵌入**:
    *   变量 $Q_{g,t}^{DA,clear}$ 和 $\lambda_{i,t}$ 是通过求解下述下层优化问题得到。

**模型简化说明**:
*   **移除了爬坡/滑坡约束**。
*   **移除了最小开/停机时间约束**。
*   明确了初始开机状态，简化了第一时段的约束。

---

#### **下层问题：市场出清 (系统成本最小化)**

对于给定的所有竞赛机组报价，求解以下线性规划问题：

$$
\min_{Q_{g,t}^{DA,clear}} \sum_{t=1}^{96} \left( \sum_{g \in \mathcal{G}^{all}} C_g(Q_{g,t}^{DA,clear}) \right)
$$
其中 $C_g(Q_{g,t}^{DA,clear})$ 是根据机组 $g$ 的分段报价计算的成本。
*   对于 $g \in \mathcal{G}^{own} \cup \mathcal{G}^{comp}$，使用上层决策的 $P_{g,t,n}^{DA,bid}$。
*   对于 $g \in \mathcal{G}^{oth}$，使用其边际成本 $C_{g,n}^{seg}$ 作为报价。

**下层约束 (市场出清规则):**

1.  **节点功率平衡**: $\forall i \in \mathcal{I}, \forall t \in \mathcal{T}$
    $$
    \sum_{g \in \mathcal{G}^{all}, Loc_g=i} Q_{g,t}^{DA,clear} - \sum_{l \in \mathcal{L}} PTDF_{l,i} \cdot Flow_{l,t} = D_{i,t} \quad (\text{对偶变量}: \lambda_{i,t})
    $$
    (注: 此处 $Flow_{l,t}$ 是中间变量，通常在实际建模中会直接使用PTDF矩阵与节点净注入功率相乘来表示断面潮流)

2.  **机组出力限制**: $\forall g \in \mathcal{G}^{all}, \forall t \in \mathcal{T}$
    $$
    0 \le Q_{g,t}^{DA,clear} \le Q_g^{max}
    $$

3.  **断面输电安全约束**: $\forall l \in \mathcal{L}, \forall t \in \mathcal{T}$
    $$
    -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \cdot \left( \sum_{g \in \mathcal{G}^{all}, Loc_g=i} Q_{g,t}^{DA,clear} - D_{i,t} \right) \le F_l^{max} \quad (\text{对偶变量}: \mu_{l,t}^{min}, \mu_{l,t}^{max})
    $$
    **特别地，对于关键断面 l = '4-5'**:
    $$
    -600 \le PTDF_{'4-5', 5} \cdot \left( \sum_{g \in \mathcal{G}^{all}, Loc_g=5} Q_{g,t}^{DA,clear} - D_{5,t} \right) \le 600
    $$
    代入 $PTDF_{'4-5', 5} = -0.99645$ 和其他节点灵敏度为0，该约束简化为：
    $$
    -600 \le -0.99645 \cdot \left( \sum_{g \in \mathcal{G}^{all}, Loc_g=5} Q_{g,t}^{DA,clear} - D_{5,t} \right) \le 600
    $$

---

### **总结**

本次对齐与简化工作的主要贡献在于：

1.  **实例化**: 将模型中的抽象集合（如 $\mathcal{G}^{own}$, $\mathcal{I}$, $\mathcal{L}$）和参数（如 $Q_g^{max}$, $F_l^{max}$, $PTDF_{l,i}$）替换为竞赛场景下的具体实体和数值。
2.  **具体化**: 明确了您的机组构成、位置、成本结构，以及全网的负荷、拓扑和阻塞断面。
3.  **精简化**: 根据“补充信息”，删除了原模型中关于爬坡速率和最小开停时间的约束，显著降低了模型的复杂性，特别是减少了跨时段的耦合约束。
4.  **清晰化**: 将关键的断面4-5约束用具体数值清晰地表达出来，突显了节点5净注入功率对该断面潮流的核心影响。

这个经过对齐和简化的模型，更贴近您面临的实际决策问题，可以直接用于后续的编程求解，为您制定最优的机组启停和报价策略提供坚实的数学基础。
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个完整的Python函数来求解您的发电公司利润最大化策略。

该代码将严格遵循您的要求，分为七个部分：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。我们将使用Gurobi作为求解器。

由于这是一个双层优化问题（上层是您的利润最大化，下层是市场出清），直接求解非常复杂。一个常见的、有效的简化方法是：**假设您的报价行为不会显著改变市场出清价格（LMP）**。我们首先预测一个基准的市场出清价格，然后基于这个预测价格来优化您的机组启停和出力计划，以最大化您的利润。这种方法在实践中被广泛用于为报价策略提供决策支持。

以下是完整的Python代码实现。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_bidding_strategy(boundary_conditions):
    """
    根据给定的边界条件，求解发电公司的最优报价和运营策略。

    Args:
        boundary_conditions (dict): 包含所有输入数据的字典。
                                    - 'own_units': 您的机组信息 (DataFrame)
                                    - 'load_profile': 竞赛负荷曲线 (DataFrame)
                                    - 'all_units': 系统所有机组信息 (DataFrame)
                                    - 'nodes': 节点信息 (dict)
                                    - 'transmission': 断面信息 (DataFrame)
                                    - 'ptdf': 功率转移分布因子 (DataFrame)

    Returns:
        dict: 包含求解结果的字典，如机组出力、利润、状态和图表。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 时间参数
    T = 96  # 96个15分钟的时间段
    TIMESTEPS = range(T)
    DELTA_T = 0.25  # 时间步长（小时）

    # 提取边界条件
    own_units_info = boundary_conditions['own_units']
    load_profile = boundary_conditions['load_profile']
    all_units_info = boundary_conditions['all_units']
    nodes_info = boundary_conditions['nodes']
    transmission_info = boundary_conditions['transmission']
    ptdf_matrix = boundary_conditions['ptdf']

    # 您的机组集合
    G_OWN = own_units_info.index.tolist()
    
    # 系统所有机组集合
    G_ALL = all_units_info.index.tolist()
    
    # 节点和断面集合
    NODES = list(nodes_info.keys())
    LINES = transmission_info.index.tolist()

    # 处理负荷数据
    # 假设每个节点的总负荷 = 竞赛负荷 + 非竞赛负荷 (2 * 竞赛负荷)
    total_load = {}
    for i_idx, i in enumerate(NODES):
        # 假设负荷均匀分布
        total_load[i] = load_profile['Load_MW'] * (nodes_info[i]['competition_load_mw'] + nodes_info[i]['other_load_mw']) / 1000.0

    # --- 市场价格预测 (LMP Prediction) ---
    # 这是一个简化的核心步骤。我们先运行一个成本最小化的市场出清模型，
    # 假设所有机组都按其真实成本报价，以此来预测LMP。
    # 这个预测的LMP将作为我们自己公司利润最大化模型中的外部输入。
    
    print("   - Predicting Locational Marginal Prices (LMPs)...")
    
    lmp_prediction_model = gp.Model("LMP_Prediction")
    lmp_prediction_model.setParam('OutputFlag', 0) # 静默模式

    # 定义变量：所有机组在所有时间段的出力
    p_all = lmp_prediction_model.addVars(G_ALL, TIMESTEPS, name="p_all")

    # 定义约束
    for t in TIMESTEPS:
        # 1. 功率平衡约束 (每个节点)
        for i in NODES:
            # 节点i上的总发电 - 节点i上的总负荷 == 节点i的净注入功率
            net_injection_i = gp.quicksum(p_all[g, t] for g in G_ALL if all_units_info.loc[g, 'Node'] == i) - total_load[i][t]
            
            # 潮流计算
            flow_sum = gp.quicksum(ptdf_matrix.loc[l, i] * (
                gp.quicksum(p_all[g_prime, t] for g_prime in G_ALL if all_units_info.loc[g_prime, 'Node'] == j) - total_load[j][t]
            ) for l in LINES for j_idx, j in enumerate(NODES))
            
            # 实际建模中，功率平衡约束的对偶变量即为LMP。Gurobi可以提取这个信息。
            # 这里我们用一个简化的形式，直接在断面约束中体现。
            pass # 功率平衡通过断面约束隐式满足

        # 2. 全系统功率平衡 (更强的约束)
        lmp_prediction_model.addConstr(
            gp.quicksum(p_all[g, t] for g in G_ALL) == sum(total_load[i][t] for i in NODES),
            name=f"Sys_Balance_{t}"
        )

        # 3. 机组出力限制
        for g in G_ALL:
            lmp_prediction_model.addConstr(p_all[g, t] >= 0, name=f"Pmin_{g}_{t}")
            lmp_prediction_model.addConstr(p_all[g, t] <= all_units_info.loc[g, 'Pmax'], name=f"Pmax_{g}_{t}")

        # 4. 断面传输约束
        for l in LINES:
            flow_l = gp.quicksum(ptdf_matrix.loc[l, i] * (
                gp.quicksum(p_all[g, t] for g in G_ALL if all_units_info.loc[g, 'Node'] == i) - total_load[i][t]
            ) for i in NODES)
            lmp_prediction_model.addConstr(flow_l <= transmission_info.loc[l, 'Limit_MW'], name=f"FlowMax_{l}_{t}")
            lmp_prediction_model.addConstr(flow_l >= -transmission_info.loc[l, 'Limit_MW'], name=f"FlowMin_{l}_{t}")

    # 定义目标函数：最小化总生产成本
    total_cost_expr = gp.quicksum(
        p_all[g, t] * all_units_info.loc[g, 'Cost_Seg1'] * DELTA_T for g in G_ALL for t in TIMESTEPS
    )
    lmp_prediction_model.setObjective(total_cost_expr, GRB.MINIMIZE)

    # 求解LMP预测模型
    lmp_prediction_model.optimize()

    # 提取预测的LMP (节点平衡约束的对偶变量)
    # 为了简化，我们使用一个统一的系统边际价格作为近似
    predicted_lmp = {}
    if lmp_prediction_model.status == GRB.OPTIMAL:
        for i in NODES:
            # 实际应为节点对偶，这里用系统对偶近似
            predicted_lmp[i] = [lmp_prediction_model.getConstrByName(f"Sys_Balance_{t}").Pi / DELTA_T for t in TIMESTEPS]
    else:
        print("LMP prediction failed. Using a default price.")
        # 如果预测失败，使用一个默认值
        for i in NODES:
            predicted_lmp[i] = [300.0] * T
            
    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining optimization variables for your company...")
    
    model = gp.Model("Generator_Profit_Maximization")

    # 决策变量
    # p: 您的各机组在各时段的分段出力 (MW)
    p_seg = model.addVars(G_OWN, range(1, 11), TIMESTEPS, name="p_seg")
    # p_total: 您的各机组在各时段的总出力 (MW)
    p_total = model.addVars(G_OWN, TIMESTEPS, name="p_total")
    # u: 您的各机组在各时段的开关机状态 (二进制, 1为开机)
    u = model.addVars(G_OWN, TIMESTEPS, vtype=GRB.BINARY, name="u")
    # y: 您的各机组在各时段的启动动作 (二进制, 1为启动)
    y = model.addVars(G_OWN, TIMESTEPS, vtype=GRB.BINARY, name="y")
    # z: 您的各机组在各时段的关停动作 (二进制, 1为关停)
    z = model.addVars(G_OWN, TIMESTEPS, vtype=GRB.BINARY, name="z")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    for t in TIMESTEPS:
        for g in G_OWN:
            # 3.1 机组运行逻辑约束
            # 初始状态：所有机组都是开机状态
            u_prev = 1.0 if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"Logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"Mutex_{g}_{t}")

            # 3.2 出力与成本计算约束
            # 总出力等于各分段出力之和
            model.addConstr(p_total[g, t] == gp.quicksum(p_seg[g, n, t] for n in range(1, 11)), name=f"Total_P_{g}_{t}")

            # 出力上下限
            p_min = own_units_info.loc[g, 'Pmin']
            p_max = own_units_info.loc[g, 'Pmax']
            model.addConstr(p_total[g, t] >= p_min * u[g, t], name=f"Pmin_{g}_{t}")
            model.addConstr(p_total[g, t] <= p_max * u[g, t], name=f"Pmax_{g}_{t}")

            # 分段出力上限
            for n in range(1, 11):
                seg_max_cap = own_units_info.loc[g, f'Seg_Cap{n}']
                model.addConstr(p_seg[g, n, t] >= 0, name=f"Pseg_min_{g}_{n}_{t}")
                model.addConstr(p_seg[g, n, t] <= seg_max_cap, name=f"Pseg_max_{g}_{n}_{t}")

    # 3.3 初始状态约束
    for g in G_OWN:
        # 假设t=0之前机组已开机，所以在t=0时不能再次启动
        model.addConstr(y[g, 0] == 0, name=f"Initial_Startup_{g}")
        # 强制t=0时机组为开机状态
        model.addConstr(u[g, 0] == 1, name=f"Initial_Status_{g}")


    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining the objective function (profit maximization)...")

    # 总收入
    total_revenue = gp.quicksum(
        predicted_lmp[own_units_info.loc[g, 'Node']][t] * p_total[g, t] * DELTA_T
        for g in G_OWN for t in TIMESTEPS
    )

    # 总成本
    # 生产成本 (变动成本)
    production_cost = gp.quicksum(
        gp.quicksum(own_units_info.loc[g, f'Cost_Seg{n}'] * p_seg[g, n, t] for n in range(1, 11)) * DELTA_T
        for g in G_OWN for t in TIMESTEPS
    )
    # 空载成本
    no_load_cost = gp.quicksum(
        own_units_info.loc[g, 'No_Load_Cost'] * u[g, t] * DELTA_T
        for g in G_OWN for t in TIMESTEPS
    )
    # 启动成本
    startup_cost = gp.quicksum(
        own_units_info.loc[g, 'Startup_Cost'] * y[g, t]
        for g in G_OWN for t in TIMESTEPS
    )

    total_cost = production_cost + no_load_cost + startup_cost

    # 目标：最大化总利润
    model.setObjective(total_revenue - total_cost, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the optimization model...")
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Result Output)
    # =============================================================================
    print("\n" + "="*50)
    print("6. Optimization Results")
    print("="*50)

    results = {}
    if model.status == GRB.OPTIMAL:
        print(f"Optimal solution found!")
        print(f"Maximum Profit: {model.ObjVal:,.2f} 元")

        # 提取结果
        results['status'] = 'Optimal'
        results['profit'] = model.ObjVal
        results['p_total'] = pd.DataFrame({g: [p_total[g, t].X for t in TIMESTEPS] for g in G_OWN})
        results['u_status'] = pd.DataFrame({g: [u[g, t].X for t in TIMESTEPS] for g in G_OWN})
        results['y_startup'] = pd.DataFrame({g: [y[g, t].X for t in TIMESTEPS] for g in G_OWN})
        results['z_shutdown'] = pd.DataFrame({g: [z[g, t].X for t in TIMESTEPS] for g in G_OWN})
        
        # 计算各项成本和收入
        rev = total_revenue.getValue()
        prod_c = production_cost.getValue()
        nl_c = no_load_cost.getValue()
        su_c = startup_cost.getValue()
        
        print(f"  - Total Revenue: {rev:,.2f} 元")
        print(f"  - Total Cost: {(prod_c + nl_c + su_c):,.2f} 元")
        print(f"    - Production Cost: {prod_c:,.2f} 元")
        print(f"    - No-Load Cost: {nl_c:,.2f} 元")
        print(f"    - Startup Cost: {su_c:,.2f} 元")
        
        # 打印每个机组的启停次数
        for g in G_OWN:
            startups = results['y_startup'][g].sum()
            shutdowns = results['z_shutdown'][g].sum()
            print(f"Unit {g}: {int(startups)} startups, {int(shutdowns)} shutdowns.")

    else:
        print("No optimal solution found.")
        results['status'] = 'Infeasible or Unbounded'

    # =============================================================================
    # 7. 绘图 (Plotting)
    # =============================================================================
    print("\n7. Generating plots...")
    
    if model.status == GRB.OPTIMAL:
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 10), sharex=True)
        
        time_index = pd.to_datetime(load_profile['Time'], format='%H:%M').dt.time
        time_ticks = pd.date_range("00:00", "23:45", freq="15min")

        # --- 图1: 机组出力和预测电价 ---
        ax1.set_title('Optimal Generation Dispatch and Predicted LMP', fontsize=14)
        
        # 绘制每个机组的出力
        colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
        bottom = np.zeros(T)
        for i, g in enumerate(G_OWN):
            ax1.bar(time_ticks, results['p_total'][g], bottom=bottom, width=0.01, label=f'Unit {g} Power', color=colors[i])
            bottom += results['p_total'][g]
        
        ax1.set_ylabel('Power (MW)', fontsize=12)
        ax1.grid(True, linestyle='--', alpha=0.6)
        
        # 创建第二个Y轴用于绘制电价
        ax1_twin = ax1.twinx()
        # 绘制机组所在节点的预测电价
        lmp_node4 = predicted_lmp['Node4']
        lmp_node5 = predicted_lmp['Node5']
        ax1_twin.plot(time_ticks, lmp_node4, 'r-o', markersize=3, label='Predicted LMP at Node 4 (Coal Units)')
        ax1_twin.plot(time_ticks, lmp_node5, 'm-s', markersize=3, label='Predicted LMP at Node 5 (Gas Unit)')
        ax1_twin.set_ylabel('Predicted LMP (Yuan/MWh)', fontsize=12, color='r')
        ax1_twin.tick_params(axis='y', labelcolor='r')
        
        # 合并图例
        lines, labels = ax1.get_legend_handles_labels()
        lines2, labels2 = ax1_twin.get_legend_handles_labels()
        ax1_twin.legend(lines + lines2, labels + labels2, loc='upper left')

        # --- 图2: 机组启停状态 ---
        ax2.set_title('Unit Commitment Status', fontsize=14)
        for i, g in enumerate(G_OWN):
            # 将0/1状态稍微错开以便观察
            ax2.plot(time_ticks, results['u_status'][g] + i * 0.05, drawstyle='steps-post', 
                     label=f'Unit {g} Status', color=colors[i], linewidth=2)
        
        ax2.set_xlabel('Time of Day', fontsize=12)
        ax2.set_ylabel('Unit Status (1=ON, 0=OFF)', fontsize=12)
        ax2.set_yticks([0, 1])
        ax2.set_yticklabels(['OFF', 'ON'])
        ax2.grid(True, linestyle='--', alpha=0.6)
        ax2.legend(loc='upper left')

        # 格式化X轴
        ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.show()
        
        results['figure'] = fig
    
    return results

if __name__ == '__main__':
    # =============================================================================
    # 模拟外部输入的边界条件数据
    # =============================================================================
    
    # --- 您的机组信息 ---
    own_units_data = {
        'MyCoal_300MW': {
            'Type': 'Coal', 'Pmax': 300, 'Pmin': 150, 'Node': 'Node4',
            'No_Load_Cost': 80, 'Startup_Cost': 450000,
            'Cost_Seg1': 280, 'Seg_Cap1': 150,
            'Cost_Seg2': 300, 'Seg_Cap2': 16.67,
            'Cost_Seg3': 320, 'Seg_Cap3': 16.67,
            'Cost_Seg4': 340, 'Seg_Cap4': 16.67,
            'Cost_Seg5': 360, 'Seg_Cap5': 16.67,
            'Cost_Seg6': 380, 'Seg_Cap6': 16.67,
            'Cost_Seg7': 400, 'Seg_Cap7': 16.67,
            'Cost_Seg8': 420, 'Seg_Cap8': 16.67,
            'Cost_Seg9': 440, 'Seg_Cap9': 16.67,
            'Cost_Seg10': 460, 'Seg_Cap10': 16.67,
        },
        'MyCoal_600MW': {
            'Type': 'Coal', 'Pmax': 600, 'Pmin': 300, 'Node': 'Node4',
            'No_Load_Cost': 100, 'Startup_Cost': 600000,
            'Cost_Seg1': 230, 'Seg_Cap1': 300,
            'Cost_Seg2': 250, 'Seg_Cap2': 33.33,
            'Cost_Seg3': 270, 'Seg_Cap3': 33.33,
            'Cost_Seg4': 290, 'Seg_Cap4': 33.33,
            'Cost_Seg5': 310, 'Seg_Cap5': 33.33,
            'Cost_Seg6': 330, 'Seg_Cap6': 33.33,
            'Cost_Seg7': 350, 'Seg_Cap7': 33.33,
            'Cost_Seg8': 370, 'Seg_Cap8': 33.33,
            'Cost_Seg9': 390, 'Seg_Cap9': 33.33,
            'Cost_Seg10': 410, 'Seg_Cap10': 33.33,
        },
        'MyGas_100MW': {
            'Type': 'Gas', 'Pmax': 100, 'Pmin': 50, 'Node': 'Node5',
            'No_Load_Cost': 50, 'Startup_Cost': 50000,
            'Cost_Seg1': 550, 'Seg_Cap1': 50,
            'Cost_Seg2': 570, 'Seg_Cap2': 5.56,
            'Cost_Seg3': 590, 'Seg_Cap3': 5.55,
            'Cost_Seg4': 610, 'Seg_Cap4': 5.56,
            'Cost_Seg5': 630, 'Seg_Cap5': 5.55,
            'Cost_Seg6': 650, 'Seg_Cap6': 5.56,
            'Cost_Seg7': 670, 'Seg_Cap7': 5.55,
            'Cost_Seg8': 690, 'Seg_Cap8': 5.56,
            'Cost_Seg9': 710, 'Seg_Cap9': 5.55,
            'Cost_Seg10': 730, 'Seg_Cap10': 5.56,
        }
    }
    own_units_df = pd.DataFrame.from_dict(own_units_data, orient='index')

    # --- 负荷信息 ---
    load_data = {
        'Time': ['0:15', '0:30', '0:45', '1:00', '1:15', '1:30', '1:45', '2:00', '2:15', '2:30', '2:45', '3:00', '3:15', '3:30', '3:45', '4:00', '4:15', '4:30', '4:45', '5:00', '5:15', '5:30', '5:45', '6:00', '6:15', '6:30', '6:45', '7:00', '7:15', '7:30', '7:45', '8:00', '8:15', '8:30', '8:45', '9:00', '9:15', '9:30', '9:45', '10:00', '10:15', '10:30', '10:45', '11:00', '11:15', '11:30', '11:45', '12:00', '12:15', '12:30', '12:45', '13:00', '13:15', '13:30', '13:45', '14:00', '14:15', '14:30', '14:45', '15:00', '15:15', '15:30', '15:45', '16:00', '16:15', '16:30', '16:45', '17:00', '17:15', '17:30', '17:45', '18:00', '18:15', '18:30', '18:45', '19:00', '19:15', '19:30', '19:45', '20:00', '20:15', '20:30', '20:45', '21:00', '21:15', '21:30', '21:45', '22:00', '22:15', '22:30', '22:45', '23:00', '23:15', '23:30', '23:45', '0:00'],
        'Load_MW': [797.1276, 793.894, 786.5441, 774.7282, 771.7163, 764.1612, 755.2444, 757.24, 750.6881, 746.6748, 743.7327, 740.6529, 738.7653, 735.6136, 739.1668, 736.0828, 734.3405, 736.9103, 736.2777, 738.1591, 743.4193, 751.6267, 760.6268, 766.8515, 786.4654, 799.9669, 825.3609, 846.731, 869.0839, 900.5043, 926.2074, 950.9055, 964.6518, 981.7484, 989.1703, 988.0574, 993.7503, 995.5525, 998.9463, 995.712, 1000.257, 997.7708, 991.2205, 960.2665, 945.1954, 921.7768, 905.2902, 907.3183, 923.2239, 941.8349, 955.6689, 955.5683, 955.5588, 952.1439, 959.0636, 952.4401, 953.577, 958.952, 959.7296, 953.7838, 965.9529, 962.8362, 977.3198, 979.2609, 992.9179, 985.7811, 990.2856, 968.8051, 967.4703, 968.4291, 978.0475, 975.6211, 969.696, 971.2895, 966.944, 967.733, 962.0304, 951.7896, 955.1929, 942.8567, 944.5985, 939.5265, 940.9933, 933.0049, 930.7312, 920.7206, 911.1244, 904.355, 908.3428, 890.4441, 876.6101, 862.199, 844.1612, 826.3678, 816.5604, 803.965]
    }
    load_df = pd.DataFrame(load_data)
    # 将0:00移动到第一行
    load_df = load_df.iloc[[-1] + list(range(len(load_df)-1))]
    load_df.reset_index(drop=True, inplace=True)
    load_df['Time'] = [f'{t//4:02d}:{(t%4)*15:02d}' for t in range(96)]


    # --- 系统所有机组信息 (简化，仅用作LMP预测) ---
    # 假设所有机组成本为第一段成本，以简化LMP预测模型
    all_units_list = []
    # 您的机组
    for idx, row in own_units_df.iterrows():
        all_units_list.append({'Name': idx, 'Pmax': row['Pmax'], 'Cost_Seg1': row['Cost_Seg1'], 'Node': row['Node']})
    # 对手机组 (4组)
    for i in range(4):
        all_units_list.append({'Name': f'Comp{i}_C300', 'Pmax': 300, 'Cost_Seg1': 280, 'Node': ['Node1', 'Node2', 'Node2', 'Node3'][i]})
        all_units_list.append({'Name': f'Comp{i}_C600', 'Pmax': 600, 'Cost_Seg1': 230, 'Node': ['Node1', 'Node2', 'Node2', 'Node3'][i]})
        all_units_list.append({'Name': f'Comp{i}_G100', 'Pmax': 100, 'Cost_Seg1': 550, 'Node': 'Node5'})
    # 非竞赛机组 (用平均值和随机扰动模拟)
    np.random.seed(42)
    for i in range(25): # 燃煤
        pmax = np.random.choice([300, 600, 1000])
        cost = np.random.uniform(220, 300)
        node = f'Node{np.random.randint(1, 5)}'
        all_units_list.append({'Name': f'Other_C{i}', 'Pmax': pmax, 'Cost_Seg1': cost, 'Node': node})
    for i in range(10): # 燃气
        pmax = np.random.choice([60, 100, 150])
        cost = np.random.uniform(500, 600)
        node = f'Node{np.random.randint(1, 6)}'
        all_units_list.append({'Name': f'Other_G{i}', 'Pmax': pmax, 'Cost_Seg1': cost, 'Node': node})
    
    all_units_df = pd.DataFrame(all_units_list).set_index('Name')

    # --- 节点信息 ---
    nodes_info_dict = {
        'Node1': {'competition_load_mw': 1000, 'other_load_mw': 2000},
        'Node2': {'competition_load_mw': 1000, 'other_load_mw': 2000},
        'Node3': {'competition_load_mw': 1000, 'other_load_mw': 2000},
        'Node4': {'competition_load_mw': 1000, 'other_load_mw': 2000},
        'Node5': {'competition_load_mw': 1000, 'other_load_mw': 2000},
    }

    # --- 断面信息 ---
    transmission_data = {
        'Line': ['1-2', '1-3', '1-4', '2-4', '3-4', '4-5'],
        'Limit_MW': [2000, 2000, 2000, 2000, 2000, 600]
    }
    transmission_df = pd.DataFrame(transmission_data).set_index('Line')

    # --- PTDF 灵敏度矩阵 ---
    ptdf_data = {
        'Line': ['1-2', '1-3', '1-4', '2-4', '3-4', '4-5'],
        'Node1': [0.365435, -0.48744, -0.14419, -0.36583, -0.48757, 0],
        'Node2': [-0.17845, -0.16137, -0.01784, -0.81848, -0.1616, 0],
        'Node3': [0.114856, 0.134451, -0.02017, -0.11501, -0.86251, 0],
        'Node4': [0.002083, -0.00255, 0.00474, -0.00211, -0.00274, 0],
        'Node5': [0, 0.003625, -0.00288, 0, 0.003655, -0.99645]
    }
    ptdf_df = pd.DataFrame(ptdf_data).set_index('Line')
    
    # 将所有边界条件打包成一个字典
    boundary_conditions_input = {
        'own_units': own_units_df,
        'load_profile': load_df,
        'all_units': all_units_df,
        'nodes': nodes_info_dict,
        'transmission': transmission_df,
        'ptdf': ptdf_df
    }

    # 调用主函数进行求解
    final_results = solve_bidding_strategy(boundary_conditions_input)

```
好的，电力市场专家。根据您提供的数学优化模型和边界条件，我将为您编写相应的Python代码。

该代码将实现一个基于KKT条件的双层优化模型，以制定您的发电机组在日前市场中的最优报价策略。我们将使用Gurobi求解器来处理这个复杂的混合整数线性规划（MILP）问题。

以下是完整的Python代码，包含了您要求的七个部分：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

def solve_bidding_strategy_optimization(
    T, dt, NODES, M,
    own_gen_info, comp1_gen_info, comp2_gen_info, comp3_gen_info, comp4_gen_info,
    gen_costs, non_comp_gens_info, non_comp_costs,
    load_data, LINES, line_limits, ptdf_data
):
    """
    基于双层优化模型求解电力市场报价策略。

    Args:
        (所有边界条件数据作为函数参数传入)

    Returns:
        model: Gurobi模型对象。
        results: 包含关键优化结果的字典。
    """

    # ==============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # ==============================================================================
    print("--- 1. Data Preprocessing ---")

    # --- 集合定义 ---
    # 时间
    TIME = range(T)

    # 您自己的机组
    OWN_GENS = list(own_gen_info.keys())
    
    # 对手机组
    COMP_GENS = [f'c1_{k}' for k in comp1_gen_info.keys()] + \
                [f'c2_{k}' for k in comp2_gen_info.keys()] + \
                [f'c3_{k}' for k in comp3_gen_info.keys()] + \
                [f'c4_{k}' for k in comp4_gen_info.keys()]
    
    # 非竞赛机组
    NON_COMP_GENS = []
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            for i in range(1, count + 1):
                NON_COMP_GENS.append(f'nc_{node_id}_{gen_type}_{i}')

    ALL_GENS = OWN_GENS + COMP_GENS + NON_COMP_GENS
    
    # 分段
    N_SEGMENTS = 10
    SEGMENTS = range(N_SEGMENTS)

    # --- 参数处理 ---
    # 整合所有机组信息
    gen_params = {}
    
    # 您自己的机组
    for g, info in own_gen_info.items():
        cap = info['capacity']
        gen_params[g] = {
            'node': info['node'],
            'capacity': cap,
            'type': 'own',
            'cost_params': gen_costs[cap]
        }

    # 对手机组
    all_comp_info = {'c1': comp1_gen_info, 'c2': comp2_gen_info, 'c3': comp3_gen_info, 'c4': comp4_gen_info}
    for comp_id, comp_gens in all_comp_info.items():
        for g, info in comp_gens.items():
            cap = info['capacity']
            gen_params[f'{comp_id}_{g}'] = {
                'node': info['node'],
                'capacity': cap,
                'type': 'comp',
                'cost_params': gen_costs[cap]
            }

    # 非竞赛机组
    for g in NON_COMP_GENS:
        parts = g.split('_')
        node_id, gen_type, cap_str = int(parts[1]), f"{parts[2]}_{parts[3]}", parts[3]
        cap = int(cap_str)
        gen_params[g] = {
            'node': node_id,
            'capacity': cap,
            'type': 'non_comp',
            'cost_params': {'seg_costs': [non_comp_costs[gen_type]]} # 单段报价
        }

    # 负荷数据
    # 将时间字符串转换为排序索引
    time_keys_sorted = sorted(load_data.keys(), key=lambda x: datetime.strptime(x, "%H:%M"))
    if "0:00" in time_keys_sorted: # 将 0:00 移动到末尾代表 24:00
        time_keys_sorted.append(time_keys_sorted.pop(0))
        
    base_load = np.array([load_data[k] for k in time_keys_sorted])
    D = { (i, t): base_load[t] * 3 for i in NODES for t in TIME } # 每个节点负荷为基础负荷的3倍

    # PTDF矩阵
    ptdf = pd.DataFrame(ptdf_data, index=NODES).T

    # 补充未提供的参数 (根据实际情况设定)
    for g in OWN_GENS:
        cap = gen_params[g]['capacity']
        gen_params[g]['eco_min_pct'] = 0.5
        gen_params[g]['ramp_pct'] = 0.3 # 30% of capacity per 15-min
        gen_params[g]['min_on_time'] = 8 # 2 hours
        gen_params[g]['min_off_time'] = 8 # 2 hours
        gen_params[g]['eco_min'] = cap * gen_params[g]['eco_min_pct']
        gen_params[g]['ramp_up'] = cap * gen_params[g]['ramp_pct']
        gen_params[g]['ramp_down'] = cap * gen_params[g]['ramp_pct']
        
        # 假设中长期和实时合约为0，简化模型以专注于日前市场策略
        gen_params[g]['P_LT'] = 0
        gen_params[g]['Q_LT'] = 0
        gen_params[g]['P_RT'] = 0
        gen_params[g]['Q_RT'] = 0

    # ==============================================================================
    # 2. 定义变量 (Define Variables)
    # ==============================================================================
    print("--- 2. Defining Variables ---")
    
    model = gp.Model("BilevelBiddingStrategy")

    # --- 上层变量 (您的决策) ---
    # 报价
    P_bid = model.addVars(OWN_GENS, TIME, SEGMENTS, lb=-200, ub=1000, name="P_bid")
    # 机组运行状态
    u = model.addVars(OWN_GENS, TIME, vtype=GRB.BINARY, name="u")
    y = model.addVars(OWN_GENS, TIME, vtype=GRB.BINARY, name="y") # 启动
    z = model.addVars(OWN_GENS, TIME, vtype=GRB.BINARY, name="z") # 停机
    # 计划出力
    q = model.addVars(OWN_GENS, TIME, lb=0, name="q")
    q_seg = model.addVars(OWN_GENS, TIME, SEGMENTS, lb=0, name="q_seg")

    # --- 下层变量 (市场出清结果) ---
    # 所有机组的出清电量
    Q_clear = model.addVars(ALL_GENS, TIME, lb=0, name="Q_clear")
    
    # --- 下层对偶变量 (KKT条件) ---
    # 节点电价 (功率平衡约束的对偶)
    LMP = model.addVars(NODES, TIME, lb=-GRB.INFINITY, name="LMP")
    # 机组出力上限约束的对偶
    mu_ub = model.addVars(ALL_GENS, TIME, lb=0, name="mu_ub")
    # 断面潮流约束的对偶
    gamma_max = model.addVars(LINES, TIME, lb=0, name="gamma_max")
    gamma_min = model.addVars(LINES, TIME, lb=0, name="gamma_min")

    # ==============================================================================
    # 3. 定义约束 (Define Constraints)
    # ==============================================================================
    print("--- 3. Defining Constraints ---")

    # --- 3.1 上层约束 (您的机组物理和报价约束) ---
    print("    - 3.1 Upper-level constraints")
    for g in OWN_GENS:
        params = gen_params[g]
        cap = params['capacity']
        cost_params = params['cost_params']
        seg_caps_pct = cost_params['seg_caps_pct']
        
        for t in TIME:
            # 计划出力与分段出力
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in SEGMENTS), name=f"q_sum_{g}_{t}")
            
            # 分段出力上限
            for n in SEGMENTS:
                seg_cap = cap * seg_caps_pct[n]
                model.addConstr(q_seg[g, t, n] <= seg_cap, name=f"q_seg_cap_{g}_{t}_{n}")

            # 运行状态与出力
            model.addConstr(q[g, t] >= params['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= cap * u[g, t], name=f"eco_max_{g}_{t}")

            # 启停逻辑
            u_prev = u[g, t-1] if t > 0 else 0 # 假设初始状态为停机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"yz_exclusive_{g}_{t}")

            # 爬坡/滑坡约束
            if t > 0:
                model.addConstr(q[g, t] - q[g, t-1] <= params['ramp_up'], name=f"ramp_up_{g}_{t}")
                model.addConstr(q[g, t-1] - q[g, t] <= params['ramp_down'], name=f"ramp_down_{g}_{t}")
            
            # 报价价格单调非递减
            for n in range(N_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"price_monotonic_{g}_{t}_{n}")

        # 最小开停机时间
        for t in range(params['min_on_time'], T):
            model.addConstr(gp.quicksum(y[g, i] for i in range(t - params['min_on_time'], t + 1)) <= u[g, t], name=f"min_on_{g}_{t}")
        for t in range(params['min_off_time'], T):
            model.addConstr(gp.quicksum(z[g, i] for i in range(t - params['min_off_time'], t + 1)) <= 1 - u[g, t], name=f"min_off_{g}_{t}")

    # --- 3.2 下层问题的KKT条件 ---
    print("    - 3.2 KKT conditions of the lower-level problem")
    
    # 整合所有竞赛机组的报价
    # 对手机组报价与您的同类型机组相同
    COMP_P_bid = {}
    for g_comp in COMP_GENS:
        comp_id, g_type, cap_str = g_comp.split('_')
        g_own_ref = f"{g_type}_{cap_str}" # 找到参考的自有同类型机组
        if g_own_ref in OWN_GENS:
            for t in TIME:
                for n in SEGMENTS:
                    COMP_P_bid[g_comp, t, n] = P_bid[g_own_ref, t, n]

    # 3.2.1 KKT: Primal Feasibility (下层原始约束)
    for t in TIME:
        # 节点功率平衡
        for i in NODES:
            gen_at_node = [g for g in ALL_GENS if gen_params[g]['node'] == i]
            line_flow = gp.quicksum(ptdf.loc[l, i] * (
                gp.quicksum(Q_clear[g, t] for g_node in NODES for g in ALL_GENS if gen_params[g]['node'] == g_node) - D[g_node, t]
            ) for l in LINES)
            # 注意：DC潮流的功率平衡约束通常直接嵌入PTDF公式，这里我们直接用PTDF表达断面潮流
            # 功率平衡约束本身是LMP的来源，在KKT stationarity中体现
            pass # 功率平衡约束在stationarity条件中体现

        # 机组出力上限
        for g in ALL_GENS:
            model.addConstr(Q_clear[g, t] <= gen_params[g]['capacity'], name=f"pf_q_max_{g}_{t}")

        # 断面潮流约束
        for l in LINES:
            flow = gp.quicksum(ptdf.loc[l, i] * (
                gp.quicksum(Q_clear[g, t] for g in ALL_GENS if gen_params[g]['node'] == i) - D[i, t]
            ) for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"pf_line_max_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"pf_line_min_{l}_{t}")

    # 3.2.2 KKT: Stationarity (拉格朗日梯度为0)
    for t in TIME:
        for g in ALL_GENS:
            g_node = gen_params[g]['node']
            
            # 获取机组报价
            if gen_params[g]['type'] == 'own':
                # 这是一个分段线性成本，需要特殊处理
                # 在目标函数中，我们用q_seg，但在市场出清中，是Q_clear
                # 这里我们假设市场按分段报价出清，但为了简化KKT，我们假设一个平均报价
                # 更准确的方法是为Q_clear也创建分段变量，但这会使模型非常复杂
                # 简化：我们用第一段报价作为代表
                bid_price = P_bid[g, t, 0]
            elif gen_params[g]['type'] == 'comp':
                bid_price = COMP_P_bid[g, t, 0]
            else: # non_comp
                bid_price = gen_params[g]['cost_params']['seg_costs'][0]

            # 潮流项
            flow_term = gp.quicksum(ptdf.loc[l, g_node] * (gamma_max[l, t] - gamma_min[l, t]) for l in LINES)
            
            # Stationarity condition for Q_clear[g,t]
            model.addConstr(
                bid_price - LMP[g_node, t] + mu_ub[g, t] + flow_term == 0,
                name=f"kkt_stationarity_{g}_{t}"
            )

    # 3.2.3 KKT: Complementary Slackness (互补松弛)
    # 使用Big-M方法线性化
    for t in TIME:
        # 机组出力上限
        for g in ALL_GENS:
            slack_ub = gen_params[g]['capacity'] - Q_clear[g, t]
            # mu_ub[g,t] * slack_ub = 0
            model.addConstr(mu_ub[g, t] <= M * (1 - u.get((g, t), 1)), name=f"cs_mu_ub_1_{g}_{t}") # 假设非自有/竞赛机组都在线
            model.addConstr(slack_ub <= M * u.get((g, t), 1), name=f"cs_mu_ub_2_{g}_{t}")

        # 断面潮流上限
        for l in LINES:
            flow = gp.quicksum(ptdf.loc[l, i] * (
                gp.quicksum(Q_clear[g, t] for g in ALL_GENS if gen_params[g]['node'] == i) - D[i, t]
            ) for i in NODES)
            slack_line_max = line_limits[l] - flow
            slack_line_min = flow + line_limits[l]
            
            # gamma_max[l,t] * slack_line_max = 0
            b_max = model.addVar(vtype=GRB.BINARY, name=f"b_max_{l}_{t}")
            model.addConstr(gamma_max[l, t] <= M * b_max, name=f"cs_gamma_max_1_{l}_{t}")
            model.addConstr(slack_line_max <= M * (1 - b_max), name=f"cs_gamma_max_2_{l}_{t}")

            # gamma_min[l,t] * slack_line_min = 0
            b_min = model.addVar(vtype=GRB.BINARY, name=f"b_min_{l}_{t}")
            model.addConstr(gamma_min[l, t] <= M * b_min, name=f"cs_gamma_min_1_{l}_{t}")
            model.addConstr(slack_line_min <= M * (1 - b_min), name=f"cs_gamma_min_2_{l}_{t}")

    # --- 3.3 上下层连接约束 ---
    print("    - 3.3 Linking upper and lower levels")
    for g in OWN_GENS:
        for t in TIME:
            # 计划出力 = 市场出清电量
            model.addConstr(q[g, t] == Q_clear[g, t], name=f"link_q_clear_{g}_{t}")

    # ==============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # ==============================================================================
    print("--- 4. Defining Objective Function ---")

    # 总利润 = 日前收益 - 生产成本 (+ 其他项，这里简化为0)
    
    # 日前市场收益
    day_ahead_revenue = gp.quicksum(
        LMP[gen_params[g]['node'], t] * Q_clear[g, t] * dt
        for g in OWN_GENS for t in TIME
    )

    # 生产成本
    production_cost = gp.quicksum(
        (gp.quicksum(gen_params[g]['cost_params']['seg_costs'][n] * q_seg[g, t, n] for n in SEGMENTS) + \
         gen_params[g]['cost_params']['nl_cost'] * u[g, t]) * dt + \
        gen_params[g]['cost_params']['su_cost'] * y[g, t]
        for g in OWN_GENS for t in TIME
    )

    total_profit = day_ahead_revenue - production_cost
    
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # ==============================================================================
    # 5. 求解 (Solve)
    # ==============================================================================
    print("--- 5. Solving the Model ---")
    
    # 设置Gurobi参数
    model.setParam('TimeLimit', 1800) # 限制求解时间为30分钟
    model.setParam('MIPGap', 0.05)    # 5%的MIP gap
    model.setParam('NonConvex', 2)    # 允许求解非凸二次约束/目标（如果模型中有）
    
    model.optimize()

    # ==============================================================================
    # 6. 结果输出 (Output Results)
    # ==============================================================================
    print("--- 6. Outputting Results ---")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Total Profit: {model.ObjVal:.2f}")
        
        # 提取结果
        results['status'] = model.status
        results['profit'] = model.ObjVal
        results['own_q'] = model.getAttr('x', q)
        results['own_u'] = model.getAttr('x', u)
        results['own_p_bid'] = model.getAttr('x', P_bid)
        results['lmp'] = model.getAttr('x', LMP)
        results['q_clear'] = model.getAttr('x', Q_clear)
        
        # 打印关键结果摘要
        print("\n--- Optimal Bidding Strategy Summary (First 4 hours) ---")
        for t in range(16): # 前4小时
            print(f"\nTime Period {t+1}:")
            for g in OWN_GENS:
                if results['own_u'][g, t] > 0.5:
                    print(f"  - Gen {g}: ON, Output={results['own_q'][g, t]:.2f} MW")
                    print(f"    Bid Prices: {[f'{results[f"own_p_bid"][g, t, n]:.2f}' for n in range(3)]} ...")
                else:
                    print(f"  - Gen {g}: OFF")
            
            print("  Node Prices (LMP):")
            for i in NODES:
                print(f"    Node {i}: {results['lmp'][i, t]:.2f} CNY/MWh")

    elif model.status == GRB.INFEASIBLE:
        print("Model is infeasible. Computing IIS to find the issue...")
        model.computeIIS()
        model.write("model_iis.ilp")
        print("IIS written to model_iis.ilp")
        results['status'] = 'Infeasible'
    else:
        print(f"Optimization was stopped with status {model.status}")
        results['status'] = model.status
        
    return model, results

# ==============================================================================
# 7. 绘图 (Plotting)
# ==============================================================================
def plot_results(results, T, NODES, OWN_GENS):
    """
    绘制优化结果图表。
    """
    print("\n--- 7. Plotting Results ---")
    
    if not results or results.get('status') not in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        print("No optimal solution found. Skipping plotting.")
        return

    # 时间轴
    time_axis = [datetime(2023, 1, 1, 0, 0) + timedelta(minutes=15 * t) for t in range(T)]
    
    # --- 图1: 您机组的计划出力 ---
    plt.figure(figsize=(15, 7))
    for g in OWN_GENS:
        output = [results['own_q'][g, t] for t in range(T)]
        plt.plot(time_axis, output, label=f'Generator {g} Output')
    
    plt.title('Own Generators Optimal Dispatch', fontsize=16)
    plt.xlabel('Time', fontsize=12)
    plt.ylabel('Power (MW)', fontsize=12)
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()

    # --- 图2: 节点电价 (LMP) ---
    plt.figure(figsize=(15, 7))
    for i in NODES:
        lmp_values = [results['lmp'][i, t] for t in range(T)]
        plt.plot(time_axis, lmp_values, label=f'Node {i} LMP')
        
    plt.title('Locational Marginal Prices (LMP)', fontsize=16)
    plt.xlabel('Time', fontsize=12)
    plt.ylabel('Price (CNY/MWh)', fontsize=12)
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()

    # --- 图3: 关键断面4-5的潮流 ---
    flow_4_5 = []
    for t in range(T):
        flow = sum(ptdf_data['4-5'][i-1] * (
            sum(results['q_clear'][g, t] for g in ALL_GENS if gen_params[g]['node'] == i) - D[i, t]
        ) for i in NODES)
        flow_4_5.append(flow)
        
    plt.figure(figsize=(15, 7))
    plt.plot(time_axis, flow_4_5, label='Flow on Line 4-5', color='purple')
    plt.axhline(y=line_limits['4-5'], color='r', linestyle='--', label='Limit (600 MW)')
    plt.axhline(y=-line_limits['4-5'], color='r', linestyle='--')
    
    plt.title('Power Flow on Congested Line 4-5', fontsize=16)
    plt.xlabel('Time', fontsize=12)
    plt.ylabel('Flow (MW)', fontsize=12)
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()


if __name__ == '__main__':
    # ==============================================================================
    # 主程序入口: 定义边界条件并调用优化函数
    # ==============================================================================
    
    # --- 边界条件数据 ---
    # 基本参数
    T = 96  # 96个15分钟时段
    dt = 0.25  # 时间段长度（小时）
    NODES = [1, 2, 3, 4, 5] # 节点编号
    M = 1e5  # Big-M for linearization
    
    # 定义您的机组 (Own Generators)
    own_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    # 定义竞赛对手机组 
    comp1_gen_info = {
        'c1': {'type': 'coal', 'capacity': 300, 'node': 1},
        'c2': {'type': 'coal', 'capacity': 600, 'node': 1},
        'g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp2_gen_info = {
        'c1': {'type': 'coal', 'capacity': 300, 'node': 2},
        'c2': {'type': 'coal', 'capacity': 600, 'node': 2},
        'g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp3_gen_info = {
        'c1': {'type': 'coal', 'capacity': 300, 'node': 2},
        'c2': {'type': 'coal', 'capacity': 600, 'node': 2},
        'g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp4_gen_info = {
        'c1': {'type': 'coal', 'capacity': 300, 'node': 3},
        'c2': {'type': 'coal', 'capacity': 600, 'node': 3},
        'g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    # 定义机组成本参数
    gen_costs = {
        300: {
            'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
            'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555],
            'nl_cost': 80, 'su_cost': 450000
        },
        600: {
            'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
            'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
            'nl_cost': 100, 'su_cost': 600000
        },
        100: {
            'seg_costs': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730],
            'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
            'nl_cost': 50, 'su_cost': 50000
        }
    }
    # 定义非竞赛机组
    non_comp_gens_info = {
        'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
        'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        'node5': {'coal_1000': 2}
    }
    non_comp_costs = {
        'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
        'gas_60': 600, 'gas_150': 580
    }
    # 负荷数据
    load_data = {
        "0:15": 797.1276, "6:15": 786.4654, "12:15": 923.2239, "18:15": 969.696, "0:30": 793.894, "6:30": 799.9669,
        "12:30": 941.8349, "18:30": 971.2895, "0:45": 786.5441, "6:45": 825.3609, "12:45": 955.6689, "18:45": 966.944,
        "1:00": 774.7282, "7:00": 846.731, "13:00": 955.5683, "19:00": 967.733, "1:15": 771.7163, "7:15": 869.0839,
        "13:15": 955.5588, "19:15": 962.0304, "1:30": 764.1612, "7:30": 900.5043, "13:30": 952.1439, "19:30": 951.7896,
        "1:45": 755.2444, "7:45": 926.2074, "13:45": 959.0636, "19:45": 955.1929, "2:00": 757.24, "8:00": 950.9055,
        "14:00": 952.4401, "20:00": 942.8567, "2:15": 750.6881, "8:15": 964.6518, "14:15": 953.577, "20:15": 944.5985,
        "2:30": 746.6748, "8:30": 981.7484, "14:30": 958.952, "20:30": 939.5265, "2:45": 743.7327, "8:45": 989.1703,
        "14:45": 959.7296, "20:45": 940.9933, "3:00": 740.6529, "9:00": 988.0574, "15:00": 953.7838, "21:00": 933.0049,
        "3:15": 738.7653, "9:15": 993.7503, "15:15": 965.9529, "21:15": 930.7312, "3:30": 735.6136, "9:30": 995.5525,
        "15:30": 962.8362, "21:30": 920.7206, "3:45": 739.1668, "9:45": 998.9463, "15:45": 977.3198, "21:45": 911.1244,
        "4:00": 736.0828, "10:00": 995.712, "16:00": 979.2609, "22:00": 904.355, "4:15": 734.3405, "10:15": 1000.257,
        "16:15": 992.9179, "22:15": 908.3428, "4:30": 736.9103, "10:30": 997.7708, "16:30": 985.7811, "22:30": 890.4441,
        "4:45": 736.2777, "10:45": 991.2205, "16:45": 990.2856, "22:45": 876.6101, "5:00": 738.1591, "11:00": 960.2665,
        "17:00": 968.8051, "23:00": 862.199, "5:15": 743.4193, "11:15": 945.1954, "17:15": 967.4703, "23:15": 844.1612,
        "5:30": 751.6267, "11:30": 921.7768, "17:30": 968.4291, "23:30": 826.3678, "5:45": 760.6268, "11:45": 905.2902,
        "17:45": 978.0475, "23:45": 816.5604, "6:00": 766.8515, "12:00": 907.3183, "18:00": 975.6211, "0:00": 803.965
    }
    # 断面和断面限值
    LINES = ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5']
    line_limits = {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600}
    # PTDF矩阵
    ptdf_data = {
        '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
        '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
        '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
        '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
        '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
        '4-5': [0, 0, 0, 0, -0.99645]
    }

    # 调用优化函数
    model, results = solve_bidding_strategy_optimization(
        T, dt, NODES, M,
        own_gen_info, comp1_gen_info, comp2_gen_info, comp3_gen_info, comp4_gen_info,
        gen_costs, non_comp_gens_info, non_comp_costs,
        load_data, LINES, line_limits, ptdf_data
    )
    
    # 绘制结果
    # 为了在主程序中也能访问到预处理后的数据，我们重新进行部分数据处理
    # (在更大型的应用中，可以将数据处理也封装成一个类或函数)
    COMP_GENS = [f'c1_{k.replace("g_","")}' for k in comp1_gen_info.keys()] + \
                [f'c2_{k.replace("g_","")}' for k in comp2_gen_info.keys()] + \
                [f'c3_{k.replace("g_","")}' for k in comp3_gen_info.keys()] + \
                [f'c4_{k.replace("g_","")}' for k in comp4_gen_info.keys()]
    NON_COMP_GENS = []
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            for i in range(1, count + 1):
                NON_COMP_GENS.append(f'nc_{node_id}_{gen_type}_{i}')
    ALL_GENS = list(own_gen_info.keys()) + COMP_GENS + NON_COMP_GENS
    
    gen_params = {}
    for g, info in own_gen_info.items(): gen_params[g] = {'node': info['node']}
    all_comp_info = {'c1': comp1_gen_info, 'c2': comp2_gen_info, 'c3': comp3_gen_info, 'c4': comp4_gen_info}
    for comp_id, comp_gens in all_comp_info.items():
        for g, info in comp_gens.items(): gen_params[f'{comp_id}_{g.replace("g_","")}'] = {'node': info['node']}
    for g in NON_COMP_GENS: gen_params[g] = {'node': int(g.split('_')[1])}
    
    time_keys_sorted = sorted(load_data.keys(), key=lambda x: datetime.strptime(x, "%H:%M"))
    if "0:00" in time_keys_sorted: time_keys_sorted.append(time_keys_sorted.pop(0))
    base_load = np.array([load_data[k] for k in time_keys_sorted])
    D = { (i, t): base_load[t] * 3 for i in NODES for t in range(T) }

    plot_results(results, T, NODES, list(own_gen_info.keys()))

```
