import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置绘图字体以支持中文
try:
    plt.rcParams['axes.unicode_minus'] = False
except:
    print("SimHei font not found, using default font.")

# --- 1. 数据定义与预处理 ---
print("--- 1. 数据定义与预处理 ---")

# 基本参数
T = 96  # 96个15分钟时段
dt = 0.25  # 时间段长度（小时）
NODES = [1, 2, 3, 4, 5]
M = 1e5  # Big-M for linearization

# 定义您的机组 (Own Generators)
own_gen_info = {
    'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
    'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
    'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
}
OWN_GENS = list(own_gen_info.keys())

# 定义机组成本参数
gen_costs = {
    300: { # 300MW 燃煤
        'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
        'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555],
        'nl_cost': 80, 'su_cost': 450000, 'eco_min_pct': 0.5
    },
    600: { # 600MW 燃煤
        'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
        'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
        'nl_cost': 100, 'su_cost': 600000, 'eco_min_pct': 0.5
    },
    100: { # 100MW 燃气
        'seg_costs': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730],
        'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
        'nl_cost': 50, 'su_cost': 50000, 'eco_min_pct': 0.5
    }
}

# 扩展机组参数
for g, info in own_gen_info.items():
    cap = info['capacity']
    costs = gen_costs[cap]
    info['eco_min'] = cap * costs['eco_min_pct']
    info['seg_costs'] = costs['seg_costs']
    info['seg_caps'] = [cap * pct for pct in costs['seg_caps_pct']]
    info['nl_cost'] = costs['nl_cost']
    info['su_cost'] = costs['su_cost']

# 竞赛对手机组 (假设与我方报价相同，此处建模为按成本报价)
# 4个对手，每个对手拥有与您完全相同的3台机组
competitor_gens = {}
for i in range(1, 5): # 4 competitors
    for g, info in own_gen_info.items():
        comp_g_id = f"comp{i}_{g}"
        competitor_gens[comp_g_id] = info.copy()
        # 假设对手机组分布在其他节点 (简化假设：均匀分布)
        # 节点1,2,3各有1组对手，节点4有您自己，节点5有机组，所以将对手放在1,2,3,1
        node_map = {1:1, 2:2, 3:3, 4:2}
        if 'c1' in g: competitor_gens[comp_g_id]['node'] = node_map[i]
        if 'c2' in g: competitor_gens[comp_g_id]['node'] = node_map[i]
        if 'g1' in g: competitor_gens[comp_g_id]['node'] = 5 # 所有竞赛燃机都在节点5

# 非竞赛机组 (简化为每个节点的聚合供给曲线)
# 假设非竞赛机组按成本加随机扰动报价，这里简化为按成本报价
non_comp_gens_info = {
    'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
    'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
    'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
    'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
    'node5': {'coal_1000': 2}
}
# 简化非竞赛机组成本
non_comp_costs = {
    'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
    'gas_60': 600, 'gas_150': 580
}

non_comp_gens = {}
gen_id_counter = 0
for node_str, gens in non_comp_gens_info.items():
    node_id = int(node_str.replace('node',''))
    for gen_type, count in gens.items():
        for i in range(count):
            capacity = int(gen_type.split('_')[1])
            non_comp_gens[f"nc_{gen_id_counter}"] = {
                'capacity': capacity,
                'cost': non_comp_costs[gen_type] * (1 + np.random.uniform(-0.05, 0.05)), # 成本加随机扰动
                'node': node_id
            }
            gen_id_counter += 1

OTHER_GENS = list(competitor_gens.keys()) + list(non_comp_gens.keys())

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
# 排序并创建负荷向量
sorted_times = sorted(load_data.keys(), key=lambda x: (int(x.split(':')[0]), int(x.split(':')[1])) if x != "0:00" else (24,0))
# 将 "0:00" 移动到最后
sorted_times.append(sorted_times.pop(0))
competition_load_profile = np.array([load_data[t] for t in sorted_times])

# 计算每个节点的总负荷
node_load = np.zeros((len(NODES), T))
for i, node in enumerate(NODES):
    # 每个节点1000MW竞赛负荷 + 2000MW非竞赛负荷
    node_load[i, :] = competition_load_profile + competition_load_profile * 2

