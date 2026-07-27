import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def solve_strategic_bidding_model(boundary_conditions):
    """
    构建并求解电力市场策略性报价的数学优化模型。

    该函数包含七个主要部分：
    1. 数据预处理: 整理和构建模型所需的所有参数。
    2. 定义变量: 创建Gurobi模型并定义所有决策变量和辅助变量。
    3. 定义约束: 将数学模型中的所有约束条件添加到Gurobi模型中。
    4. 定义目标函数: 设置模型的优化目标（最大化利润）。
    5. 求解: 调用Gurobi求解器进行计算。
    6. 结果输出: 打印关键的优化结果，如利润、报价策略等。
    7. 绘图: 可视化展示关键结果，如LMP、机组出力和报价曲线。

    Args:
        boundary_conditions (dict): 包含所有边界条件和参数的字典。

    Returns:
        tuple: 包含求解结果的元组 (model, results_summary)
    """

    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("--- 1. 数据预处理 ---")

    # 从边界条件字典中提取参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    NODES = boundary_conditions['NODES']
    M = boundary_conditions['M']
    own_gen_info = boundary_conditions['own_gen_info']
    gen_costs = boundary_conditions['gen_costs']
    node_map = boundary_conditions['node_map']
    non_comp_gens_info = boundary_conditions['non_comp_gens_info']
    non_comp_costs = boundary_conditions['non_comp_costs']
    load_data = boundary_conditions['load_data']
    LINES = boundary_conditions['LINES']
    line_limits = boundary_conditions['line_limits']
    ptdf_data = boundary_conditions['ptdf_data']

    # 时间序列
    TIME_PERIODS = range(T)

    # 整理自有发电机组信息
    OWN_GENS = list(own_gen_info.keys())
    own_gen_params = {}
    for g, info in own_gen_info.items():
        cap = info['capacity']
        cost_info = gen_costs[cap]
        own_gen_params[g] = {
            'node': info['node'],
            'capacity': cap,
            'eco_min': cap * cost_info['eco_min_pct'],
            'nl_cost': cost_info['nl_cost'],
            'su_cost': cost_info['su_cost'],
            'seg_costs': cost_info['seg_costs'],
            'seg_caps': [cap * pct for pct in cost_info['seg_caps_pct']]
        }
    
    # 整理其他机组信息 (竞赛+非竞赛)
    other_gens = {}
    gen_id_counter = 0

    # 竞赛对手机组 (假设按成本报价)
    comp_locations = list(node_map.values())
    for node_loc in comp_locations:
        for g_name, g_info in own_gen_info.items():
            other_g_name = f"comp_{gen_id_counter}_{g_name}"
            cap = g_info['capacity']
            cost_info = gen_costs[cap]
            other_gens[other_g_name] = {
                'node': node_loc,
                'capacity': cap,
                'cost': cost_info['seg_costs'][5] # 简化为按第一段成本报价
            }
            gen_id_counter += 1

    # 非竞赛机组 (简化为单段成本)
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            for i in range(count):
                other_g_name = f"noncomp_{gen_id_counter}_{gen_type}_{i+1}"
                capacity_str = gen_type.split('_')[1]
                capacity = int(capacity_str)
                other_gens[other_g_name] = {
                    'node': node_id,
                    'capacity': capacity,
                    'cost': non_comp_costs[gen_type]
                }
                gen_id_counter += 1
    
    OTHER_GENS = list(other_gens.keys())

    # 整理负荷数据
    # 将时间字符串转换为索引
    load_df = pd.DataFrame.from_dict(load_data, orient='index', columns=['load'])
    load_df.index = pd.to_datetime(load_df.index, format='%H:%M').time
    sorted_times = sorted(load_df.index, key=lambda t: (t.hour, t.minute))
    load_df = load_df.reindex(sorted_times)
    
    # 假设所有节点负荷相同，且非竞赛负荷是竞赛负荷的2倍
    total_load_factor = 3
    node_load = {i: (load_df['load'].values) * total_load_factor for i in NODES}

    # 补充缺失的参数 (中长期合约和实时市场价格)
    # 假设无中长期合约，实时价格等于日前价格的随机扰动（在模型中简化为等于日前价）
    P_lt = {g: [0 for _ in TIME_PERIODS] for g in OWN_GENS}
    Q_lt = {g: [0 for _ in TIME_PERIODS] for g in OWN_GENS}
    # P_rt 在目标函数中简化处理，假设 P_rt = P_da_clear
    
    # PTDF矩阵
    ptdf = pd.DataFrame(ptdf_data, index=NODES).T
    
    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("--- 2. 定义变量 ---")
    
    model = gp.Model("StrategicBidding")

    # --- 您的决策变量 (上层) ---
    # 报价变量
    P_bid = model.addVars(OWN_GENS, TIME_PERIODS, range(10), vtype=GRB.CONTINUOUS, name="P_bid", lb=-200, ub=1000)
    # 分段出力变量 (物理出力)
    q_seg = model.addVars(OWN_GENS, TIME_PERIODS, range(10), vtype=GRB.CONTINUOUS, name="q_seg")
    # 总出力
    q = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="q")
    # 机组启停状态
    u = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="u")
    y = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="y")
    z = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="z")

    # --- 市场出清模拟变量 (下层) ---
    # 其他机组出力
    q_other = model.addVars(OTHER_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=0, name="q_other")
    
    # 对偶变量 (市场价格)
    lmp = model.addVars(NODES, TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lmp") # 节点电价
    lambda_ = model.addVars(TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lambda") # 能量价格
    mu_pos = model.addVars(LINES, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="mu_pos") # 线路阻塞价格 (正向)
    mu_neg = model.addVars(LINES, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="mu_neg") # 线路阻塞价格 (负向)
    
    # KKT条件线性化所需的辅助变量
    # 您的机组
    pi_own_pos = model.addVars(OWN_GENS, TIME_PERIODS, range(10), vtype=GRB.CONTINUOUS, lb=0, name="pi_own_pos")
    b_own_pos = model.addVars(OWN_GENS, TIME_PERIODS, range(10), vtype=GRB.BINARY, name="b_own_pos")
    # 其他机组
    pi_other_pos = model.addVars(OTHER_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=0, name="pi_other_pos")
    b_other_pos = model.addVars(OTHER_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="b_other_pos")

    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("--- 3. 定义约束 ---")

    # --- A. 您公司机组的运行与申报约束 ---
    for t in TIME_PERIODS:
        for g in OWN_GENS:
            params = own_gen_params[g]
            # 1. 启停状态关系
            u_prev = 1 if t == 0 else u[g, t-1] # 假设初始状态为开机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            # 2. 启停互斥
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"uc_mutex_{g}_{t}")
            # 3. 总出力与状态关系
            model.addConstr(q[g, t] >= params['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= params['capacity'] * u[g, t], name=f"eco_max_{g}_{t}")
            # 4. 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(10)), name=f"q_sum_{g}_{t}")
            # 5. 分段出力上限
            for n in range(10):
                model.addConstr(q_seg[g, t, n] <= params['seg_caps'][n], name=f"q_seg_max_{g}_{t}_{n}")
            # 6. 申报价格单调非递减
            for n in range(9):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"price_monotonic_{g}_{t}_{n}")

    # --- B. 市场出清模拟约束 (KKT条件) ---
    for t in TIME_PERIODS:
        # 9. 系统功率平衡 (KKT对偶于 lambda_)
        net_injection = {i: -node_load[i][t] for i in NODES}
        for g in OWN_GENS:
            net_injection[own_gen_params[g]['node']] += q[g, t] * 5
        for j in OTHER_GENS:
            net_injection[other_gens[j]['node']] += q_other[j, t]
        
        model.addConstr(gp.quicksum(net_injection.values()) == 0, name=f"power_balance_{t}")

        # 11. 断面潮流约束 (KKT对偶于 mu)
        for l in LINES:
            flow = gp.quicksum(ptdf.loc[l, i] * net_injection[i] for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"line_limit_neg_{l}_{t}")

        # 12. LMP形成约束
        for i in NODES:
            congestion_comp = gp.quicksum((mu_pos[l, t] - mu_neg[l, t]) * ptdf.loc[l, i] for l in LINES)
            model.addConstr(lmp[i, t] == lambda_[t] - congestion_comp, name=f"lmp_formation_{i}_{t}")

        # 13. KKT最优性条件 (线性化)
        # 对您的机组
        for g in OWN_GENS:
            node = own_gen_params[g]['node']
            for n in range(10):
                # Primal feasibility (already covered by q_seg constraints)
                # Dual feasibility
                model.addConstr(lmp[node, t] - P_bid[g, t, n] <= pi_own_pos[g, t, n], name=f"kkt_dual_own_{g}_{t}_{n}")
                # Complementary slackness (linearized)
                # pi_own_pos * (seg_cap - q_seg) = 0
                model.addConstr(pi_own_pos[g, t, n] <= M * b_own_pos[g, t, n], name=f"kkt_comp1_own_{g}_{t}_{n}")
                model.addConstr(own_gen_params[g]['seg_caps'][n] - q_seg[g, t, n] <= M * (1 - b_own_pos[g, t, n]), name=f"kkt_comp2_own_{g}_{t}_{n}")

        # 对其他机组 (假设按成本报价)
        for j in OTHER_GENS:
            node = other_gens[j]['node']
            cost = other_gens[j]['cost']
            capacity = other_gens[j]['capacity']
            # Primal feasibility
            model.addConstr(q_other[j, t] <= capacity, name=f"primal_other_{j}_{t}")
            # Dual feasibility
            model.addConstr(lmp[node, t] - cost <= pi_other_pos[j, t], name=f"kkt_dual_other_{j}_{t}")
            # Complementary slackness (linearized)
            # pi_other_pos * (capacity - q_other) = 0
            model.addConstr(pi_other_pos[j, t] <= M * b_other_pos[j, t], name=f"kkt_comp1_other_{j}_{t}")
            model.addConstr(capacity - q_other[j, t] <= M * (1 - b_other_pos[j, t]), name=f"kkt_comp2_other_{j}_{t}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("--- 4. 定义目标函数 ---")
    
    revenue = gp.quicksum(
        lmp[own_gen_params[g]['node'], t] * q[g, t] * dt
        for g in OWN_GENS for t in TIME_PERIODS
    )
    
    op_cost = gp.quicksum(
        gp.quicksum(own_gen_params[g]['seg_costs'][n] * q_seg[g, t, n] for n in range(10)) * dt
        for g in OWN_GENS for t in TIME_PERIODS
    )
    
    nl_cost = gp.quicksum(
        own_gen_params[g]['nl_cost'] * u[g, t] * dt
        for g in OWN_GENS for t in TIME_PERIODS
    )
    
    su_cost = gp.quicksum(
        own_gen_params[g]['su_cost'] * y[g, t]
        for g in OWN_GENS for t in TIME_PERIODS
    )
    
    total_profit = revenue - op_cost - nl_cost - su_cost
    
    model.setObjective(total_profit, GRB.MAXIMIZE)
    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("--- 5. 求解 ---")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.05) # 5%的MIP gap
    model.setParam('TimeLimit', 3600) # 5分钟时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束（如果模型有的话，这里是线性化的）
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("\n--- 6. 结果输出 ---")
    
    results_summary = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"求解完成，状态: {model.status}")
        obj_val = model.ObjVal
        print(f"最大化总利润: {obj_val:,.2f} 元")
        results_summary['total_profit'] = obj_val

        # 提取关键结果
        q_res = model.getAttr('X', q)
        u_res = model.getAttr('X', u)
        P_bid_res = model.getAttr('X', P_bid)
        lmp_res = model.getAttr('X', lmp)
        
        results_summary['q'] = q_res
        results_summary['u'] = u_res
        results_summary['P_bid'] = P_bid_res
        results_summary['lmp'] = lmp_res

        print("\n--- 机组运行计划摘要 ---")
        for g in OWN_GENS:
            total_gen = sum(q_res[g, t] * dt for t in TIME_PERIODS)
            total_hours_on = sum(u_res[g, t] for t in TIME_PERIODS)
            num_starts = sum(y[g, t].X for t in TIME_PERIODS)
            print(f"机组 {g}:")
            print(f"  总发电量: {total_gen:,.2f} MWh")
            print(f"  总开机时段数: {total_hours_on}")
            print(f"  总启动次数: {num_starts}")

        print("\n--- 报价策略摘要 (以t=40, 10:00为例) ---")
        t_sample = 40
        for g in OWN_GENS:
            print(f"机组 {g} 在时段 {t_sample} 的报价:")
            for n in range(10):
                price = P_bid_res[g, t_sample, n]
                cap = own_gen_params[g]['seg_caps'][n]
                print(f"  段 {n+1}: 价格 {price:7.2f} 元/MWh, 容量 {cap:5.1f} MW")
    
    elif model.status == GRB.INFEASIBLE:
        print("模型不可行。请检查约束。")
        model.computeIIS()
        model.write("model.ilp")
    else:
        print(f"求解未达到最优，状态码: {model.status}")

    # =============================================================================
    # 7. 绘图
    # =============================================================================
    print("\n--- 7. 绘图 ---")
    
    if 'lmp' in results_summary:
        # 设置中文字体
        try:
            plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题
        except:
            print("未找到SimHei字体，绘图可能无法显示中文。")

        time_axis = [f"{t//4}:{t%4*15:02d}" for t in TIME_PERIODS]
        
        # 图1: 各节点LMP
        plt.figure(figsize=(15, 7))
        for i in NODES:
            node_lmp = [lmp_res[i, t] for t in TIME_PERIODS]
            plt.plot(time_axis, node_lmp, label=f'Node {i} LMP')
        plt.title('Node LMP Curve', fontsize=16)
        plt.xlabel('Time', fontsize=12)
        plt.ylabel('Price (€/MWh)', fontsize=12)
        plt.xticks(time_axis[::8], rotation=45)
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.legend()
        plt.tight_layout()
        plt.show()

        # 图2: 自有机组出力计划
        plt.figure(figsize=(15, 7))
        bottom = np.zeros(T)
        for g in OWN_GENS:
            gen_q = [q_res[g, t] for t in TIME_PERIODS]
            plt.bar(time_axis, gen_q, bottom=bottom, label=f'Unit {g}')
            bottom += np.array(gen_q)
        plt.title('My Units Output Plan', fontsize=16)
        plt.xlabel('Time', fontsize=12)
        plt.ylabel('Output (MW)', fontsize=12)
        plt.xticks(time_axis[::8], rotation=45)
        plt.grid(True, axis='y', linestyle='--', alpha=0.6)
        plt.legend()
        plt.tight_layout()
        plt.show()

        # 图3: 单个机组在特定时刻的报价曲线 vs 成本曲线
        t_plot = 40 # 选择一个高峰时段进行绘图
        g_plot = OWN_GENS[0] # 选择第一个机组
        
        bid_prices = [P_bid_res[g_plot, t_plot, n] for n in range(10)]
        true_costs = own_gen_params[g_plot]['seg_costs']
        seg_caps = own_gen_params[g_plot]['seg_caps']
        cum_caps = np.cumsum(seg_caps)
        
        plt.figure(figsize=(10, 6))
        plt.step(cum_caps, bid_prices, where='pre', label=f'Bid Price (t={t_plot})', linewidth=2)
        plt.step(cum_caps, true_costs, where='pre', label='True Marginal Cost', linestyle='--', linewidth=2)
        
        node_lmp_plot = lmp_res[own_gen_params[g_plot]['node'], t_plot]
        plt.axhline(y=node_lmp_plot, color='r', linestyle=':', label=f'Clearing Price (LMP) = {node_lmp_plot:.2f}')
        
        q_cleared = q_res[g_plot, t_plot]
        plt.axvline(x=q_cleared, color='g', linestyle=':', label=f'Clearing Quantity = {q_cleared:.2f} MW')

        plt.title(f'Unit {g_plot} Bid Price vs Cost at {time_axis[t_plot]}', fontsize=16)
        plt.xlabel('Capacity (MW)', fontsize=12)
        plt.ylabel('Price (€/MWh)', fontsize=12)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()

    return model, results_summary


if __name__ == '__main__':
    # 将示例边界条件数据组织成一个字典
    boundary_conditions_example = {
        # 基本参数
        "T": 48,
        "dt": 0.25,
        "NODES": [1, 2, 3, 4, 5],
        "M": 1e5,
        # 自有机组信息
        "own_gen_info": {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 机组成本参数
        "gen_costs": {
            300: {
                'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
                'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555],
                'nl_cost': 80, 'su_cost': 450000, 'eco_min_pct': 0.5
            },
            600: {
                'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
                'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
                'nl_cost': 100, 'su_cost': 600000, 'eco_min_pct': 0.5
            },
            100: {
                'seg_costs': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730],
                'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
                'nl_cost': 50, 'su_cost': 50000, 'eco_min_pct': 0.5
            }
        },
        # 竞赛对手机组
        "node_map": {1:1, 2:2, 3:2, 4:3}, # 4个对手的位置
        # 非竞赛机组
        "non_comp_gens_info": {
            'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
            'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node5': {'coal_1000': 2}
        },
        "non_comp_costs": {
            'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
            'gas_60': 600, 'gas_150': 580
        },
        # 负荷数据
        "load_data": {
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
        },
        # 断面和PTDF数据
        "LINES": ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5'],
        "line_limits": {'1-2': 1000, '3-1': 1000, '4-1': 1000, '4-2': 1000, '4-3': 1000, '4-5': 600},
        "ptdf_data": {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }
    }
    
    # 调用主函数求解
    model_solved, results = solve_strategic_bidding_model(boundary_conditions_example)
