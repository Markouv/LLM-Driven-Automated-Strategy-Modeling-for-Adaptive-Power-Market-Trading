import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def solve_generator_bidding_strategy(boundary_conditions):
    """
    根据给定的边界条件，求解发电机组在日前市场中的最优报价与启停策略。

    Args:
        boundary_conditions (dict): 包含所有模型所需参数的字典。
                                    - 'my_units': 我方机组信息
                                    - 'price_forecast': 节点电价预测
                                    - 'T': 时段总数 (96)
                                    - 'dt': 每个时段的小时数 (0.25)

    Returns:
        dict: 包含求解结果的字典，如机组出力、状态、总利润和可视化图表。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 从边界条件中提取数据
    my_units_data = boundary_conditions['my_units']
    price_forecast_data = boundary_conditions['price_forecast']
    T = boundary_conditions.get('T', 96)
    dt = boundary_conditions.get('dt', 0.25)

    # 集合定义
    G = list(my_units_data.keys())  # 我方机组集合
    TIME = range(1, T + 1)          # 时段集合 {1, 2, ..., 96}

    # 将预测电价转换为Pandas DataFrame以便于访问
    price_forecast_df = pd.DataFrame(price_forecast_data).set_index('time')

    # 提取各机组参数
    params = {}
    for g in G:
        params[g] = my_units_data[g]
        # 确保成本分段信息是排序好的
        params[g]['cost_segments'] = sorted(params[g]['cost_segments'], key=lambda x: x['power_upper_bound'])
        params[g]['num_segments'] = len(params[g]['cost_segments'])

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining optimization model and variables...")
    
    model = gp.Model("Generator_Bidding_Strategy")

    # --- 决策变量 ---
    # 机组运行状态变量
    u = model.addVars(G, TIME, vtype=GRB.BINARY, name="u") # 开机状态
    y = model.addVars(G, TIME, vtype=GRB.BINARY, name="y") # 启动动作
    z = model.addVars(G, TIME, vtype=GRB.BINARY, name="z") # 停机动作

    # 机组出力变量
    q = model.addVars(G, TIME, vtype=GRB.CONTINUOUS, lb=0, name="q") # 总出力
    q_seg = {} # 分段出力
    for g in G:
        num_seg = params[g]['num_segments']
        q_seg[g] = model.addVars(TIME, range(1, num_seg + 1), vtype=GRB.CONTINUOUS, lb=0, name=f"q_seg_{g}")

    # 日前市场申报变量 (根据模型，这些是中间变量或可由其他变量确定)
    # P_bid_da: 根据模型约束(12)，这是一个固定值，等于边际成本，不是决策变量
    # Q_bid_da: 根据模型约束(9)，与开机状态和最大容量有关
    # delta: 出清分段指示变量
    delta = {}
    for g in G:
        num_seg = params[g]['num_segments']
        delta[g] = model.addVars(TIME, range(1, num_seg + 1), vtype=GRB.BINARY, name=f"delta_{g}")

    # 出清结果变量 (根据模型，这些是中间变量)
    # P_clear_da: 根据模型约束(13)，这是一个外生参数
    # Q_clear_da: 根据模型约束(14)和(17)，等于物理出力q

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    for g in G:
        # 提取机组参数
        p = params[g]
        Q_max = p['capacity']
        Q_eco_min = p['eco_min']
        U0 = p['initial_status']
        num_seg = p['num_segments']
        
        # 成本和出力分段信息
        C_seg = {i+1: seg['cost'] for i, seg in enumerate(p['cost_segments'])}
        Q_seg_max = {i+1: seg['power_upper_bound'] - seg['power_lower_bound'] for i, seg in enumerate(p['cost_segments'])}

        for t in TIME:
            # --- 约束 1 & 2: 机组运行逻辑约束 ---
            if t == 1:
                model.addConstr(u[g, t] - U0 == y[g, t] - z[g, t], name=f"logic_t1_{g}")
            else:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

            # --- 约束 3: 出力上下限 ---
            model.addConstr(q[g, t] >= Q_eco_min * u[g, t], name=f"min_power_{g}_{t}")
            model.addConstr(q[g, t] <= Q_max * u[g, t], name=f"max_power_{g}_{t}")

            # --- 约束 4-6: 物理约束 (根据补充信息，不考虑) ---
            # 爬坡/滑坡、最小开停机时间被忽略

            # --- 约束 7 & 8: 出力与分段成本结构 ---
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g][t, n] for n in range(1, num_seg + 1)), name=f"total_q_{g}_{t}")
            for n in range(1, num_seg + 1):
                model.addConstr(q_seg[g][t, n] <= Q_seg_max[n], name=f"seg_q_max_{g}_{t}_{n}")

            # --- 约束 9-17: 日前市场申报与出清关系 ---
            # 约束(12) P_bid = C_seg 是一个策略，直接在模型中使用C_seg
            # 约束(13) P_clear = P_forecast 是一个假设，直接使用预测价格
            node = p['node']
            P_clear_da = price_forecast_df.loc[t, f'Node_{node}']

            # 约束(15) & (16): 外生出清价格决定了被出清的分段
            # 约束(16) 分段选择唯一性
            model.addConstr(gp.quicksum(delta[g][t, n] for n in range(1, num_seg + 1)) == u[g, t], name=f"delta_unique_{g}_{t}")
            
            # 约束(15) 出清价格与报价关系
            # 定义一个辅助表达式来表示每个分段的报价
            P_bid = C_seg.copy()
            P_bid[0] = -200 # 虚拟的第0段价格
            M = 1e5  # 大M值
            
            for n in range(1, num_seg):
                # 使用大M法线性化：if delta[g,t,n] == 1, then P_bid[n-1] <= P_clear_da <= P_bid[n]
                # 由于P_clear_da和P_bid都是常数，我们需要将约束写成包含变量的形式
                # 当delta[g][t, n] = 1时，必须满足：P_bid[n-1] <= P_clear_da <= P_bid[n]
                # 使用大M法：0 <= (P_clear_da - P_bid[n-1]) + M * (1 - delta[g][t, n])
                #           0 <= (P_bid[n] - P_clear_da) + M * (1 - delta[g][t, n])
                # 但这样左边还是常数，需要重新构造
                # 正确的方式：使用辅助变量或者直接判断常数关系
                # 由于这些都是常数，我们可以用不同的方法：只有当价格确实落在范围内时，delta才能为1
                # 使用约束：如果价格不在范围内，delta必须为0
                price_diff_lower = P_clear_da - P_bid[n]  # 如果>=0，说明价格>=下界
                price_diff_upper = P_bid[n+1] - P_clear_da    # 如果>=0，说明价格<=上界
                # 如果价格不在范围内，强制delta=0
                # 使用大M法：如果价格<下界或价格>上界，则delta=0
                if price_diff_lower < 0:  # 价格低于下界
                    model.addConstr(delta[g][t, n] == 0, name=f"price_too_low_{g}_{t}_{n}")
                elif price_diff_upper <= 0:  # 价格高于上界
                    model.addConstr(delta[g][t, n] == 0, name=f"price_too_high_{g}_{t}_{n}")
                # 如果价格在范围内，delta可以通过其他约束自由选择（由唯一性约束控制）
            if P_clear_da < P_bid[num_seg]:
                model.addConstr(delta[g][t, num_seg] == 0, name=f"price_too_low_{g}_{t}_{num_seg}")

            # 约束(14) & (17): 物理出力与被出清电量对齐
            # q_g,t = Q_clear_da
            # Q_clear_da 是由价格决定的。如果价格落在第n段，则前n-1段满发，第n段部分或全发
            for n in range(1, num_seg + 1):
                # 如果价格落在第n段 (delta=1)，则前n-1段必须满发
                # 使用大M法：q_seg[g][t, k] >= Q_seg_max[k] - M * (1 - delta[g][t, n])
                #           q_seg[g][t, k] <= Q_seg_max[k] + M * (1 - delta[g][t, n])
                for k in range(1, n):
                    model.addConstr(q_seg[g][t, k] >= Q_seg_max[k] - M * (1 - delta[g][t, n]), name=f"fill_prev_seg_lower_{g}_{t}_{n}_{k}")
                    model.addConstr(q_seg[g][t, k] <= Q_seg_max[k] + M * (1 - delta[g][t, n]), name=f"fill_prev_seg_upper_{g}_{t}_{n}_{k}")
                # 如果价格落在第n段 (delta=1)，则n段之后的分段出力为0
                # 使用大M法：q_seg[g][t, k] <= M * (1 - delta[g][t, n])
                for k in range(n + 1, num_seg + 1):
                    model.addConstr(q_seg[g][t, k] <= M * (1 - delta[g][t, n]), name=f"zero_after_seg_{g}_{t}_{n}_{k}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining the objective function...")

    # 日前市场销售收入
    pi_da = gp.quicksum(
        price_forecast_df.loc[t, f'Node_{params[g]["node"]}'] * q[g, t] * dt
        for g in G for t in TIME
    )

    # 总发电成本
    cost_total = gp.quicksum(
        # 变动成本
        gp.quicksum(params[g]['cost_segments'][n-1]['cost'] * q_seg[g][t, n] for n in range(1, params[g]['num_segments'] + 1)) * dt +
        # 空载成本
        params[g]['no_load_cost'] * u[g, t] * dt +
        # 启动成本
        params[g]['startup_cost'] * y[g, t]
        for g in G for t in TIME
    )
    
    # 中长期合约收益 (根据补充信息，设为0)
    pi_lt = 0

    # 总利润
    total_profit = pi_da - cost_total + pi_lt
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the optimization problem...")
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Output Results)
    # =============================================================================
    print("6. Processing and printing results...")
    
    results = {}
    if model.status == GRB.OPTIMAL:
        print(f"\nOptimal solution found. Total Profit: {model.ObjVal:,.2f} 元")
        
        # 提取结果到DataFrame
        # 创建时间索引：从00:00开始，每15分钟一个时段
        time_index = pd.date_range("2024-01-01 00:00", periods=T, freq="15min")
        results_df = pd.DataFrame(index=time_index)
        
        total_revenue = 0
        total_cost = 0
        
        for g in G:
            results_df[f'Status_{g}'] = [u[g, t].X for t in TIME]
            results_df[f'Power_{g}'] = [q[g, t].X for t in TIME]
            
            unit_revenue = sum(price_forecast_df.loc[t, f'Node_{params[g]["node"]}'] * q[g, t].X * dt for t in TIME)
            unit_startup_cost = sum(params[g]['startup_cost'] * y[g, t].X for t in TIME)
            unit_no_load_cost = sum(params[g]['no_load_cost'] * u[g, t].X * dt for t in TIME)
            unit_var_cost = sum(sum(params[g]['cost_segments'][n-1]['cost'] * q_seg[g][t, n].X for n in range(1, params[g]['num_segments'] + 1)) * dt for t in TIME)
            unit_total_cost = unit_startup_cost + unit_no_load_cost + unit_var_cost
            unit_profit = unit_revenue - unit_total_cost
            
            total_revenue += unit_revenue
            total_cost += unit_total_cost
            
            print(f"\n--- Results for Unit: {g} ---")
            print(f"  - Total Revenue: {unit_revenue:,.2f} 元")
            print(f"  - Total Cost: {unit_total_cost:,.2f} 元 (Startup: {unit_startup_cost:,.0f}, No-load: {unit_no_load_cost:,.0f}, Variable: {unit_var_cost:,.0f})")
            print(f"  - Profit: {unit_profit:,.2f} 元")

        print("\n--- Aggregated Results ---")
        print(f"  - Total Day-Ahead Revenue: {total_revenue:,.2f} 元")
        print(f"  - Total Generation Cost: {total_cost:,.2f} 元")
        print(f"  - Net Profit (from objective): {model.ObjVal:,.2f} 元")

        results['status'] = 'Optimal'
        results['total_profit'] = model.ObjVal
        results['results_df'] = results_df
        results['params'] = params
        results['price_forecast_df'] = price_forecast_df
    else:
        print("Optimization was not successful. Status code:", model.status)
        results['status'] = 'Infeasible or Unbounded'

    # =============================================================================
    # 7. 绘图 (Plotting)
    # =============================================================================
    print("7. Generating plots...")
    
    if results.get('status') == 'Optimal':
        fig, axes = plt.subplots(3, 1, figsize=(15, 12), sharex=True)
        fig.suptitle('Optimal Generation Schedule and Market Prices', fontsize=16)
        
        df = results['results_df']
        
        # --- 图1: 各机组出力 ---
        ax1 = axes[0]
        for g in G:
            ax1.plot(df.index, df[f'Power_{g}'], label=f'Power Output {g}')
        ax1.set_ylabel('Power Output (MW)')
        ax1.set_title('Unit Power Dispatch')
        ax1.legend()
        ax1.grid(True, linestyle='--', alpha=0.6)

        # --- 图2: 各机组启停状态 ---
        ax2 = axes[1]
        for i, g in enumerate(G):
            # 使用填充图来表示开机状态
            ax2.fill_between(df.index, i - 0.4, i + 0.4, where=df[f'Status_{g}'] > 0.5, 
                             label=f'Unit {g} ON', alpha=0.7)
        ax2.set_yticks(range(len(G)))
        ax2.set_yticklabels(G)
        ax2.set_ylabel('Unit Status')
        ax2.set_title('Unit Commitment Status')
        ax2.set_ylim(-0.5, len(G) - 0.5)
        ax2.legend()

        # --- 图3: 节点电价预测 ---
        ax3 = axes[2]
        unique_nodes = sorted(list(set(p['node'] for p in params.values())))
        for node in unique_nodes:
            ax3.plot(df.index, price_forecast_df[f'Node_{node}'], label=f'Predicted Price Node {node}')
        ax3.set_xlabel('Time of Day')
        ax3.set_ylabel('Price (Yuan/MWh)')
        ax3.set_title('Day-Ahead Nodal Price Forecast')
        ax3.legend()
        ax3.grid(True, linestyle='--', alpha=0.6)
        
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        
        results['figure'] = fig
        plt.show()

    return results

if __name__ == '__main__':
    # =============================================================================
    # 主程序入口: 定义边界条件并调用求解函数
    # =============================================================================
    
    # 假设我方是第4支队伍，燃煤机组在节点4，燃气机组在节点5
    my_team_node_coal = 4
    my_team_node_gas = 5

    # 定义边界条件字典
    boundary_conditions = {
        'T': 96,
        'dt': 0.25,
        'my_units': {
            'Coal_300MW': {
                'type': 'coal',
                'node': my_team_node_coal,
                'capacity': 300,
                'eco_min': 150,
                'no_load_cost': 80,
                'startup_cost': 450000,
                'initial_status': 1, # 初始开机
                'cost_segments': [
                    {'power_lower_bound': 0, 'power_upper_bound': 150, 'cost': 280},
                    {'power_lower_bound': 150, 'power_upper_bound': 166.67, 'cost': 300},
                    {'power_lower_bound': 166.67, 'power_upper_bound': 183.33, 'cost': 320},
                    {'power_lower_bound': 183.33, 'power_upper_bound': 200, 'cost': 340},
                    {'power_lower_bound': 200, 'power_upper_bound': 216.67, 'cost': 360},
                    {'power_lower_bound': 216.67, 'power_upper_bound': 233.33, 'cost': 380},
                    {'power_lower_bound': 233.33, 'power_upper_bound': 250, 'cost': 400},
                    {'power_lower_bound': 250, 'power_upper_bound': 266.67, 'cost': 420},
                    {'power_lower_bound': 266.67, 'power_upper_bound': 283.33, 'cost': 440},
                    {'power_lower_bound': 283.33, 'power_upper_bound': 300, 'cost': 460},
                ]
            },
            'Coal_600MW': {
                'type': 'coal',
                'node': my_team_node_coal,
                'capacity': 600,
                'eco_min': 300,
                'no_load_cost': 100,
                'startup_cost': 600000,
                'initial_status': 1, # 初始开机
                'cost_segments': [
                    {'power_lower_bound': 0, 'power_upper_bound': 300, 'cost': 230},
                    {'power_lower_bound': 300, 'power_upper_bound': 333.33, 'cost': 250},
                    {'power_lower_bound': 333.33, 'power_upper_bound': 366.67, 'cost': 270},
                    {'power_lower_bound': 366.67, 'power_upper_bound': 400, 'cost': 290},
                    {'power_lower_bound': 400, 'power_upper_bound': 433.33, 'cost': 310},
                    {'power_lower_bound': 433.33, 'power_upper_bound': 466.67, 'cost': 330},
                    {'power_lower_bound': 466.67, 'power_upper_bound': 500, 'cost': 350},
                    {'power_lower_bound': 500, 'power_upper_bound': 533.33, 'cost': 370},
                    {'power_lower_bound': 533.33, 'power_upper_bound': 566.67, 'cost': 390},
                    {'power_lower_bound': 566.67, 'power_upper_bound': 600, 'cost': 410},
                ]
            },
            'Gas_100MW': {
                'type': 'gas',
                'node': my_team_node_gas,
                'capacity': 100,
                'eco_min': 50,
                'no_load_cost': 50,
                'startup_cost': 50000,
                'initial_status': 1, # 初始开机
                'cost_segments': [
                    {'power_lower_bound': 0, 'power_upper_bound': 50, 'cost': 550},
                    {'power_lower_bound': 50, 'power_upper_bound': 55.56, 'cost': 570},
                    {'power_lower_bound': 55.56, 'power_upper_bound': 61.11, 'cost': 590},
                    {'power_lower_bound': 61.11, 'power_upper_bound': 66.67, 'cost': 610},
                    {'power_lower_bound': 66.67, 'power_upper_bound': 72.22, 'cost': 630},
                    {'power_lower_bound': 72.22, 'power_upper_bound': 77.78, 'cost': 650},
                    {'power_lower_bound': 77.78, 'power_upper_bound': 83.33, 'cost': 670},
                    {'power_lower_bound': 83.33, 'power_upper_bound': 88.89, 'cost': 690},
                    {'power_lower_bound': 88.89, 'power_upper_bound': 94.44, 'cost': 710},
                    {'power_lower_bound': 94.44, 'power_upper_bound': 100, 'cost': 730},
                ]
            }
        },
        'price_forecast': {
            'time': list(range(1, 97)),
            # 假设节点4和节点5的电价预测相同，实际应用中应使用不同的预测值
            # 这里为了演示，我们使用同一组预测数据
            'Node_4': [341.67, 334.31, 317.84, 291.56, 284.8, 267.87, 247.77, 252.19, 237.5, 228.44, 221.82, 214.9, 210.64, 203.58, 211.53, 204.64, 200, 205.77, 204.33, 208.26, 220, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.6, 575.29, 632.78, 688.35, 719.1, 757.8, 774.45, 771.91, 784.6, 788.62, 796.19, 789, 800, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.9, 766.82, 776.9, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.7, 728.45, 715.34, 691.64, 699.3, 670.83, 674.72, 663.26, 666.56, 648.71, 643.6, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
            'Node_5': [341.67, 334.31, 317.84, 291.56, 284.8, 267.87, 247.77, 252.19, 237.5, 228.44, 221.82, 214.9, 210.64, 203.58, 211.53, 204.64, 200, 205.77, 204.33, 208.26, 220, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.6, 575.29, 632.78, 688.35, 719.1, 757.8, 774.45, 771.91, 784.6, 788.62, 796.19, 789, 800, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.9, 766.82, 776.9, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.7, 728.45, 715.34, 691.64, 699.3, 670.83, 674.72, 663.26, 666.56, 648.71, 643.6, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77]
        }
    }
    
    # 调用函数求解
    final_results = solve_generator_bidding_strategy(boundary_conditions)
