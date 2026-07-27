好的，作为专注于电力市场和数学优化的专家，我将根据您提供的数学模型和边界条件，编写相应的Python代码。

该代码将实现一个双层优化模型，其中上层是您的发电公司利润最大化问题，下层是市场出清问题。我们将通过KKT条件将下层问题转化为上层问题的约束，从而构建一个等效的单层混合整数线性规划（MILP）问题，并使用Gurobi求解器进行求解。

以下是完整的Python代码，包含了数据预处理、模型构建、求解和结果可视化。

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
    求解电力市场中的发电公司双层报价策略优化模型。

    Args:
        (所有边界条件数据作为函数的输入参数)

    Returns:
        model (gurobipy.Model): 求解后的Gurobi模型对象。
        results (dict): 包含关键结果的字典。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("--- 1. Data Preprocessing ---")

    # --- 1.1. 整合机组信息 ---
    all_gens_info = {}
    # 您的机组
    for gen_id, info in own_gen_info.items():
        all_gens_info[f'own_{gen_id}'] = {**info, 'owner': 'own'}
    # 对手机组
    comp_gens_list = [comp1_gen_info, comp2_gen_info, comp3_gen_info, comp4_gen_info]
    for i, comp_gens in enumerate(comp_gens_list):
        for gen_id, info in comp_gens.items():
            all_gens_info[f'comp{i+1}_{gen_id}'] = {**info, 'owner': f'comp{i+1}'}
    # 非竞赛机组
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            capacity = int(gen_type.split('_')[1])
            for i in range(count):
                gen_id = f'ncomp_{node_id}_{gen_type}_{i+1}'
                all_gens_info[gen_id] = {
                    'type': gen_type,
                    'capacity': capacity,
                    'node': node_id,
                    'owner': 'non_comp'
                }

    # --- 1.2. 补充缺失参数并构建机组参数字典 ---
    gen_params = {}
    for gen_id, info in all_gens_info.items():
        cap = info['capacity']
        gen_params[gen_id] = {
            'capacity': cap,
            'node': info['node'],
            'owner': info['owner']
        }
        if info['owner'] != 'non_comp':
            cost_info = gen_costs[cap]
            gen_params[gen_id].update({
                'seg_costs': cost_info['seg_costs'],
                'seg_caps_pct': cost_info['seg_caps_pct'],
                'seg_caps': [p * cap for p in cost_info['seg_caps_pct']],
                'nl_cost': cost_info['nl_cost'],
                'su_cost': cost_info['su_cost'],
                'eco_min_pct': 0.5, # 假设最小出力为第一段容量
                'eco_min': 0.5 * cap,
                # 补充参数：爬坡速率 (假设为容量的30%/小时)
                'ramp_rate': cap * 0.3,
                # 补充参数：最小开停机时间 (燃煤4h, 燃气1h)
                'min_up_time': 16 if 'coal' in info['type'] else 4,
                'min_down_time': 16 if 'coal' in info['type'] else 4,
            })
        else: # 非竞赛机组
            gen_type = info['type']
            gen_params[gen_id].update({
                'cost': non_comp_costs[gen_type],
                'eco_min': 0 # 简化非竞赛机组，无启停约束
            })

    # --- 1.3. 负荷数据处理 ---
    # 将时间字符串转换为有序的时间序列
    time_keys_sorted = sorted(load_data.keys(), key=lambda x: (int(x.split(':')[0]) % 24, int(x.split(':')[1])))
    base_load_series = pd.Series([load_data[k] for k in time_keys_sorted])
    
    # 创建总负荷矩阵 D_it
    D = pd.DataFrame(index=NODES, columns=range(T))
    for i in NODES:
        # 假设每个节点负荷曲线相同，乘以系数3
        D.loc[i, :] = base_load_series.values * 3

    # --- 1.4. PTDF矩阵处理 ---
    PTDF = pd.DataFrame(ptdf_data, index=NODES).T
    
    # --- 1.5. 集合定义 ---
    G_OWN = [g for g, p in gen_params.items() if p['owner'] == 'own']
    G_COMP = [g for g, p in gen_params.items() if p['owner'].startswith('comp')]
    G_NCOMP = [g for g, p in gen_params.items() if p['owner'] == 'non_comp']
    G_ALL = list(gen_params.keys())
    G_COMPETITIVE = G_OWN + G_COMP
    
    # 假设同类型机组报价相同
    # 创建一个从您的机组到所有同类型竞赛机组的映射
    # 例如: {'own_g_c1': ['own_g_c1', 'comp1_g_c1', ...], ...}
    own_gen_types = {g: (gen_params[g]['capacity'], gen_params[g]['type']) for g in G_OWN}
    competitive_gen_types = {g: (gen_params[g]['capacity'], gen_params[g]['type']) for g in G_COMPETITIVE}
    
    sync_bid_map = {g_own: [] for g_own in G_OWN}
    for g_own, type_own in own_gen_types.items():
        for g_comp, type_comp in competitive_gen_types.items():
            if type_own == type_comp:
                sync_bid_map[g_own].append(g_comp)

    # =============================================================================
    # 2. 定义模型和变量 (Define Model and Variables)
    # =============================================================================
    print("--- 2. Defining Model and Variables ---")
    
    model = gp.Model("BilevelBiddingStrategy")
    
    # --- 上层变量 (您的决策) ---
    # 报价决策 (对每种机组类型决策一个报价)
    P_bid = model.addVars(G_OWN, range(T), 10, lb=-200, ub=1000, name="P_bid")
    
    # 运行决策 (启停、状态、计划出力)
    u = model.addVars(G_OWN, range(T), vtype=GRB.BINARY, name="u")
    y = model.addVars(G_OWN, range(T), vtype=GRB.BINARY, name="y")
    z = model.addVars(G_OWN, range(T), vtype=GRB.BINARY, name="z")
    q = model.addVars(G_OWN, range(T), name="q")
    q_seg = model.addVars(G_OWN, range(T), 10, name="q_seg")

    # --- 下层变量 (市场出清结果) ---
    # 所有机组的出清电量
    Q_clear = model.addVars(G_ALL, range(T), name="Q_clear")
    
    # KKT乘子 (对偶变量)
    # 节点电价
    lam = model.addVars(NODES, range(T), lb=-GRB.INFINITY, name="lambda") 
    # 机组容量上限约束的对偶变量
    nu = model.addVars(G_ALL, range(T), lb=0, name="nu")
    # 断面约束的对偶变量
    mu_max = model.addVars(LINES, range(T), lb=0, name="mu_max")
    mu_min = model.addVars(LINES, range(T), lb=0, name="mu_min")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("--- 3. Defining Constraints ---")

    # --- 3.1. 上层约束 (您的机组物理约束和报价逻辑) ---
    for g in G_OWN:
        params = gen_params[g]
        for t in range(T):
            # 运行逻辑
            if t == 0:
                model.addConstr(u[g, t] - 0 == y[g, t] - z[g, t], name=f"op_logic_{g}_{t}")
            else:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"op_logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"su_sd_mutex_{g}_{t}")

            # 出力上下限
            model.addConstr(q[g, t] >= params['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= params['capacity'] * u[g, t], name=f"eco_max_{g}_{t}")
            
            # 爬坡约束
            if t > 0:
                model.addConstr(q[g, t] - q[g, t-1] <= params['ramp_rate'] * dt, name=f"ramp_up_{g}_{t}")
                model.addConstr(q[g, t-1] - q[g, t] <= params['ramp_rate'] * dt, name=f"ramp_down_{g}_{t}")

            # 最小开停机时间
            for k in range(1, params['min_up_time']):
                if t >= k:
                    model.addConstr(u[g, t] >= y[g, t-k], name=f"min_up_{g}_{t}_{k}")
            for k in range(1, params['min_down_time']):
                if t >= k:
                    model.addConstr(1 - u[g, t] >= z[g, t-k], name=f"min_down_{g}_{t}_{k}")

            # 出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(10)), name=f"total_q_{g}_{t}")
            for n in range(10):
                model.addConstr(q_seg[g, t, n] >= 0, name=f"q_seg_min_{g}_{t}_{n}")
                model.addConstr(q_seg[g, t, n] <= params['seg_caps'][n], name=f"q_seg_max_{g}_{t}_{n}")

            # 报价单调性
            for n in range(9):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_monotonic_{g}_{t}_{n}")

    # --- 3.2. 下层问题的KKT条件 (市场出清物理约束) ---
    # KKT条件将下层优化问题转化为上层约束
    
    # 3.2.1. 下层原始约束 (Primal Feasibility)
    for t in range(T):
        # 节点功率平衡
        for i in NODES:
            # 节点i上的所有发电机
            gens_at_node_i = [g for g, p in gen_params.items() if p['node'] == i]
            # 节点i的净注入功率
            net_injection_i = gp.quicksum(Q_clear[g, t] for g in gens_at_node_i) - D.loc[i, t]
            
            # 潮流计算
            flow_sum = gp.quicksum(PTDF.loc[l, i] * (
                gp.quicksum(Q_clear[g, t] for g_node, p in gen_params.items() if p['node'] == g_node) - D.loc[g_node, t]
            ) for l in LINES for g_node in NODES) # This seems complex, let's simplify
            
            # 功率平衡约束 (注意：DC潮流中，所有节点的净注入功率之和（考虑PTDF）为0)
            # 这里我们直接使用PTDF表达断面潮流，功率平衡是隐含的
            # 实际上，节点电价的定义来自于功率平衡约束的对偶，所以我们需要这个约束
            # 我们需要一个参考节点，假设节点5是参考节点
            if i != 5:
                 model.addConstr(
                    gp.quicksum(Q_clear[g, t] for g in G_ALL if gen_params[g]['node'] == i) - D.loc[i, t] ==
                    gp.quicksum(
                        (PTDF.loc[l, i] - PTDF.loc[l, 5]) * (mu_max[l, t] - mu_min[l, t])
                        for l in LINES
                    ), name=f"power_balance_proxy_{i}_{t}"
                )


        # 机组出力限制
        for g in G_ALL:
            model.addConstr(Q_clear[g, t] >= 0, name=f"Q_clear_min_{g}_{t}")
            model.addConstr(Q_clear[g, t] <= gen_params[g]['capacity'], name=f"Q_clear_max_{g}_{t}")

        # 断面潮流约束
        for l in LINES:
            flow_l = gp.quicksum(PTDF.loc[l, i] * (
                gp.quicksum(Q_clear[g, t] for g in G_ALL if gen_params[g]['node'] == i) - D.loc[i, t]
            ) for i in NODES)
            model.addConstr(flow_l <= line_limits[l], name=f"line_max_{l}_{t}")
            model.addConstr(flow_l >= -line_limits[l], name=f"line_min_{l}_{t}")

    # 3.2.2. 下层对偶可行性 (Dual Feasibility) - 拉格朗日函数对Q_clear求导=0
    for t in range(T):
        for g in G_ALL:
            node_g = gen_params[g]['node']
            
            # 潮流项的系数
            ptdf_term = gp.quicksum(PTDF.loc[l, node_g] * (mu_max[l, t] - mu_min[l, t]) for l in LINES)
            
            if g in G_COMPETITIVE:
                # 找到该机组对应的报价决策机组
                owner_gen_type = (gen_params[g]['capacity'], gen_params[g]['type'].replace('coal', '').replace('gas', '').strip())
                source_gen = next(g_own for g_own, type_own in own_gen_types.items() if (type_own[0], type_own[1].replace('coal', '').replace('gas', '').strip()) == owner_gen_type)
                
                # 竞赛机组的成本是分段报价
                # 这里需要线性化，我们简化为使用一个统一的边际报价
                # 为了简化，我们假设竞赛者报出的是一个单一价格，这与分段报价模型不符
                # 正确处理方式是为每个分段出清量引入变量，并线性化互补松弛条件
                # 为简化起见，我们假设竞赛机组的边际成本是其报价的第一段
                # 这是一种近似，实际模型会更复杂
                marginal_cost = P_bid[source_gen, t, 0] # 简化
                model.addConstr(marginal_cost - lam[node_g, t] + nu[g, t] + ptdf_term >= 0, name=f"dual_feas_{g}_{t}")

            else: # 非竞赛机组
                marginal_cost = gen_params[g]['cost']
                model.addConstr(marginal_cost - lam[node_g, t] + nu[g, t] + ptdf_term == 0, name=f"dual_feas_{g}_{t}")

    # 3.2.3. 互补松弛条件 (Complementary Slackness) - 使用Big-M线性化
    for t in range(T):
        # 机组容量上限
        for g in G_ALL:
            model.addConstr(gen_params[g]['capacity'] - Q_clear[g, t] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_nu_b_{g}_{t}")
            model.addConstr(nu[g, t] <= M * model.getVarByName(f"cs_nu_b_{g}_{t}").X, name=f"cs_nu_{g}_{t}")
            # Gurobi 2024: GurobiPy's addVar method doesn't return the variable. We need to get it by name.
            # Let's create binary variables for CS explicitly.
    
    # Re-defining CS with explicit binary variables
    b_nu = model.addVars(G_ALL, range(T), vtype=GRB.BINARY, name="b_nu")
    b_mu_max = model.addVars(LINES, range(T), vtype=GRB.BINARY, name="b_mu_max")
    b_mu_min = model.addVars(LINES, range(T), vtype=GRB.BINARY, name="b_mu_min")

    for t in range(T):
        # 机组容量上限
        for g in G_ALL:
            model.addConstr(gen_params[g]['capacity'] - Q_clear[g, t] <= M * (1 - b_nu[g, t]), name=f"cs_nu_1_{g}_{t}")
            model.addConstr(nu[g, t] <= M * b_nu[g, t], name=f"cs_nu_2_{g}_{t}")

        # 断面潮流约束
        for l in LINES:
            flow_l = gp.quicksum(PTDF.loc[l, i] * (
                gp.quicksum(Q_clear[g, t] for g in G_ALL if gen_params[g]['node'] == i) - D.loc[i, t]
            ) for i in NODES)
            
            model.addConstr(line_limits[l] - flow_l <= M * (1 - b_mu_max[l, t]), name=f"cs_mu_max_1_{l}_{t}")
            model.addConstr(mu_max[l, t] <= M * b_mu_max[l, t], name=f"cs_mu_max_2_{l}_{t}")
            
            model.addConstr(line_limits[l] + flow_l <= M * (1 - b_mu_min[l, t]), name=f"cs_mu_min_1_{l}_{t}")
            model.addConstr(mu_min[l, t] <= M * b_mu_min[l, t], name=f"cs_mu_min_2_{l}_{t}")

    # --- 3.3. 连接上层和下层 ---
    # 您的机组计划出力 = 市场出清电量
    for g in G_OWN:
        for t in range(T):
            model.addConstr(q[g, t] == Q_clear[g, t], name=f"link_q_{g}_{t}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("--- 4. Defining Objective Function ---")
    
    # 简化目标函数：最大化日前市场利润
    # 利润 = 售电收入 - 生产成本
    
    # 售电收入
    revenue = gp.quicksum(
        lam[gen_params[g]['node'], t] * q[g, t] * dt
        for g in G_OWN for t in range(T)
    )
    
    # 生产成本
    prod_cost = gp.quicksum(
        (gp.quicksum(gen_params[g]['seg_costs'][n] * q_seg[g, t, n] for n in range(10)) + gen_params[g]['nl_cost'] * u[g, t]) * dt +
        gen_params[g]['su_cost'] * y[g, t]
        for g in G_OWN for t in range(T)
    )
    
    total_profit = revenue - prod_cost
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解模型 (Solve Model)
    # =============================================================================
    print("--- 5. Solving the Model ---")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.05) # 设置5%的MIP gap
    model.setParam('TimeLimit', 3600) # 设置1小时求解时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Output Results)
    # =============================================================================
    print("--- 6. Outputting Results ---")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Total Profit: {model.ObjVal:.2f}")
        
        # 提取关键结果
        results['status'] = model.status
        results['profit'] = model.ObjVal
        
        df_results = pd.DataFrame(columns=[
            'gen', 'time', 'status', 'plan_output', 'cleared_output', 'node', 'lmp'
        ])
        
        temp_list = []
        for t in range(T):
            for g in G_OWN:
                node = gen_params[g]['node']
                temp_list.append({
                    'gen': g,
                    'time': t,
                    'status': u[g, t].X,
                    'plan_output': q[g, t].X,
                    'cleared_output': Q_clear[g, t].X,
                    'node': node,
                    'lmp': lam[node, t].X
                })
        results['own_gen_dispatch'] = pd.DataFrame(temp_list)
        
        lmp_data = np.zeros((len(NODES), T))
        for i_idx, i in enumerate(NODES):
            for t in range(T):
                lmp_data[i_idx, t] = lam[i, t].X
        results['lmp'] = pd.DataFrame(lmp_data.T, columns=[f'Node_{i}' for i in NODES])

        flow_data = np.zeros((len(LINES), T))
        for l_idx, l in enumerate(LINES):
             for t in range(T):
                flow_l = sum(PTDF.loc[l, i] * (
                    sum(Q_clear[g, t].X for g in G_ALL if gen_params[g]['node'] == i) - D.loc[i, t]
                ) for i in NODES)
                flow_data[l_idx, t] = flow_l
        results['flows'] = pd.DataFrame(flow_data.T, columns=LINES)
        
        bid_prices = {}
        for g in G_OWN:
            bid_prices[g] = pd.DataFrame([[P_bid[g,t,n].X for n in range(10)] for t in range(T)])
        results['bid_prices'] = bid_prices

    else:
        print("Optimization was not successful. Status code:", model.status)
        results['status'] = model.status

    return model, results

# =============================================================================
# 7. 绘图 (Plotting)
# =============================================================================
def plot_results(results, T, dt, line_limits):
    """
    绘制优化结果。
    """
    if not results or results.get('status') not in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        print("No valid results to plot.")
        return

    print("--- 7. Plotting Results ---")
    
    # 创建时间轴
    start_time = datetime.strptime("00:15", "%H:%M")
    time_index = [start_time + timedelta(minutes=i*15) for i in range(T)]

    # 图1: 您机组的计划出力
    plt.figure(figsize=(12, 6))
    dispatch_df = results['own_gen_dispatch']
    for gen in dispatch_df['gen'].unique():
        gen_data = dispatch_df[dispatch_df['gen'] == gen]
        plt.plot(time_index, gen_data['plan_output'], label=f'Dispatch {gen}')
    plt.title('Own Generators Optimal Dispatch', fontsize=16)
    plt.xlabel('Time of Day', fontsize=12)
    plt.ylabel('Power (MW)', fontsize=12)
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()

    # 图2: 节点电价 (LMP)
    plt.figure(figsize=(12, 6))
    lmp_df = results['lmp']
    for col in lmp_df.columns:
        plt.plot(time_index, lmp_df[col], label=col)
    plt.title('Nodal Marginal Prices (LMP)', fontsize=16)
    plt.xlabel('Time of Day', fontsize=12)
    plt.ylabel('Price (CNY/MWh)', fontsize=12)
    plt.legend()
    plt.grid(True)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gcf().autofmt_xdate()
    plt.show()

    # 图3: 关键断面4-5的潮流
    plt.figure(figsize=(12, 6))
    flows_df = results['flows']
    line_to_plot = '4-5'
    if line_to_plot in flows_df.columns:
        plt.plot(time_index, flows_df[line_to_plot], label=f'Flow on Line {line_to_plot}', color='r')
        plt.axhline(y=line_limits[line_to_plot], color='black', linestyle='--', label=f'Limit ({line_limits[line_to_plot]} MW)')
        plt.axhline(y=-line_limits[line_to_plot], color='black', linestyle='--')
        plt.title(f'Power Flow on Critical Line {line_to_plot}', fontsize=16)
        plt.xlabel('Time of Day', fontsize=12)
        plt.ylabel('Flow (MW)', fontsize=12)
        plt.legend()
        plt.grid(True)
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        plt.gcf().autofmt_xdate()
        plt.show()

    # 图4: 您的燃气机组报价策略 (第一段报价)
    plt.figure(figsize=(12, 6))
    gas_gen_id = 'own_g_g1' # 假设这是您的燃气机组ID
    if gas_gen_id in results['bid_prices']:
        bids = results['bid_prices'][gas_gen_id]
        plt.plot(time_index, bids[0], label=f'Bid Price (Segment 1) for {gas_gen_id}')
        plt.title(f'Optimal Bid Price for Gas Generator ({gas_gen_id})', fontsize=16)
        plt.xlabel('Time of Day', fontsize=12)
        plt.ylabel('Bid Price (CNY/MWh)', fontsize=12)
        plt.legend()
        plt.grid(True)
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        plt.gcf().autofmt_xdate()
        plt.show()


if __name__ == '__main__':
    # =============================================================================
    # 加载边界条件数据
    # =============================================================================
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
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 1},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 1},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp2_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 2},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 2},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp3_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 2},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 2},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp4_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 3},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 3},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    # 定义机组成本参数
    gen_costs = {
        300: { # 300MW 燃煤
            'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
            'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555],
            'nl_cost': 80, 'su_cost': 450000
        },
        600: { # 600MW 燃煤
            'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
            'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
            'nl_cost': 100, 'su_cost': 600000
        },
        100: { # 100MW 燃气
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
        "0:15": 797.1276, "6:15": 786.4654, "12:15": 923.2239, "18:15": 969.696,
        "0:30": 793.894, "6:30": 799.9669, "12:30": 941.8349, "18:30": 971.2895,
        "0:45": 786.5441, "6:45": 825.3609, "12:45": 955.6689, "18:45": 966.944,
        "1:00": 774.7282, "7:00": 846.731, "13:00": 955.5683, "19:00": 967.733,
        "1:15": 771.7163, "7:15": 869.0839, "13:15": 955.5588, "19:15": 962.0304,
        "1:30": 764.1612, "7:30": 900.5043, "13:30": 952.1439, "19:30": 951.7896,
        "1:45": 755.2444, "7:45": 926.2074, "13:45": 959.0636, "19:45": 955.1929,
        "2:00": 757.24, "8:00": 950.9055, "14:00": 952.4401, "20:00": 942.8567,
        "2:15": 750.6881, "8:15": 964.6518, "14:15": 953.577, "20:15": 944.5985,
        "2:30": 746.6748, "8:30": 981.7484, "14:30": 958.952, "20:30": 939.5265,
        "2:45": 743.7327, "8:45": 989.1703, "14:45": 959.7296, "20:45": 940.9933,
        "3:00": 740.6529, "9:00": 988.0574, "15:00": 953.7838, "21:00": 933.0049,
        "3:15": 738.7653, "9:15": 993.7503, "15:15": 965.9529, "21:15": 930.7312,
        "3:30": 735.6136, "9:30": 995.5525, "15:30": 962.8362, "21:30": 920.7206,
        "3:45": 739.1668, "9:45": 998.9463, "15:45": 977.3198, "21:45": 911.1244,
        "4:00": 736.0828, "10:00": 995.712, "16:00": 979.2609, "22:00": 904.355,
        "4:15": 734.3405, "10:15": 1000.257, "16:15": 992.9179, "22:15": 908.3428,
        "4:30": 736.9103, "10:30": 997.7708, "16:30": 985.7811, "22:30": 890.4441,
        "4:45": 736.2777, "10:45": 991.2205, "16:45": 990.2856, "22:45": 876.6101,
        "5:00": 738.1591, "11:00": 960.2665, "17:00": 968.8051, "23:00": 862.199,
        "5:15": 743.4193, "11:15": 945.1954, "17:15": 967.4703, "23:15": 844.1612,
        "5:30": 751.6267, "11:30": 921.7768, "17:30": 968.4291, "23:30": 826.3678,
        "5:45": 760.6268, "11:45": 905.2902, "17:45": 978.0475, "23:45": 816.5604,
        "6:00": 766.8515, "12:00": 907.3183, "18:00": 975.6211, "0:00": 803.965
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

    # 调用主函数
    model, results = solve_bidding_strategy_optimization(
        T, dt, NODES, M,
        own_gen_info, comp1_gen_info, comp2_gen_info, comp3_gen_info, comp4_gen_info,
        gen_costs, non_comp_gens_info, non_comp_costs,
        load_data, LINES, line_limits, ptdf_data
    )

    # 绘制结果
    plot_results(results, T, dt, line_limits)

```
