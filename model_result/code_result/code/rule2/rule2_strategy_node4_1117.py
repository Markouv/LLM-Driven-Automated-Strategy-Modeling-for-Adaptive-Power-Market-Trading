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
    D = { (i, t): base_load[t] * 1 for i in NODES for t in TIME } # 每个节点负荷为基础负荷的3倍

    # PTDF矩阵
    ptdf = pd.DataFrame(ptdf_data, index=NODES).T

    # 补充未提供的参数 (根据实际情况设定)
    for g in OWN_GENS:
        cap = gen_params[g]['capacity']
        gen_params[g]['eco_min_pct'] = 0.5
        gen_params[g]['ramp_pct'] = 1 # 100% of capacity per 15-min
        gen_params[g]['min_on_time'] = 0 # 2 hours
        gen_params[g]['min_off_time'] = 0 # 2 hours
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
            u_prev = u[g, t-1] if t > 0 else 1 # 假设初始状态为开机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"yz_exclusive_{g}_{t}")

            # 爬坡/滑坡约束
            # if t > 0:
            #     model.addConstr(q[g, t] - q[g, t-1] <= params['ramp_up'], name=f"ramp_up_{g}_{t}")
            #     model.addConstr(q[g, t-1] - q[g, t] <= params['ramp_down'], name=f"ramp_down_{g}_{t}")
            
            # 报价价格单调非递减
            for n in range(N_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"price_monotonic_{g}_{t}_{n}")

        # 最小开停机时间
        # for t in range(params['min_on_time'], T):
        #     model.addConstr(gp.quicksum(y[g, i] for i in range(t - params['min_on_time'], t + 1)) <= u[g, t], name=f"min_on_{g}_{t}")
        # for t in range(params['min_off_time'], T):
        #     model.addConstr(gp.quicksum(z[g, i] for i in range(t - params['min_off_time'], t + 1)) <= 1 - u[g, t], name=f"min_off_{g}_{t}")

    # --- 3.2 下层问题的KKT条件 ---
    print("    - 3.2 KKT conditions of the lower-level problem")
    
    # 整合所有竞赛机组的报价
    # 对手机组报价与您的同类型机组相同
    COMP_P_bid = {}
    for g_comp in COMP_GENS:
        # 解析竞赛机组名称：格式为 'c1_c1', 'c1_c2', 'c1_g1' 等
        parts = g_comp.split('_')
        comp_id = parts[0]  # 'c1', 'c2', 'c3', 'c4'
        gen_key = parts[1]  # 'c1', 'c2', 'g1' 等
        
        # 从原始数据中获取机组信息
        all_comp_info = {'c1': comp1_gen_info, 'c2': comp2_gen_info, 'c3': comp3_gen_info, 'c4': comp4_gen_info}
        comp_info = all_comp_info[comp_id]
        gen_info = comp_info[gen_key]
        cap = gen_info['capacity']
        
        # 根据容量找到对应的自有机组作为参考
        # 自有机组格式为 'g_c1', 'g_c2', 'g_g1'，容量对应 300, 600, 100
        cap_to_own_gen = {300: 'g_c1', 600: 'g_c2', 100: 'g_g1'}
        if cap in cap_to_own_gen:
            g_own_ref = cap_to_own_gen[cap]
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
                gp.quicksum(Q_clear[g, t] for g_node in NODES for g in ALL_GENS if gen_params[g]['node'] == g_node) - D[i, t]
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
                bid_price = P_bid[g, t, 5]
            elif gen_params[g]['type'] == 'comp':
                bid_price = COMP_P_bid[g, t, 5]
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
                    bid_prices_str = [f'{results["own_p_bid"][g, t, n]:.2f}' for n in range(3)]
                    print(f"    Bid Prices: {bid_prices_str} ...")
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
    T = 12  # 12个15分钟时段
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