# 断面和PTDF数据
LINES = ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5']
line_limits = {'1-2': 1000, '3-1': 1000, '4-1': 1000, '4-2': 1000, '4-3': 1000, '4-5': 600}
ptdf_data = {
    '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
    '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
    '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
    '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
    '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655], # Corrected typo from ..86251
    '4-5': [0, 0, 0, 0, -0.99645]
}
PTDF = pd.DataFrame(ptdf_data, index=NODES).T

# 中长期和实时市场参数 (假设为0)
P_LT, Q_LT = {g: np.zeros(T) for g in OWN_GENS}, {g: np.zeros(T) for g in OWN_GENS}
P_RT, Q_RT = {g: np.zeros(T) for g in OWN_GENS}, {g: np.zeros(T) for g in OWN_GENS}

print("数据加载和预处理完成。")

# --- 2. 定义模型和变量 ---
print("--- 2. 定义模型和变量 ---")

model = gp.Model("Bidding_Strategy_Optimization")

# A. 您的机组决策变量
u = model.addVars(OWN_GENS, T, vtype=GRB.BINARY, name="u") # 开机状态
y = model.addVars(OWN_GENS, T, vtype=GRB.BINARY, name="y") # 启动动作
z = model.addVars(OWN_GENS, T, vtype=GRB.BINARY, name="z") # 停机动作
q_own = model.addVars(OWN_GENS, T, vtype=GRB.CONTINUOUS, name="q_own") # 总出力
q_seg_own = model.addVars(OWN_GENS, T, range(10), vtype=GRB.CONTINUOUS, name="q_seg_own") # 分段出力

# 核心决策变量：申报价格 (简化为在成本基础上加价)
# P_bid = C_seg + markup. Markup是决策变量
markup = model.addVars(OWN_GENS, T, range(10), lb=0, ub=700, vtype=GRB.CONTINUOUS, name="markup")

# B. 市场出清模拟变量
q_other = model.addVars(OTHER_GENS, T, vtype=GRB.CONTINUOUS, name="q_other") # 其他机组出力
lmp = model.addVars(NODES, T, lb=-200, ub=1000, vtype=GRB.CONTINUOUS, name="lmp") # 节点电价

# KKT条件相关变量
lambda_ = model.addVars(T, vtype=GRB.CONTINUOUS, name="lambda") # 系统能量价格 (对偶变量)
mu_pos = model.addVars(LINES, T, vtype=GRB.CONTINUOUS, name="mu_pos") # 断面阻塞价格 (正向)
mu_neg = model.addVars(LINES, T, vtype=GRB.CONTINUOUS, name="mu_neg") # 断面阻塞价格 (反向)
# 其他机组调度状态 (用于线性化)
b_other = model.addVars(OTHER_GENS, T, vtype=GRB.BINARY, name="b_other")

print("变量定义完成。")

# --- 3. 定义约束 ---
print("--- 3. 定义约束 ---")

# A. 您公司机组的运行与申报约束
for t in range(T):
    for g in OWN_GENS:
        info = own_gen_info[g]
        # 1. 启停状态关系
        u_prev = 1 if t == 0 else u[g, t-1] # 初始状态为开机
        model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
        model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")
        
        # 3. 出力上下限约束
        model.addConstr(q_own[g, t] >= info['eco_min'] * u[g, t], name=f"pmin_{g}_{t}")
        model.addConstr(q_own[g, t] <= info['capacity'] * u[g, t], name=f"pmax_{g}_{t}")
        
        # 4. 总出力与分段出力关系
        model.addConstr(q_own[g, t] == gp.quicksum(q_seg_own[g, t, n] for n in range(10)), name=f"seg_sum_{g}_{t}")
        
        # 5. 分段出力上限约束
        for n in range(10):
            model.addConstr(q_seg_own[g, t, n] <= info['seg_caps'][n], name=f"seg_cap_{g}_{t}_{n}")
            
        # 8. 申报价格单调非递减 (Markup单调非递减)
        for n in range(9):
            p_bid_n = info['seg_costs'][n] + markup[g, t, n]
            p_bid_n1 = info['seg_costs'][n+1] + markup[g, t, n+1]
            model.addConstr(p_bid_n <= p_bid_n1, name=f"monotonic_{g}_{t}_{n}")

