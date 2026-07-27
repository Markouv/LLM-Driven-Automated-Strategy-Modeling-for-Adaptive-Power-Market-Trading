import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置中文字体，用于绘图
try:
    plt.rcParams['axes.unicode_minus'] = False
except:
    print("SimHei font not found, using default font for plots.")

def solve_bidding_strategy():
    """
    构建并求解电力市场双层报价优化模型
    """
    
    # =============================================================================
    # 1. 数据准备 (Data Preparation)
    # =============================================================================
    print("Step 1: Preparing data...")

    # --- 集合定义 ---
    T = 72  # 96个时间段 (15分钟)
    time_periods = range(T)
    
    # 我方拥有的机组
    my_units_info = {
        'G_C1': {'type': 'coal_300', 'node': 4, 'p_max': 300, 'p_min': 150},
        'G_C2': {'type': 'coal_600', 'node': 4, 'p_max': 600, 'p_min': 300},
        'G_G1': {'type': 'gas_100',  'node': 5, 'p_max': 100, 'p_min': 50}
    }
    my_units = list(my_units_info.keys())
    
    # 其他市场参与者机组 (根据节点信息创建)
    # 为了简化，我们将同节点同类型的非竞赛机组聚合
    # 成本设定：基于行业常识，非竞赛机组成本略低于竞赛机组，以模拟其优先出清
    other_units_info = {
        # Node 1
        'O_N1_C300': {'node': 1, 'p_max': 2 * 300, 'cost': 270},
        'O_N1_C600': {'node': 1, 'p_max': 2 * 600, 'cost': 220},
        'O_N1_C1000':{'node': 1, 'p_max': 1 * 1000,'cost': 200},
        'O_N1_G60':  {'node': 1, 'p_max': 1 * 60,  'cost': 540},
        'O_N1_G150': {'node': 1, 'p_max': 1 * 150, 'cost': 520},
        # Node 2
        'O_N2_C300': {'node': 2, 'p_max': 3 * 300, 'cost': 270},
        'O_N2_C600': {'node': 2, 'p_max': 3 * 600, 'cost': 220},
        'O_N2_C1000':{'node': 2, 'p_max': 1 * 1000,'cost': 200},
        'O_N2_G60':  {'node': 2, 'p_max': 1 * 60,  'cost': 540},
        'O_N2_G150': {'node': 2, 'p_max': 1 * 150, 'cost': 520},
        # Node 3
        'O_N3_C300': {'node': 3, 'p_max': 3 * 300, 'cost': 270},
        'O_N3_C600': {'node': 3, 'p_max': 3 * 600, 'cost': 220},
        'O_N3_G60':  {'node': 3, 'p_max': 2 * 60,  'cost': 540},
        'O_N3_G150': {'node': 3, 'p_max': 2 * 150, 'cost': 520},
        # Node 4
        'O_N4_C300': {'node': 4, 'p_max': 2 * 300, 'cost': 270},
        'O_N4_C600': {'node': 4, 'p_max': 2 * 600, 'cost': 220},
        'O_N4_C1000':{'node': 4, 'p_max': 1 * 1000,'cost': 200},
        'O_N4_G60':  {'node': 4, 'p_max': 1 * 60,  'cost': 540},
        'O_N4_G150': {'node': 4, 'p_max': 1 * 150, 'cost': 520},
        # Node 5
        'O_N5_C1000':{'node': 5, 'p_max': 2 * 1000,'cost': 200},
    }
    other_units = list(other_units_info.keys())

    nodes = range(1, 6)
    num_segments = 10

    # --- 成本参数 ---
    costs = {
        'coal_300': {
            'seg_cost': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
            'seg_max': [150, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67],
            'no_load': 80, 'startup': 450000
        },
        'coal_600': {
            'seg_cost': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
            'seg_max': [300, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.34],
            'no_load': 100, 'startup': 600000
        },
        'gas_100': {
            'seg_cost': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730],
            'seg_max': [50, 5.56, 5.55, 5.56, 5.55, 5.56, 5.55, 5.56, 5.55, 5.56],
            'no_load': 50, 'startup': 50000
        }
    }
    
    # --- 负荷数据 ---
    # 竞赛负荷数据
    load_data_comp = [
        797.1276, 793.894, 786.5441, 774.7282, 771.7163, 764.1612, 755.2444, 757.24, 750.6881, 746.6748,
        743.7327, 740.6529, 738.7653, 735.6136, 739.1668, 736.0828, 734.3405, 736.9103, 736.2777, 738.1591,
        743.4193, 751.6267, 760.6268, 766.8515, 786.4654, 799.9669, 825.3609, 846.731, 869.0839, 900.5043,
        926.2074, 950.9055, 964.6518, 981.7484, 989.1703, 988.0574, 993.7503, 995.5525, 998.9463, 995.712,
        1000.257, 997.7708, 991.2205, 960.2665, 945.1954, 921.7768, 905.2902, 907.3183, 923.2239, 941.8349,
        955.6689, 955.5683, 955.5588, 952.1439, 959.0636, 952.4401, 953.577, 958.952, 959.7296, 953.7838,
        965.9529, 962.8362, 977.3198, 979.2609, 992.9179, 985.7811, 990.2856, 968.8051, 967.4703, 968.4291,
        978.0475, 975.6211, 969.696, 971.2895, 966.944, 967.733, 962.0304, 951.7896, 955.1929, 942.8567,
        944.5985, 939.5265, 940.9933, 933.0049, 930.7312, 920.7206, 911.1244, 904.355, 908.3428, 890.4441,
        876.6101, 862.199, 844.1612, 826.3678, 816.5604, 803.965
    ]
    # 总负荷 = 竞赛负荷 + 非竞赛负荷 = 竞赛负荷 * 3
    # 均匀分布到5个节点
    node_load = { (i, t): 2 * load_data_comp[t] for i in nodes for t in time_periods }

    # --- 网络参数 ---
    lines = ['1-2', '1-3', '1-4', '2-4', '3-4', '4-5']
    line_limits = {'1-2': 2000, '1-3': 2000, '1-4': 2000, '2-4': 2000, '3-4': 2000, '4-5': 600}
    
    ptdf_data = {
        '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
        '1-3': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625], #断面3-1与1-3方向相反
        '1-4': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288], #断面4-1与1-4方向相反
        '2-4': [-0.36583, -0.81848, -0.11501, -0.00211, 0], #断面4-2与2-4方向相反
        '3-4': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655], #断面4-3与3-4方向相反
        '4-5': [0, 0, 0, 0, -0.99645]
    }
    ptdf = pd.DataFrame(ptdf_data, index=nodes).T
    
    # --- 其他参数 ---
    dt = 0.25  # 时间间隔，小时
    M = 1e5    # 大M，用于KKT条件线性化
    
    # 假设中长期和实时市场交易量为0，专注于日前市场策略
    P_LT, Q_LT = 0, 0
    P_RT, Q_RT = 0, 0

    # =============================================================================
    # 2. 模型构建 (Model Building)
    # =============================================================================
    print("Step 2: Building the optimization model...")
    
    model = gp.Model("StrategicBidding")

    # --- 变量定义 ---
    # 我方机组决策变量
    q_my = model.addVars(my_units, time_periods, name="q_my") # 总出力
    q_my_seg = model.addVars(my_units, time_periods, num_segments, name="q_my_seg") # 分段出力
    u = model.addVars(my_units, time_periods, vtype=GRB.BINARY, name="u") # 开机状态
    y = model.addVars(my_units, time_periods, vtype=GRB.BINARY, name="y") # 启动动作
    z = model.addVars(my_units, time_periods, vtype=GRB.BINARY, name="z") # 停机动作
    
    # 申报决策变量
    P_bid = model.addVars(my_units, time_periods, num_segments, lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(my_units, time_periods, num_segments, name="Q_bid")

    # 市场出清模拟变量
    q_other = model.addVars(other_units, time_periods, name="q_other") # 其他机组出力
    lmp = model.addVars(nodes, time_periods, lb=-GRB.INFINITY, name="lmp") # 节点电价
    
    # 对偶变量
    lambda_ = model.addVars(time_periods, lb=-GRB.INFINITY, name="lambda") # 功率平衡约束
    mu_pos = model.addVars(lines, time_periods, name="mu_pos") # 断面约束正向
    mu_neg = model.addVars(lines, time_periods, name="mu_neg") # 断面约束负向
    
    # KKT条件线性化所需的辅助二元变量
    k_my = model.addVars(my_units, time_periods, num_segments, vtype=GRB.BINARY, name="k_my")
    k_other = model.addVars(other_units, time_periods, vtype=GRB.BINARY, name="k_other")

    # --- 目标函数 ---
    # 日前市场收益
    pi_da = gp.quicksum(lmp[my_units_info[g]['node'], t] * q_my[g, t] * dt 
                       for g in my_units for t in time_periods)
    
    # 总发电成本
    cost_total = gp.quicksum(
        (gp.quicksum(costs[my_units_info[g]['type']]['seg_cost'][n] * q_my_seg[g, t, n] for n in range(num_segments)) + \
         costs[my_units_info[g]['type']]['no_load'] * u[g, t]) * dt + \
        costs[my_units_info[g]['type']]['startup'] * y[g, t]
        for g in my_units for t in time_periods
    )
    
    # 假设中长期和实时市场收益为0
    pi_lt = 0
    pi_rt = 0
    
    model.setObjective(pi_da + pi_lt + pi_rt - cost_total, GRB.MAXIMIZE)

    # --- 约束条件 ---
    print("Step 2a: Adding constraints for my units...")
    # A. 我方机组的运行与申报约束
    for t in time_periods:
        for g in my_units:
            g_info = my_units_info[g]
            g_costs = costs[g_info['type']]
            
            # 1. 启停状态关系
            u_prev = 1 if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"uc_mutex_{g}_{t}")

            # 3. 出力上下限
            model.addConstr(q_my[g, t] >= g_info['p_min'] * u[g, t], name=f"pmin_{g}_{t}")
            model.addConstr(q_my[g, t] <= g_info['p_max'] * u[g, t], name=f"pmax_{g}_{t}")

            # 4. 总出力与分段出力关系
            model.addConstr(q_my[g, t] == gp.quicksum(q_my_seg[g, t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")

            # 5. 分段出力上限
            for n in range(num_segments):
                model.addConstr(q_my_seg[g, t, n] >= 0, name=f"q_seg_min_{g}_{t}_{n}")
                model.addConstr(q_my_seg[g, t, n] <= g_costs['seg_max'][n], name=f"q_seg_max_{g}_{t}_{n}")

            # 6. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(num_segments)) <= g_info['p_max'], name=f"q_bid_sum_{g}_{t}")
            # 申报电量与成本分段容量一致
            for n in range(num_segments):
                 model.addConstr(Q_bid[g, t, n] <= g_costs['seg_max'][n], name=f"q_bid_match_{g}_{t}_{n}")

            # 8. 申报价格单调非递减
            for n in range(num_segments - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"p_bid_mono_{g}_{t}_{n}")

    print("Step 2b: Adding market clearing simulation constraints...")
    # B. 市场出清模拟约束
    for t in time_periods:
        # 9. 系统功率平衡
        total_gen_my = gp.quicksum(q_my[g, t] for g in my_units)
        total_gen_other = gp.quicksum(q_other[j, t] for j in other_units)
        total_load = gp.quicksum(node_load[i, t] for i in nodes)
        model.addConstr(total_gen_my + total_gen_other == total_load, name=f"power_balance_{t}")

        # 10. 其他机组出力约束
        for j in other_units:
            model.addConstr(q_other[j, t] >= 0, name=f"q_other_min_{j}_{t}")
            model.addConstr(q_other[j, t] <= other_units_info[j]['p_max'], name=f"q_other_max_{j}_{t}")

        # 11. 断面潮流约束
        for l in lines:
            node_injection = gp.quicksum(
                ptdf.loc[l, i] * (
                    gp.quicksum(q_my[g, t] for g in my_units if my_units_info[g]['node'] == i) +
                    gp.quicksum(q_other[j, t] for j in other_units if other_units_info[j]['node'] == i) -
                    node_load[i, t]
                ) for i in nodes
            )
            model.addConstr(node_injection <= line_limits[l], name=f"line_pos_{l}_{t}")
            model.addConstr(node_injection >= -line_limits[l], name=f"line_neg_{l}_{t}")

        # 12. 节点边际电价(LMP)形成
        for i in nodes:
            congestion_comp = gp.quicksum(ptdf.loc[l, i] * (mu_pos[l, t] - mu_neg[l, t]) for l in lines)
            model.addConstr(lmp[i, t] == lambda_[t] - congestion_comp, name=f"lmp_def_{i}_{t}")

        # 13. KKT最优性条件关联约束 (线性化)
        # 对我方机组
        for g in my_units:
            g_node = my_units_info[g]['node']
            for n in range(num_segments):
                # 互补松弛条件: q_my_seg[g,t,n] * (lmp - P_bid - dual_vars) = 0
                # 线性化: lmp - P_bid >= 0  (if q_my_seg > 0)
                #          q_my_seg = 0    (if lmp - P_bid < 0)
                model.addConstr(lmp[g_node, t] - P_bid[g, t, n] <= M * k_my[g, t, n], name=f"kkt_my_1_{g}_{t}_{n}")
                model.addConstr(q_my_seg[g, t, n] <= M * (1 - k_my[g, t, n]), name=f"kkt_my_2_{g}_{t}_{n}")
        
        # 对其他机组
        for j in other_units:
            j_node = other_units_info[j]['node']
            j_cost = other_units_info[j]['cost']
            # 互补松弛条件: q_other[j,t] * (lmp - cost) = 0
            # 线性化: lmp - cost >= 0  (if q_other > 0)
            #          q_other = 0    (if lmp - cost < 0)
            model.addConstr(lmp[j_node, t] - j_cost <= M * k_other[j, t], name=f"kkt_other_1_{j}_{t}")
            model.addConstr(q_other[j, t] <= M * (1 - k_other[j, t]), name=f"kkt_other_2_{j}_{t}")

    # =============================================================================
    # 3. 模型求解 (Solve Model)
    # =============================================================================
    print("Step 3: Solving the model...")
    model.setParam('FeasibilityTol', 1e-2)  # 默认是1e-6
    model.setParam('IntFeasTol', 1e-1)     # 默认是1e-5
    model.setParam('MIPGap', 0.05) # 设置5%的MIP gap
    model.setParam('TimeLimit', 3600) # 设置1小时求解时间限制
    model.optimize()

    # =============================================================================
    # 4. 结果分析 (Analyze Results)
    # =============================================================================
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print("\nStep 4: Analyzing results...")
        
        results = {}
        results['objective'] = model.ObjVal
        
        # 提取我方机组结果
        my_units_results = {}
        for g in my_units:
            my_units_results[g] = {
                'status': [u[g,t].X for t in time_periods],
                'dispatch': [q_my[g,t].X for t in time_periods],
                'startup': [y[g,t].X for t in time_periods],
                'shutdown': [z[g,t].X for t in time_periods],
                'avg_bid_price': [np.mean([P_bid[g,t,n].X for n in range(num_segments)]) for t in time_periods]
            }
        results['my_units'] = my_units_results
        
        # 提取LMP结果
        lmp_results = pd.DataFrame({f'Node_{i}': [lmp[i,t].X for t in time_periods] for i in nodes})
        results['lmp'] = lmp_results
        
        # 提取断面潮流结果
        flow_results = pd.DataFrame()
        for l in lines:
            flow_results[l] = [
                sum(ptdf.loc[l, i] * (
                    sum(q_my[g, t].X for g in my_units if my_units_info[g]['node'] == i) +
                    sum(q_other[j, t].X for j in other_units if other_units_info[j]['node'] == i) -
                    node_load[i, t]
                ) for i in nodes) for t in time_periods
            ]
        results['flows'] = flow_results

        print(f"\n求解完成! 最大总利润: {results['objective']:.2f}")
        
        # --- 结果可视化 ---
        time_axis = [f"{t//4:02d}:{(t%4)*15:02d}" for t in time_periods]

        # 1. 我方机组出力与启停
        fig, axes = plt.subplots(len(my_units), 1, figsize=(15, 10), sharex=True)
        fig.suptitle('Optimization results of my units', fontsize=16)
        for i, g in enumerate(my_units):
            ax = axes[i]
            ax.plot(time_periods, results['my_units'][g]['dispatch'], label=f'{g} Output (MW)', color='blue')
            ax.set_ylabel('Output (MW)')
            ax.set_title(g)
            ax.grid(True, linestyle='--', alpha=0.6)
            
            ax2 = ax.twinx()
            ax2.step(time_periods, results['my_units'][g]['status'], where='post', label=f'{g} On/Off', color='red', linestyle='--')
            ax2.set_ylabel('On/Off')
            ax2.set_ylim(-0.1, 1.1)
            ax2.set_yticks([0, 1])
            
            fig.legend(loc='upper right', bbox_to_anchor=(0.9, 0.9))

        plt.xticks(range(0, 72, 9), time_axis[0:72:9], rotation=45)
        plt.xlabel('time')
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        plt.show()

        # 2. 节点电价 (LMP)
        plt.figure(figsize=(15, 7))
        for i in nodes:
            plt.plot(time_periods, results['lmp'][f'Node_{i}'], label=f'Node {i} LMP')
        plt.title('Predicted marginal price (LMP) at each node', fontsize=16)
        plt.ylabel('Price (€/MWh)')
        plt.xlabel('time')
        plt.xticks(range(0, 72, 9), time_axis[0:72:9], rotation=45)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()

        # 3. 关键断面潮流
        plt.figure(figsize=(15, 7))
        plt.plot(time_periods, results['flows']['4-5'], label='Flow of critical section 4-5 (MW)', color='red')
        plt.axhline(y=line_limits['4-5'], color='black', linestyle='--', label=f'Forward limit ({line_limits["4-5"]} MW)')
        plt.axhline(y=-line_limits['4-5'], color='black', linestyle='-.', label=f'Backward limit ({-line_limits["4-5"]} MW)')
        plt.title('Flow of critical section 4-5', fontsize=16)
        plt.ylabel('Flow (MW)')
        plt.xlabel('time')
        plt.xticks(range(0, 72, 9), time_axis[0:72:9], rotation=45)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()
        
        return results

    else:
        print("模型求解失败，状态码:", model.status)
        return None

# --- 主程序入口 ---
if __name__ == "__main__":
    results = solve_bidding_strategy()
