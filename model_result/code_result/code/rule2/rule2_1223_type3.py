from unittest import result
import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于混合整数二次规划 (MIQP) 的日前市场交易策略优化模型
    """
    
    # ==========================================
    # 1. 数据解包与预处理
    # ==========================================
    
    # 基础参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    unit_ids = boundary_conditions['unit_ids']
    node_ids = boundary_conditions['node_ids']
    node_unit_mapping = boundary_conditions['node_unit_mapping']
    
    # 反向映射：通过机组ID查找其所在的节点ID
    unit_to_node = {}
    for nid, u_list in node_unit_mapping.items():
        for uid in u_list:
            unit_to_node[uid] = nid

    # 机组特性
    uc = boundary_conditions['unit_characteristics']
    
    # 中长期合约
    ltc = boundary_conditions['long_term_contracts']
    
    # 市场价格参数 (古诺模型)
    mpp = boundary_conditions['market_price_params']
    
    # 创建模型
    model = gp.Model("Generator_Bidding_Strategy")
    
    # ==========================================
    # 2. 定义决策变量
    # ==========================================
    
    # 字典用于存储变量
    u = {}      # 运行状态
    y = {}      # 启动决策
    z = {}      # 停机决策
    q = {}      # 总出力
    q_seg = {}  # 分段出力
    
    for g in unit_ids:
        # 获取该机组的分段信息
        segments = uc[g]['cost_segments']
        seg_ids = [seg['segment_id'] for seg in segments]
        
        for t in range(T):
            # 二进制变量
            u[g, t] = model.addVar(vtype=GRB.BINARY, name=f"u_{g}_{t}")
            y[g, t] = model.addVar(vtype=GRB.BINARY, name=f"y_{g}_{t}")
            z[g, t] = model.addVar(vtype=GRB.BINARY, name=f"z_{g}_{t}")
            
            # 连续变量
            q[g, t] = model.addVar(lb=0, vtype=GRB.CONTINUOUS, name=f"q_{g}_{t}")
            
            for n_idx in seg_ids:
                q_seg[g, t, n_idx] = model.addVar(lb=0, vtype=GRB.CONTINUOUS, name=f"q_seg_{g}_{t}_{n_idx}")

    model.update()

    # ==========================================
    # 3. 定义约束条件
    # ==========================================
    
    for g in unit_ids:
        # 提取机组参数
        P_min = uc[g]['min_eco_output']
        P_max = uc[g]['max_output']
        R_up = uc[g]['ramp_up_rate']
        R_down = uc[g]['ramp_down_rate']
        T_on_min = uc[g]['min_on_time']
        T_off_min = uc[g]['min_off_time']
        
        # 初始状态
        u0 = uc[g]['initial_status']
        # 假设初始出力：如果开机则为最小出力(保守估计)，如果停机则为0。
        # 实际工程中通常需要 explicit initial output，此处根据逻辑推断。
        q0 = P_min if u0 == 1 else 0.0 
        
        # 初始连续时间
        T_on_init = uc[g]['initial_on_duration']
        T_off_init = uc[g]['initial_off_duration']
        
        segments = uc[g]['cost_segments']

        # --- 初始时刻的历史状态约束 (Min Up/Down Initial Check) ---
        # 如果初始时刻已经开机，且运行时间不足最小开机时间，则必须继续开机
        if u0 == 1:
            remain_on = max(0, T_on_min - T_on_init)
            for t in range(min(remain_on, T)):
                model.addConstr(u[g, t] == 1, name=f"Init_MinOn_{g}_{t}")
        
        # 如果初始时刻已经停机，且停机时间不足最小停机时间，则必须继续停机
        if u0 == 0:
            remain_off = max(0, T_off_min - T_off_init)
            for t in range(min(remain_off, T)):
                model.addConstr(u[g, t] == 0, name=f"Init_MinOff_{g}_{t}")

        for t in range(T):
            # 1. 启停状态关系
            # u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t}
            u_prev = u[g, t-1] if t > 0 else u0
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"Logic_Status_{g}_{t}")
            
            # 2. 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"Logic_Mutex_{g}_{t}")
            
            # 3. 出力上下限约束
            model.addConstr(q[g, t] >= P_min * u[g, t], name=f"Min_Power_{g}_{t}")
            model.addConstr(q[g, t] <= P_max * u[g, t], name=f"Max_Power_{g}_{t}")
            
            # 4. 爬坡滑坡约束
            q_prev = q[g, t-1] if t > 0 else q0
            # 向上: q_t - q_{t-1} <= R_up * u_{t-1} + P_max * y_t
            # 注意：如果 t=0, u_{t-1} 是 u0
            model.addConstr(q[g, t] - q_prev <= R_up * u_prev + P_max * y[g, t], name=f"Ramp_Up_{g}_{t}")
            
            # 向下: q_{t-1} - q_t <= R_down * u_t + P_max * z_t
            model.addConstr(q_prev - q[g, t] <= R_down * u[g, t] + P_max * z[g, t], name=f"Ramp_Down_{g}_{t}")
            
            # 5. 最小开机时间约束 (Rolling Window)
            # 公式: sum(u[tau]) >= T_on_min * y[t]
            # 范围: tau from t - T_on_min + 1 to t
            # 仅当 t >= T_on_min - 1 时应用 (Python 0-indexed)
            if t >= T_on_min - 1:
                model.addConstr(
                    gp.quicksum(u[g, tau] for tau in range(t - T_on_min + 1, t + 1)) >= T_on_min * y[g, t],
                    name=f"Min_On_Time_{g}_{t}"
                )
            
            # 6. 最小停机时间约束 (Rolling Window)
            # 公式: sum(1 - u[tau]) >= T_off_min * z[t]
            if t >= T_off_min - 1:
                model.addConstr(
                    gp.quicksum(1 - u[g, tau] for tau in range(t - T_off_min + 1, t + 1)) >= T_off_min * z[g, t],
                    name=f"Min_Off_Time_{g}_{t}"
                )
            
            # 7. 总出力与分段出力关系
            seg_sum = gp.quicksum(q_seg[g, t, s['segment_id']] for s in segments)
            model.addConstr(q[g, t] == seg_sum, name=f"Segment_Sum_{g}_{t}")
            
            # 8. 分段出力上限约束
            for s in segments:
                sid = s['segment_id']
                cap = s['segment_capacity']
                model.addConstr(q_seg[g, t, sid] <= cap, name=f"Segment_Cap_{g}_{t}_{sid}")

    # ==========================================
    # 4. 构建目标函数
    # ==========================================
    
    obj_expr = 0
    
    # 辅助表达式：节点总出力 q_{j,t}^{total}
    # 为了构建二次目标函数，我们需要显式地表示每个节点在每个时刻的总出力
    node_total_q_expr = {} # (j, t) -> LinExpr
    
    for t in range(T):
        for j in node_ids:
            units_in_node = node_unit_mapping[j]
            if not units_in_node:
                node_total_q_expr[j, t] = 0
            else:
                node_total_q_expr[j, t] = gp.quicksum(q[g, t] for g in units_in_node)
    
    # 逐项构建目标函数
    
    # A. 成本项 (Cost)
    # C_total = sum( (sum(C_seg * q_seg) * dt + C_nl * u * dt + C_su * y) )
    cost_term = 0
    for t in range(T):
        for g in unit_ids:
            # 变动成本
            var_cost = gp.quicksum(
                s['marginal_cost'] * q_seg[g, t, s['segment_id']] 
                for s in uc[g]['cost_segments']
            )
            # 固定成本
            fixed_cost = uc[g]['no_load_cost'] * u[g, t]
            # 启动成本
            start_cost = uc[g]['startup_cost'] * y[g, t]
            
            cost_term += (var_cost + fixed_cost) * dt + start_cost
            
    # B. 收益项 (Revenue)
    # Pi_LT + Pi_DA
    # Pi_LT = sum( (P_LT - P_DA) * Q_LT )
    # Pi_DA = sum( P_DA * Q_DA ) = sum( P_DA * q_total * dt )
    # 其中 P_DA = a - b * q_total
    
    revenue_term = 0
    
    for t in range(T):
        for j in node_ids:
            # 获取该节点该时刻的市场参数
            a_jt = mpp[j]['intercept_a'][t]
            b_jt = mpp[j]['slope_b'][t]
            
            q_total_jt = node_total_q_expr[j, t]
            
            # 价格表达式 P_DA (注意：这是一个关于决策变量的线性表达式)
            p_da_expr = a_jt - b_jt * q_total_jt
            
            # 1. 中长期合约结算收益
            # sum_{g in G_j} (P_LT - P_DA) * Q_LT
            # = sum (P_LT * Q_LT) - P_DA * sum(Q_LT)
            units_in_node = node_unit_mapping[j]
            sum_Q_LT = 0
            sum_PLT_QLT = 0
            
            for g in units_in_node:
                p_lt = ltc[g]['price'][t]
                q_lt = ltc[g]['quantity'][t]
                sum_Q_LT += q_lt
                sum_PLT_QLT += p_lt * q_lt
            
            # LT 部分收益
            # 展开: Constant - (a - b*q_total) * Sum_Q_LT
            #     = Constant - a*Sum_Q_LT + b * Sum_Q_LT * q_total
            revenue_term += sum_PLT_QLT - p_da_expr * sum_Q_LT
            
            # 2. 日前全量结算收益
            # P_DA * q_total * dt
            # = (a - b * q_total) * q_total * dt
            # = a * q_total * dt - b * (q_total)^2 * dt
            revenue_term += (a_jt * q_total_jt - b_jt * q_total_jt * q_total_jt) * dt

    # 总目标：最大化利润
    model.setObjective(revenue_term - cost_term, GRB.MAXIMIZE)
    
    # ==========================================
    # 5. 求解
    # ==========================================
    
    # 设置参数 (可选)
    model.setParam('OutputFlag', 0) # 关闭求解日志输出
    model.setParam('MIPGap', 1e-4)  # 设置MIP间隙
    
    model.optimize()
    
    # ==========================================
    # 6. 结果封装
    # ==========================================
    
    results = {
        "total_profit": 0.0,
        "unit_decisions": {},
        "market_outcomes": {}
    }
    
    if model.status == GRB.OPTIMAL:
        results["total_profit"] = model.ObjVal
        
        # 封装机组决策
        for g in unit_ids:
            # 提取分段出力
            seg_power_list = []
            segments = uc[g]['cost_segments']
            seg_ids = [s['segment_id'] for s in segments]
            
            for t in range(T):
                t_segs = [q_seg[g, t, nid].X for nid in seg_ids]
                seg_power_list.append(t_segs)
            
            results["unit_decisions"][g] = {
                "status_u": [int(round(u[g, t].X)) for t in range(T)],
                "startup_y": [int(round(y[g, t].X)) for t in range(T)],
                "shutdown_z": [int(round(z[g, t].X)) for t in range(T)],
                "power_output_q": [q[g, t].X for t in range(T)],
                "segment_power_q_n": seg_power_list
            }
            
        # 封装市场结果
        for j in node_ids:
            node_q_list = []
            price_list = []
            
            for t in range(T):
                # 计算节点总出力
                q_val = 0
                if j in node_unit_mapping:
                    for g in node_unit_mapping[j]:
                        q_val += q[g, t].X
                node_q_list.append(q_val)
                
                # 计算出清价格
                a = mpp[j]['intercept_a'][t]
                b = mpp[j]['slope_b'][t]
                price = a - b * q_val
                price_list.append(price)
                
            results["market_outcomes"][j] = {
                "node_total_output": node_q_list,
                "cleared_price_DA": price_list
            }
            
    else:
        print(f"Optimization failed with status: {model.status}")
        # 在实际应用中可能需要抛出异常或返回特定错误码
        
    return results

if __name__ == "__main__":
    boundary_conditions = {
        "T": 96,
        "dt": 0.25,
        "node_ids": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "node_unit_mapping": {
            "4": ["g_c1", "g_c2"],
            "5": ["g_g1"]
        },
        "unit_characteristics": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "segment_capacity": 150, "marginal_cost": 280},
                    {"segment_id": 1, "segment_capacity": 16.67, "marginal_cost": 300},
                    {"segment_id": 2, "segment_capacity": 16.67, "marginal_cost": 320},
                    {"segment_id": 3, "segment_capacity": 16.67, "marginal_cost": 340},
                    {"segment_id": 4, "segment_capacity": 16.67, "marginal_cost": 360},
                    {"segment_id": 5, "segment_capacity": 16.67, "marginal_cost": 380},
                    {"segment_id": 6, "segment_capacity": 16.67, "marginal_cost": 400},
                    {"segment_id": 7, "segment_capacity": 16.67, "marginal_cost": 420},
                    {"segment_id": 8, "segment_capacity": 16.67, "marginal_cost": 440},
                    {"segment_id": 9, "segment_capacity": 16.67, "marginal_cost": 460}
                ],
                "no_load_cost": 80,
                "startup_cost": 450000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_duration": 1,
                "initial_off_duration": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 300,
                "ramp_up_rate": 70,
                "ramp_down_rate": 70
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "segment_capacity": 300, "marginal_cost": 230},
                    {"segment_id": 1, "segment_capacity": 33.33, "marginal_cost": 250},
                    {"segment_id": 2, "segment_capacity": 33.33, "marginal_cost": 270},
                    {"segment_id": 3, "segment_capacity": 33.33, "marginal_cost": 290},
                    {"segment_id": 4, "segment_capacity": 33.33, "marginal_cost": 310},
                    {"segment_id": 5, "segment_capacity": 33.33, "marginal_cost": 330},
                    {"segment_id": 6, "segment_capacity": 33.33, "marginal_cost": 350},
                    {"segment_id": 7, "segment_capacity": 33.33, "marginal_cost": 370},
                    {"segment_id": 8, "segment_capacity": 33.33, "marginal_cost": 390},
                    {"segment_id": 9, "segment_capacity": 33.33, "marginal_cost": 410}
                ],
                "no_load_cost": 100,
                "startup_cost": 600000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_duration": 1,
                "initial_off_duration": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 600,
                "ramp_up_rate": 50,
                "ramp_down_rate": 50
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node": "5",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "segment_capacity": 50, "marginal_cost": 550},
                    {"segment_id": 1, "segment_capacity": 5.56, "marginal_cost": 570},
                    {"segment_id": 2, "segment_capacity": 5.56, "marginal_cost": 590},
                    {"segment_id": 3, "segment_capacity": 5.56, "marginal_cost": 610},
                    {"segment_id": 4, "segment_capacity": 5.56, "marginal_cost": 630},
                    {"segment_id": 5, "segment_capacity": 5.56, "marginal_cost": 650},
                    {"segment_id": 6, "segment_capacity": 5.56, "marginal_cost": 670},
                    {"segment_id": 7, "segment_capacity": 5.56, "marginal_cost": 690},
                    {"segment_id": 8, "segment_capacity": 5.56, "marginal_cost": 710},
                    {"segment_id": 9, "segment_capacity": 5.56, "marginal_cost": 730}
                ],
                "no_load_cost": 50,
                "startup_cost": 50000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_duration": 1,
                "initial_off_duration": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 100,
                "ramp_up_rate": 100,
                "ramp_down_rate": 100
            }
        },
        "market_price_params": {
            "4": {
                "intercept_a": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                "slope_b": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
            },
            "5": {
                "intercept_a": [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77],
                "slope_b": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
            }
        },
        "a": {
            "4": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
            "5": [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77]
        },
        "b": {
            "4": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1],
            "5": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
        },
        "long_term_contracts": {
            "g_c1": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_c2": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_g1": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            }
        },
        "Q_dev": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        },
        "P_dev": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        }
    }
    
    result = solve_generator_bidding_strategy(boundary_conditions)
    import json
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type3.json", "w") as f:
        json.dump(result, f, indent=4)