# B. 市场出清模拟约束 (KKT条件线性化)
for t in range(T):
    # 9. 系统功率平衡约束
    total_gen = gp.quicksum(q_own[g, t] for g in OWN_GENS) + gp.quicksum(q_other[j, t] for j in OTHER_GENS)
    total_load = sum(node_load[i, t] for i in range(len(NODES)))
    model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

    # 11. 断面潮流约束
    for l_idx, l in enumerate(LINES):
        flow = gp.quicksum(PTDF.loc[l, i] * (
            gp.quicksum(q_own[g, t] for g in OWN_GENS if own_gen_info[g]['node'] == i) +
            gp.quicksum(q_other[j, t] for j in OTHER_GENS if (j in competitor_gens and competitor_gens[j]['node'] == i) or (j in non_comp_gens and non_comp_gens[j]['node'] == i)) -
            node_load[i-1, t]
        ) for i in NODES)
        model.addConstr(flow <= line_limits[l], name=f"flow_max_{l}_{t}")
        model.addConstr(flow >= -line_limits[l], name=f"flow_min_{l}_{t}")

    # 12. 节点边际电价(LMP)形成约束
    for i_idx, i in enumerate(NODES):
        congestion_component = gp.quicksum(PTDF.loc[l, i] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
        model.addConstr(lmp[i, t] == lambda_[t] + congestion_component, name=f"lmp_formation_{i}_{t}")

    # 13. KKT最优性条件关联约束 (线性化)
    # 对您公司机组
    for g in OWN_GENS:
        node = own_gen_info[g]['node']
        for n in range(10):
            p_bid = own_gen_info[g]['seg_costs'][n] + markup[g, t, n]
            # 如果 LMP > P_bid, 则该段必须满发
            # (LMP - P_bid) > 0  => q_seg = seg_cap
            # Big-M: q_seg >= seg_cap - M * (1-b) where b=1 if LMP > P_bid
            # This is complex. A simpler approach is to enforce the optimality condition directly:
            # The marginal cost of segment n must be >= LMP if it's not fully dispatched.
            # And <= LMP if it is dispatched at all.
            # (p_bid - lmp) must have the same sign as (seg_cap - q_seg)
            # This is non-linear. We use the dual formulation of the market clearing problem.
            # For each segment, its bid price must be >= LMP minus duals for capacity constraints.
            # Let's use a simplified Big-M for dispatch logic
            is_dispatched = model.addVars(range(10), vtype=GRB.BINARY, name=f"is_disp_{g}_{t}")
            for n in range(10):
                p_bid = own_gen_info[g]['seg_costs'][n] + markup[g, t, n]
                # if lmp >= p_bid, is_dispatched = 1
                model.addConstr(lmp[node, t] - p_bid >= -M * (1 - is_dispatched[n]), name=f"kkt_own_disp1_{g}_{t}_{n}")
                model.addConstr(lmp[node, t] - p_bid <= M * is_dispatched[n] - 0.01, name=f"kkt_own_disp2_{g}_{t}_{n}") # 0.01 to handle equality
                
                # if is_dispatched=1, segment must be full. if is_dispatched=0, segment must be empty.
                # This is too restrictive for the marginal unit.
                # Let's relax: if lmp < p_bid, segment must be 0. if lmp > p_bid, segment must be full.
                p_bid_prev = -GRB.INFINITY if n == 0 else (own_gen_info[g]['seg_costs'][n-1] + markup[g, t, n-1])
                
                # if lmp < p_bid, q_seg = 0
                model.addConstr(q_seg_own[g,t,n] <= M * is_dispatched[n], name=f"kkt_own_q1_{g}_{t}_{n}")
                # if lmp > p_bid_prev, q_seg = seg_cap
                if n > 0:
                    is_prev_disp = is_dispatched[n-1]
                    model.addConstr(q_seg_own[g,t,n] >= own_gen_info[g]['seg_caps'][n] * is_prev_disp, name=f"kkt_own_q2_{g}_{t}_{n}")


    # 对其他机组 (competitor and non-competitor)
    for j in OTHER_GENS:
        if j in competitor_gens:
            info = competitor_gens[j]
            # Simplified: assume competitors bid at their marginal cost (first segment)
            bid_price = info['seg_costs'][0]
            node = info['node']
            capacity = info['capacity']
        else: # non-competitor
            info = non_comp_gens[j]
            bid_price = info['cost']
            node = info['node']
            capacity = info['capacity']

        # if lmp >= bid_price, then b=1 (dispatched)
        model.addConstr(lmp[node, t] - bid_price >= -M * (1 - b_other[j, t]), name=f"kkt_other_b1_{j}_{t}")
        model.addConstr(lmp[node, t] - bid_price <= M * b_other[j, t] - 0.01, name=f"kkt_other_b2_{j}_{t}") # Small epsilon to break ties
        # Link dispatch state to output
        model.addConstr(q_other[j, t] == capacity * b_other[j, t], name=f"kkt_other_q_{j}_{t}")

print("约束定义完成。")

# --- 4. 定义目标函数 ---
print("--- 4. 定义目标函数 ---")

total_profit = gp.LinExpr()

for t in range(T):
    for g in OWN_GENS:
        info = own_gen_info[g]
        node = info['node']
        
        # 日前市场收益
        da_revenue = lmp[node, t] * q_own[g, t] * dt
        
        # 中长期合约结算 (假设为0)
        lt_settlement = (P_LT[g][t] - lmp[node, t]) * Q_LT[g][t]
        
        # 实时市场结算 (假设为0)
        rt_settlement = P_RT[g][t] * (q_own[g, t] * dt - Q_RT[g][t])
        
        # 发电成本
        prod_cost = gp.quicksum(info['seg_costs'][n] * q_seg_own[g, t, n] for n in range(10)) * dt
        nl_cost = info['nl_cost'] * u[g, t] * dt
        su_cost = info['su_cost'] * y[g, t]
        
        total_cost = prod_cost + nl_cost + su_cost
        
        profit_g_t = da_revenue + lt_settlement + rt_settlement - total_cost
        total_profit += profit_g_t

model.setObjective(total_profit, GRB.MAXIMIZE)
print("目标函数定义完成。")

# --- 5. 求解 ---
print("--- 5. 求解 ---")
# 设置Gurobi参数
model.setParam('MIPGap', 0.05) # 5%的MIP gap
model.setParam('TimeLimit', 4800) # 10分钟时间限制
model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标

try:
    model.optimize()
except gp.GurobiError as e:
    print(f"Gurobi Error code {e.errno}: {e}")
    # 如果模型不可行，计算并打印IIS
    if model.status == GRB.INFEASIBLE:
        print("Model is infeasible. Computing IIS...")
        model.computeIIS()
        model.write("model_iis.ilp")
        print("IIS written to model_iis.ilp")

# --- 6. 结果输出与绘图 ---
print("--- 6. 结果输出与绘图 ---")

if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
    if model.status == GRB.TIME_LIMIT:
        print("\nWarning: Time limit reached. Solution may be suboptimal.")
    
    print(f"\n求解完成！最优目标函数值 (总利润): {model.ObjVal:.2f}")

    # 提取结果
    results = {
        'Time': range(T),
        'Total_Profit': [0]*T,
        'Total_Revenue': [0]*T,
        'Total_Cost': [0]*T,
        'Total_Generation': [0]*T,
        'System_Load': [sum(node_load[:,t]) for t in range(T)],
    }
    for g in OWN_GENS:
        results[f'q_{g}'] = [q_own[g,t].X for t in range(T)]
        results[f'u_{g}'] = [u[g,t].X for t in range(T)]
        results[f'profit_{g}'] = [0]*T
    for i in NODES:
        results[f'lmp_{i}'] = [lmp[i,t].X for t in range(T)]

    # 计算每小时利润
    for t in range(T):
        period_profit = 0
        period_revenue = 0
        period_cost = 0
        period_gen = 0
        for g in OWN_GENS:
            info = own_gen_info[g]
            node = info['node']
            
            da_rev = lmp[node, t].X * q_own[g, t].X * dt
            
            prod_c = sum(info['seg_costs'][n] * q_seg_own[g, t, n].X for n in range(10)) * dt
            nl_c = info['nl_cost'] * u[g, t].X * dt
            su_c = info['su_cost'] * y[g, t].X
            
            profit_g_t = da_rev - (prod_c + nl_c + su_c)
            results[f'profit_{g}'][t] = profit_g_t
            
            period_profit += profit_g_t
            period_revenue += da_rev
            period_cost += (prod_c + nl_c + su_c)
            period_gen += q_own[g, t].X
            
        results['Total_Profit'][t] = period_profit
        results['Total_Revenue'][t] = period_revenue
        results['Total_Cost'][t] = period_cost
        results['Total_Generation'][t] = period_gen

    df_results = pd.DataFrame(results)
    df_results['Time_str'] = [f"{t//4:02d}:{(t%4)*15:02d}" for t in range(T)]
    
    print("\n--- 优化结果摘要 (前10个时段) ---")
    print(df_results[['Time_str', 'Total_Profit', 'Total_Generation', 'lmp_4', 'lmp_5']].head(10))

    # 绘图
    fig, axes = plt.subplots(4, 1, figsize=(15, 20), sharex=True)
    
    # 1. 机组出力图
    ax = axes[0]
    ax.stackplot(df_results['Time'], [df_results[f'q_{g}'] for g in OWN_GENS], labels=[f'Unit {g}' for g in OWN_GENS], alpha=0.8)
    ax.plot(df_results['Time'], df_results['Total_Generation'], color='k', linestyle='--', label='Total Output')
    ax.set_ylabel('Output (MW)')
    ax.set_title('Optimal output plan of my units')
    ax.legend()
    ax.grid(True)

    # 2. 节点电价图
    ax = axes[1]
    for i in NODES:
        ax.plot(df_results['Time'], df_results[f'lmp_{i}'], label=f'Node {i} LMP')
    ax.set_ylabel('Price (€/MWh)')
    ax.set_title('LMP at each node in the day-ahead market')
    ax.legend()
    ax.grid(True)

    # 3. 利润与成本图
    ax = axes[2]
    ax.plot(df_results['Time'], df_results['Total_Revenue'], label='Total Revenue', color='green')
    ax.plot(df_results['Time'], df_results['Total_Cost'], label='Total Cost', color='red')
    ax.bar(df_results['Time'], df_results['Total_Profit'], label='Profit', color='blue', alpha=0.5, width=0.8)
    ax.set_ylabel('Amount (€)')
    ax.set_title('Overall profit of my company')
    ax.legend()
    ax.grid(True)

    # 4. 申报价格 vs LMP (以g_c1为例)
    ax = axes[3]
    g_example = 'g_c1'
    node_example = own_gen_info[g_example]['node']
    
    avg_bid_price = [sum(own_gen_info[g_example]['seg_costs'][n] + markup[g_example, t, n].X for n in range(10))/10 for t in range(T)]
    min_bid_price = [own_gen_info[g_example]['seg_costs'][0] + markup[g_example, t, 0].X for t in range(T)]
    max_bid_price = [own_gen_info[g_example]['seg_costs'][9] + markup[g_example, t, 9].X for t in range(T)]
    
    ax.plot(df_results['Time'], df_results[f'lmp_{node_example}'], label=f'Node {node_example} LMP', color='k', linestyle='--')
    ax.plot(df_results['Time'], min_bid_price, label=f'{g_example} Minimum Bid Price', color='cyan')
    ax.plot(df_results['Time'], max_bid_price, label=f'{g_example} Maximum Bid Price', color='magenta')
    ax.fill_between(df_results['Time'], min_bid_price, max_bid_price, color='purple', alpha=0.2, label='Bid Price Interval')
    ax.set_ylabel('Price (€/MWh)')
    ax.set_title(f'Bid Price of Unit {g_example} vs LMP at Node {node_example}')
    ax.legend()
    ax.grid(True)

    # 设置X轴
    plt.xlabel('Time (HH:MM)')
    xticks = range(0, T, T//8)
    xticklabels = [df_results['Time_str'][t] for t in xticks]
    plt.xticks(xticks, xticklabels, rotation=45)
    
    plt.tight_layout()
    plt.show()

elif model.status == GRB.INFEASIBLE:
    print("\n模型无解。请检查约束条件是否存在冲突。")
else:
    print(f"\n优化未成功，状态码: {model.status}")
