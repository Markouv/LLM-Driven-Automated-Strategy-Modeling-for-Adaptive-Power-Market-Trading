import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_strategic_bidding_model(
    T, dt, NODES, M, own_gen_info, comp_gen_info_list, gen_costs,
    non_comp_gens_info, non_comp_costs, load_data, LINES, line_limits, ptdf_data
):
    """
    构建并求解电力市场中的发电公司策略报价优化模型。

    Args:
        T (int): 时段数量
        dt (float): 每个时段的小时数
        NODES (list): 节点列表
        M (float): 大M值，用于线性化
        own_gen_info (dict): 自有机组信息
        comp_gen_info_list (list): 对手机组信息列表
        gen_costs (dict): 竞赛机组成本参数
        non_comp_gens_info (dict): 非竞赛机组信息
        non_comp_costs (dict): 非竞赛机组成本
        load_data (dict): 负荷数据
        LINES (list): 断面列表
        line_limits (dict): 断面限值
        ptdf_data (dict): PTDF矩阵数据

    Returns:
        model (gp.Model): 求解后的Gurobi模型对象
        results (dict): 包含关键结果的字典
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("--- 1. Preprocessing Data ---")

    # 时间序列
    time_periods = range(T)
    time_labels = pd.to_datetime(
        pd.date_range(start="00:15:00", periods=T, freq='15min')
    ).strftime('%H:%M').tolist()

    # 负荷曲线处理
    # 将load_data的时间字符串映射到0-95的索引
    sorted_times = sorted(load_data.keys(), key=lambda x: (int(x.split(':')[0]), int(x.split(':')[1])))
    # '0:00' 对应最后一个时段，调整顺序
    sorted_times.insert(0, sorted_times.pop())
    base_load_curve = np.array([load_data[t] for t in sorted_times])
    # 每个节点的总负荷是基础负荷的3倍
    nodal_load = {i: base_load_curve * 3 for i in NODES}
    total_system_load = base_load_curve * 3 * len(NODES)

    # 整合所有机组信息
    all_gens = {}
    gen_id_counter = 0

    # 自有机组
    own_gen_ids = []
    for gid, info in own_gen_info.items():
        gen_id = f"own_{gid}"
        own_gen_ids.append(gen_id)
        all_gens[gen_id] = {
            'type': 'own',
            'capacity': info['capacity'],
            'node': info['node'],
            'costs': gen_costs[info['capacity']]
        }

    # 对手机组 (根据均衡博弈假设，其行为与自有机组类似)
    comp_gen_ids = []
    for i, comp_info in enumerate(comp_gen_info_list):
        for gid, info in comp_info.items():
            gen_id = f"comp{i+1}_{gid}"
            comp_gen_ids.append(gen_id)
            all_gens[gen_id] = {
                'type': 'comp',
                'capacity': info['capacity'],
                'node': info['node'],
                'costs': gen_costs[info['capacity']]
            }

    # 非竞赛机组
    npc_gen_ids = []
    for node_str, gen_types in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gen_types.items():
            for i in range(count):
                gen_id = f"npc_{node_id}_{gen_type}_{i+1}"
                npc_gen_ids.append(gen_id)
                capacity = int(gen_type.split('_')[1])
                all_gens[gen_id] = {
                    'type': 'npc',
                    'capacity': capacity,
                    'node': node_id,
                    'cost': non_comp_costs[gen_type]
                }

    # PTDF矩阵转换为DataFrame
    ptdf_matrix = pd.DataFrame(ptdf_data, index=NODES).T

    # 补充未提供的参数 (中长期合约和实时市场)
    # 假设没有中长期合约和实时市场偏差，以简化问题并聚焦于日前市场策略
    P_LT, Q_LT, P_RT, Q_RT = {}, {}, {}, {}
    for g in own_gen_ids:
        for t in time_periods:
            P_LT[g, t] = 0
            Q_LT[g, t] = 0
            P_RT[g, t] = 0
            Q_RT[g, t] = 0

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("--- 2. Defining Variables ---")
    model = gp.Model("StrategicBidding")

    # --- 自有机组决策变量 ---
    # 报价变量
    num_segments = 10
    P_bid = model.addVars(own_gen_ids, time_periods, range(num_segments), vtype=GRB.CONTINUOUS, name="P_bid", lb=-200, ub=1000)
    Q_bid = model.addVars(own_gen_ids, time_periods, range(num_segments), vtype=GRB.CONTINUOUS, name="Q_bid", lb=0)

    # 机组运行变量
    u = model.addVars(own_gen_ids, time_periods, vtype=GRB.BINARY, name="u") # on/off status
    y = model.addVars(own_gen_ids, time_periods, vtype=GRB.BINARY, name="y") # startup
    z = model.addVars(own_gen_ids, time_periods, vtype=GRB.BINARY, name="z") # shutdown
    q = model.addVars(own_gen_ids, time_periods, vtype=GRB.CONTINUOUS, name="q", lb=0) # total output
    q_seg = model.addVars(own_gen_ids, time_periods, range(num_segments), vtype=GRB.CONTINUOUS, name="q_seg", lb=0) # segment output

    # --- 市场出清模拟变量 ---
    # 对手机组出力 (简化为单段报价)
    q_comp = model.addVars(comp_gen_ids, time_periods, vtype=GRB.CONTINUOUS, name="q_comp", lb=0)
    # 非竞赛机组出力
    q_npc = model.addVars(npc_gen_ids, time_periods, vtype=GRB.CONTINUOUS, name="q_npc", lb=0)

    # 对偶变量 (市场价格)
    lambda_ = model.addVars(time_periods, vtype=GRB.CONTINUOUS, name="lambda", lb=-GRB.INFINITY) # System energy price
    mu_pos = model.addVars(LINES, time_periods, vtype=GRB.CONTINUOUS, name="mu_pos", lb=0) # Congestion price for l
    mu_neg = model.addVars(LINES, time_periods, vtype=GRB.CONTINUOUS, name="mu_neg", lb=0) # Congestion price for -l

    # KKT条件线性化所需的辅助二元变量
    # 对手机组
    kkt_comp_on = model.addVars(comp_gen_ids, time_periods, vtype=GRB.BINARY, name="kkt_comp_on")
    # 非竞赛机组
    kkt_npc_on = model.addVars(npc_gen_ids, time_periods, vtype=GRB.BINARY, name="kkt_npc_on")
    # 断面阻塞
    kkt_line_pos = model.addVars(LINES, time_periods, vtype=GRB.BINARY, name="kkt_line_pos")
    kkt_line_neg = model.addVars(LINES, time_periods, vtype=GRB.BINARY, name="kkt_line_neg")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("--- 3. Defining Constraints ---")

    # --- A. 自有机组的运行与申报约束 ---
    for t in time_periods:
        for g in own_gen_ids:
            gen_info = all_gens[g]
            cap = gen_info['capacity']
            costs = gen_info['costs']
            eco_min = cap * 0.5 # 假设最小出力为50%

            # 1. 启停状态关系 (初始状态为开机)
            u_prev = 1 if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

            # 2. 出力上下限
            model.addConstr(q[g, t] >= eco_min * u[g, t], name=f"min_p_{g}_{t}")
            model.addConstr(q[g, t] <= cap * u[g, t], name=f"max_p_{g}_{t}")

            # 3. 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")

            # 4. 分段出力上限
            seg_caps = [cap * pct for pct in costs['seg_caps_pct']]
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= seg_caps[n], name=f"seg_cap_{g}_{t}_{n}")

            # 5. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(num_segments)) == cap * u[g, t], name=f"bid_vol_{g}_{t}")

            # 6. 申报价格单调非递减
            for n in range(num_segments - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_mono_{g}_{t}_{n}")

    # --- B. 市场出清模拟约束 (KKT条件) ---
    # 节点LMP定义
    lmp = {}
    for t in time_periods:
        for i in NODES:
            congestion_comp = gp.quicksum( (mu_pos[l, t] - mu_neg[l, t]) * ptdf_matrix.loc[l, i] for l in LINES)
            lmp[i, t] = lambda_[t] - congestion_comp

    for t in time_periods:
        # 7. 系统功率平衡 (KKT primal feasibility)
        total_gen = (gp.quicksum(q[g, t] for g in own_gen_ids) +
                     gp.quicksum(q_comp[g, t] for g in comp_gen_ids) +
                     gp.quicksum(q_npc[g, t] for g in npc_gen_ids))
        model.addConstr(total_gen == total_system_load[t], name=f"power_balance_{t}")

        # 8. 断面潮流约束 (KKT primal feasibility)
        net_injection = {i: -nodal_load[i][t] for i in NODES}
        for g in own_gen_ids: net_injection[all_gens[g]['node']] += q[g, t]
        for g in comp_gen_ids: net_injection[all_gens[g]['node']] += q_comp[g, t]
        for g in npc_gen_ids: net_injection[all_gens[g]['node']] += q_npc[g, t]

        for l in LINES:
            flow = gp.quicksum(ptdf_matrix.loc[l, i] * net_injection[i] for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"line_pos_limit_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"line_neg_limit_{l}_{t}")

        # 9. KKT互补松弛条件 (Linearized)
        # 自有机组出清逻辑
        for g in own_gen_ids:
            node = all_gens[g]['node']
            for n in range(num_segments):
                # 如果 q_seg < Q_bid, 则 LMP <= P_bid
                model.addConstr(lmp[node, t] <= P_bid[g, t, n] + M * (q_seg[g, t, n] / Q_bid[g, t, n] if isinstance(Q_bid[g, t, n], float) and Q_bid[g, t, n] > 0 else 1),
                                name=f"kkt_own_ub_{g}_{t}_{n}")
                # 如果 q_seg > 0, 则 LMP >= P_bid
                model.addConstr(lmp[node, t] >= P_bid[g, t, n] - M * (1 - q_seg[g, t, n] / all_gens[g]['capacity']),
                                name=f"kkt_own_lb_{g}_{t}_{n}")

        # 对手机组出清逻辑 (假设按第一段成本报价)
        for g in comp_gen_ids:
            node = all_gens[g]['node']
            cap = all_gens[g]['capacity']
            cost = all_gens[g]['costs']['seg_costs'][0]
            model.addConstr(q_comp[g, t] <= cap * kkt_comp_on[g, t], name=f"kkt_comp_q_ub_{g}_{t}")
            model.addConstr(lmp[node, t] <= cost + M * (1 - kkt_comp_on[g, t]), name=f"kkt_comp_p_ub_{g}_{t}")
            model.addConstr(lmp[node, t] >= cost - M * kkt_comp_on[g, t], name=f"kkt_comp_p_lb_{g}_{t}")

        # 非竞赛机组出清逻辑
        for g in npc_gen_ids:
            node = all_gens[g]['node']
            cap = all_gens[g]['capacity']
            cost = all_gens[g]['cost']
            model.addConstr(q_npc[g, t] <= cap * kkt_npc_on[g, t], name=f"kkt_npc_q_ub_{g}_{t}")
            model.addConstr(lmp[node, t] <= cost + M * (1 - kkt_npc_on[g, t]), name=f"kkt_npc_p_ub_{g}_{t}")
            model.addConstr(lmp[node, t] >= cost - M * kkt_npc_on[g, t], name=f"kkt_npc_p_lb_{g}_{t}")

        # 断面阻塞互补松弛
        for l in LINES:
            flow = gp.quicksum(ptdf_matrix.loc[l, i] * net_injection[i] for i in NODES)
            model.addConstr(mu_pos[l, t] <= M * kkt_line_pos[l, t], name=f"kkt_mu_pos_ub_{l}_{t}")
            model.addConstr(line_limits[l] - flow <= M * (1 - kkt_line_pos[l, t]), name=f"kkt_flow_pos_ub_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * kkt_line_neg[l, t], name=f"kkt_mu_neg_ub_{l}_{t}")
            model.addConstr(line_limits[l] + flow <= M * (1 - kkt_line_neg[l, t]), name=f"kkt_flow_neg_ub_{l}_{t}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("--- 4. Defining Objective Function ---")

    # 总收益
    total_revenue = gp.quicksum(
        q[g, t] * lmp[all_gens[g]['node'], t] * dt
        for g in own_gen_ids for t in time_periods
    )

    # 总成本
    var_cost = gp.quicksum(
        all_gens[g]['costs']['seg_costs'][n] * q_seg[g, t, n] * dt
        for g in own_gen_ids for t in time_periods for n in range(num_segments)
    )
    nl_cost = gp.quicksum(
        all_gens[g]['costs']['nl_cost'] * u[g, t] * dt
        for g in own_gen_ids for t in time_periods
    )
    su_cost = gp.quicksum(
        all_gens[g]['costs']['su_cost'] * y[g, t]
        for g in own_gen_ids for t in time_periods
    )
    total_cost = var_cost + nl_cost + su_cost

    # 目标：最大化利润
    model.setObjective(total_revenue - total_cost, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("--- 5. Solving the Model ---")
    # 设置Gurobi参数以处理MIP复杂性
    model.setParam('MIPGap', 0.05) # 5%的MIP gap
    model.setParam('TimeLimit', 10800) # 60分钟时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标（如此处的目标函数）

    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Results Output)
    # =============================================================================
    print("--- 6. Outputting Results ---")
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Objective Value (Total Profit): {model.ObjVal:.2f}")

        # 提取关键结果
        results['status'] = model.status
        results['profit'] = model.ObjVal
        results['time_labels'] = time_labels
        results['own_gen_ids'] = own_gen_ids
        
        # 提取机组出力
        q_results = pd.DataFrame(index=time_labels, columns=own_gen_ids)
        for t in time_periods:
            for g in own_gen_ids:
                q_results.loc[time_labels[t], g] = q[g, t].X
        results['dispatch'] = q_results

        # 提取LMP
        lmp_results = pd.DataFrame(index=time_labels, columns=[f"Node_{i}" for i in NODES])
        for t in time_periods:
            for i in NODES:
                lmp_results.loc[time_labels[t], f"Node_{i}"] = lmp[i, t].getValue()
        results['lmp'] = lmp_results
        
        # 提取报价策略 (以一台机组为例)
        g_sample = own_gen_ids[0]
        bid_results = pd.DataFrame(index=time_labels, columns=[f"Seg_{n}" for n in range(num_segments)])
        for t in time_periods:
            for n in range(num_segments):
                bid_results.loc[time_labels[t], f"Seg_{n}"] = P_bid[g_sample, t, n].X
        results['sample_bid_prices'] = bid_results
        results['sample_bid_gen'] = g_sample

        # 提取断面潮流
        flow_results = pd.DataFrame(index=time_labels, columns=LINES)
        for t in time_periods:
            net_injection_val = {i: -nodal_load[i][t] for i in NODES}
            for g in own_gen_ids: net_injection_val[all_gens[g]['node']] += q[g, t].X
            for g in comp_gen_ids: net_injection_val[all_gens[g]['node']] += q_comp[g, t].X
            for g in npc_gen_ids: net_injection_val[all_gens[g]['node']] += q_npc[g, t].X
            for l in LINES:
                flow = sum(ptdf_matrix.loc[l, i] * net_injection_val[i] for i in NODES)
                flow_results.loc[time_labels[t], l] = flow
        results['flows'] = flow_results

    else:
        print("Optimization was not successful. Status code:", model.status)
        results['status'] = model.status

    return model, results

# =============================================================================
# 7. 绘图 (Plotting)
# =============================================================================
def plot_results(results, line_limits):
    """
    根据求解结果绘制图表。
    """
    if not results or results['status'] not in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        print("No valid results to plot.")
        return

    print("--- 7. Plotting Results ---")
    
    time_idx = pd.to_datetime(results['time_labels'], format='%H:%M')

    # 图1: 自有机组出力调度
    fig1, ax1 = plt.subplots(figsize=(12, 6))
    results['dispatch'].plot(kind='area', stacked=True, ax=ax1)
    ax1.set_title('Optimal Dispatch of Own Generators')
    ax1.set_ylabel('Power (MW)')
    ax1.set_xlabel('Time of Day')
    ax1.legend(title='Generators')
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 图2: 节点边际电价 (LMP)
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    results['lmp'].plot(ax=ax2)
    ax2.set_title('Nodal Locational Marginal Prices (LMP)')
    ax2.set_ylabel('Price ($/MWh)')
    ax2.set_xlabel('Time of Day')
    ax2.legend(title='Nodes')
    ax2.grid(True, linestyle='--', alpha=0.6)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 图3: 关键断面潮流
    fig3, ax3 = plt.subplots(figsize=(12, 6))
    critical_line = '4-5'
    results['flows'][critical_line].plot(ax=ax3, label=f'Flow on Line {critical_line}', color='b')
    limit = line_limits[critical_line]
    ax3.axhline(y=limit, color='r', linestyle='--', label=f'Limit ({limit} MW)')
    ax3.axhline(y=-limit, color='r', linestyle='--')
    ax3.set_title(f'Power Flow on Critical Line {critical_line}')
    ax3.set_ylabel('Power Flow (MW)')
    ax3.set_xlabel('Time of Day')
    ax3.legend()
    ax3.grid(True, linestyle='--', alpha=0.6)
    ax3.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    # 图4: 示例机组的报价策略
    fig4, ax4 = plt.subplots(figsize=(12, 6))
    sample_gen = results['sample_bid_gen']
    results['sample_bid_prices'].plot(ax=ax4, marker='o', linestyle='-')
    ax4.set_title(f'Bidding Price Strategy for Generator {sample_gen}')
    ax4.set_ylabel('Bid Price ($/MWh)')
    ax4.set_xlabel('Time of Day')
    ax4.legend(title='Segments', bbox_to_anchor=(1.05, 1), loc='upper left')
    ax4.grid(True, linestyle='--', alpha=0.6)
    ax4.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # =============================================================================
    # 外部输入：边界条件数据
    # =============================================================================
    # 基本参数
    T = 12 # 12个15分钟时段
    dt = 0.25  # 时间段长度（小时）
    NODES = [1, 2, 3, 4, 5]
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
    comp_gen_info_list = [comp1_gen_info, comp2_gen_info, comp3_gen_info, comp4_gen_info]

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
    # 非竞赛机组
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

    # 调用主函数求解
    model, results = solve_strategic_bidding_model(
        T, dt, NODES, M, own_gen_info, comp_gen_info_list, gen_costs,
        non_comp_gens_info, non_comp_costs, load_data, LINES, line_limits, ptdf_data
    )

    # 绘制结果
    plot_results(results, line_limits)
