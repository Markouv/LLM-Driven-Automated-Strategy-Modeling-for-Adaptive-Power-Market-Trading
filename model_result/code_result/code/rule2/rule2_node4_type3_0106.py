import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于混合整数二次规划 (MIQP) 求解发电主体在日前市场的最优交易策略。
    """
    
    # ==========================================
    # 1. 数据预处理 (Data Preprocessing)
    # ==========================================
    
    # 提取基础参数
    T_set = boundary_conditions['time_periods']  # [1, 2, ..., 96]
    dt = boundary_conditions['time_step']        # 0.25
    node_ids = boundary_conditions['node_ids']   # ['4', '5']
    
    # 提取市场预测参数
    # alpha[n][t_idx], beta[n][t_idx]
    # 注意：输入列表长度为T，对应T_set的顺序
    market_forecast = boundary_conditions['market_forecast']
    
    # 提取机组信息
    unit_info = boundary_conditions['unit_info']
    unit_ids = list(unit_info.keys())
    
    # 构建辅助映射
    # 节点 -> 机组列表
    units_at_node = {n: [] for n in node_ids}
    for uid, u_data in unit_info.items():
        if u_data['node_location'] in units_at_node:
            units_at_node[u_data['node_location']].append(uid)
            
    # 时间索引映射 (t -> list index)
    t_to_idx = {t: i for i, t in enumerate(T_set)}
    
    # ==========================================
    # 2. 模型初始化 (Model Initialization)
    # ==========================================
    
    model = gp.Model("Generator_Strategic_Bidding")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出
    # 由于目标函数包含 -beta * q^2 (凹函数)，这是一个最大化问题，
    # Gurobi 可以直接处理 PSD (Positive Semi-Definite) 矩阵。
    # 如果出现非凸警告，可设置 NonConvex=2，但此处理论上是凸优化(MIQP)。
    
    # ==========================================
    # 3. 定义决策变量 (Variables)
    # ==========================================
    
    # u: 状态, y: 启动, z: 停机
    u = model.addVars(unit_ids, T_set, vtype=GRB.BINARY, name="u")
    y = model.addVars(unit_ids, T_set, vtype=GRB.BINARY, name="y")
    z = model.addVars(unit_ids, T_set, vtype=GRB.BINARY, name="z")
    
    # q: 总出力
    q = model.addVars(unit_ids, T_set, lb=0, name="q")
    
    # q_seg: 分段出力
    # 需要先构建分段索引
    seg_vars = {}
    for uid in unit_ids:
        segments = unit_info[uid]['cost_segments']
        num_segs = len(segments)
        for t in T_set:
            for k in range(num_segs):
                # k 从 0 开始索引，对应数学模型的 1..K
                seg_vars[(uid, t, k)] = model.addVar(lb=0, ub=segments[k]['capacity_limit'], name=f"q_seg_{uid}_{t}_{k}")

    # ==========================================
    # 4. 定义约束条件 (Constraints)
    # ==========================================
    
    for uid in unit_ids:
        u_params = unit_info[uid]
        
        # 初始状态参数
        u0 = u_params['initial_status']
        # 假设初始出力：如果开机则为最小经济出力，否则为0 (因为接口未提供q0)
        q0 = u_params['min_eco_output'] if u0 == 1 else 0.0
        
        # 最小启停时间参数
        MinOn = u_params['min_on_time']
        MinOff = u_params['min_off_time']
        InitOn = u_params['initial_on_time']
        InitOff = u_params['initial_off_time']
        
        # --- 处理初始时刻的最小启停限制 (Initial History) ---
        # 如果初始已开机，且时间不足 MinOn，则必须继续开机
        if u0 == 1:
            remain_on = max(0, MinOn - InitOn)
            for k in range(remain_on):
                if k < len(T_set):
                    t = T_set[k]
                    model.addConstr(u[uid, t] == 1, name=f"InitMinOn_{uid}_{t}")
                    # 在强制开机期间，不能有启动或停机动作(视具体逻辑，通常y=0, z=0)
                    model.addConstr(y[uid, t] == 0)
                    model.addConstr(z[uid, t] == 0)
        
        # 如果初始已停机，且时间不足 MinOff，则必须继续停机
        if u0 == 0:
            remain_off = max(0, MinOff - InitOff)
            for k in range(remain_off):
                if k < len(T_set):
                    t = T_set[k]
                    model.addConstr(u[uid, t] == 0, name=f"InitMinOff_{uid}_{t}")
                    model.addConstr(y[uid, t] == 0)
                    model.addConstr(z[uid, t] == 0)

        for i, t in enumerate(T_set):
            # 获取上一时刻的状态变量
            if i == 0:
                u_prev = u0
                q_prev = q0
            else:
                t_prev = T_set[i-1]
                u_prev = u[uid, t_prev]
                q_prev = q[uid, t_prev]
            
            # (2) 机组启停逻辑约束
            # u_{t} - u_{t-1} = y_{t} - z_{t}
            model.addConstr(u[uid, t] - u_prev == y[uid, t] - z[uid, t], name=f"Logic_State_{uid}_{t}")
            # y_{t} + z_{t} <= 1
            model.addConstr(y[uid, t] + z[uid, t] <= 1, name=f"Logic_Action_{uid}_{t}")
            
            # (3) 机组出力物理约束
            # 出力上下限: Q_min * u_t <= q_t <= Q_max * u_t
            model.addConstr(q[uid, t] >= u_params['min_eco_output'] * u[uid, t], name=f"MinOut_{uid}_{t}")
            model.addConstr(q[uid, t] <= u_params['max_output'] * u[uid, t], name=f"MaxOut_{uid}_{t}")
            
            # 爬坡约束
            # q_t - q_{t-1} <= R_up * u_{t-1} + Q_max * y_t
            model.addConstr(q[uid, t] - q_prev <= u_params['ramp_up_rate'] * u_prev + u_params['max_output'] * y[uid, t], 
                            name=f"RampUp_{uid}_{t}")
            # q_{t-1} - q_t <= R_down * u_t + Q_max * z_t
            model.addConstr(q_prev - q[uid, t] <= u_params['ramp_down_rate'] * u[uid, t] + u_params['max_output'] * z[uid, t], 
                            name=f"RampDown_{uid}_{t}")
            
            # (5) 成本分段计算约束
            # q_t = sum(q_seg)
            seg_sum = gp.quicksum(seg_vars[(uid, t, k)] for k in range(len(u_params['cost_segments'])))
            model.addConstr(q[uid, t] == seg_sum, name=f"SegSum_{uid}_{t}")
            
            # (4) 最小启停时间约束 (Rolling Window)
            # 仅当 t >= MinOn 时应用公式
            # 注意：Python索引处理。公式中 sum_{tau=t-Ton+1}^{t}
            # 对应 T_set 的索引范围 [i - MinOn + 1, i]
            
            # 最小开机时间
            if i >= MinOn - 1:
                # 窗口内的 u 之和 >= MinOn * y_t
                window_u = gp.quicksum(u[uid, T_set[j]] for j in range(i - MinOn + 1, i + 1))
                model.addConstr(window_u >= MinOn * y[uid, t], name=f"MinOnTime_{uid}_{t}")
            
            # 最小停机时间
            if i >= MinOff - 1:
                # 窗口内的 (1-u) 之和 >= MinOff * z_t
                # => sum(1) - sum(u) >= ... => MinOff - sum(u) >= MinOff * z_t
                window_u = gp.quicksum(u[uid, T_set[j]] for j in range(i - MinOff + 1, i + 1))
                model.addConstr(MinOff - window_u >= MinOff * z[uid, t], name=f"MinOffTime_{uid}_{t}")

    # ==========================================
    # 5. 定义目标函数 (Objective Function)
    # ==========================================
    
    total_profit_expr = 0
    
    for i, t in enumerate(T_set):
        # --- 收入部分 (Revenue & Settlement) ---
        # 按节点累加
        for nid in node_ids:
            # 获取该节点该时刻的市场参数
            alpha = market_forecast[nid]['alpha'][i]
            beta = market_forecast[nid]['beta'][i]
            
            # 该节点下的自身机组集合
            node_units = units_at_node[nid]
            if not node_units:
                continue
            
            # 计算 Q_{n,t}^{total}
            Q_total_expr = gp.quicksum(q[uid, t] for uid in node_units)
            
            # 计算 sum(q - Q_LT) 和 sum(P_LT * Q_LT)
            net_volume_expr = 0
            contract_revenue_fixed = 0
            
            for uid in node_units:
                P_LT = unit_info[uid]['contract_price'][i]
                Q_LT = unit_info[uid]['contract_quantity'][i]
                
                net_volume_expr += (q[uid, t] - Q_LT)
                contract_revenue_fixed += P_LT * Q_LT
            
            # 节点 t 时刻的收入项:
            # (alpha - beta * Q_total) * net_volume + contract_fixed
            # 展开: alpha * net_volume - beta * Q_total * net_volume + contract_fixed
            # 注意：Q_total * net_volume 是二次项
            
            node_revenue = (alpha - beta * Q_total_expr) * net_volume_expr + contract_revenue_fixed
            total_profit_expr += node_revenue * dt
            
        # --- 成本部分 (Cost) ---
        # 按机组累加
        for uid in unit_ids:
            u_params = unit_info[uid]
            
            # 变动成本: sum(C_seg * q_seg)
            var_cost = gp.quicksum(
                u_params['cost_segments'][k]['marginal_cost'] * seg_vars[(uid, t, k)]
                for k in range(len(u_params['cost_segments']))
            )
            
            # 空载成本
            nl_cost = u_params['no_load_cost'] * u[uid, t]
            
            # 启动成本
            su_cost = u_params['startup_cost'] * y[uid, t]
            
            # 总成本扣减
            total_profit_expr -= ((var_cost + nl_cost) * dt + su_cost)

    model.setObjective(total_profit_expr, GRB.MAXIMIZE)
    
    # ==========================================
    # 6. 求解 (Solve)
    # ==========================================
    
    model.optimize()
    
    # ==========================================
    # 7. 结果封装 (Result Extraction)
    # ==========================================
    
    results = {
        "total_profit": 0.0,
        "unit_schedules": {},
        "market_outcomes": {}
    }
    
    if model.status == GRB.OPTIMAL:
        results["total_profit"] = model.ObjVal
        
        # 提取机组计划
        for uid in unit_ids:
            u_vals = []
            y_vals = []
            z_vals = []
            q_vals = []
            seg_vals = [] # List[List[float]]
            
            num_segs = len(unit_info[uid]['cost_segments'])
            
            for t in T_set:
                # 0-1变量取整
                u_vals.append(int(round(u[uid, t].X)))
                y_vals.append(int(round(y[uid, t].X)))
                z_vals.append(int(round(z[uid, t].X)))
                q_vals.append(q[uid, t].X)
                
                # 分段出力
                t_seg = []
                for k in range(num_segs):
                    t_seg.append(seg_vars[(uid, t, k)].X)
                seg_vals.append(t_seg)
            
            results["unit_schedules"][uid] = {
                "status": u_vals,
                "startup_action": y_vals,
                "shutdown_action": z_vals,
                "power_output": q_vals,
                "segment_power_output": seg_vals
            }
            
        # 提取市场出清结果 (中间变量计算)
        for nid in node_ids:
            clearing_prices = []
            total_gens = []
            
            node_units = units_at_node[nid]
            
            for i, t in enumerate(T_set):
                # 计算该节点总出力
                q_sum = 0.0
                for uid in node_units:
                    q_sum += q[uid, t].X
                
                # 计算预测价格
                alpha = market_forecast[nid]['alpha'][i]
                beta = market_forecast[nid]['beta'][i]
                price = alpha - beta * q_sum
                
                total_gens.append(q_sum)
                clearing_prices.append(price)
                
            results["market_outcomes"][nid] = {
                "clearing_price": clearing_prices,
                "total_self_generation": total_gens
            }
            
    else:
        # 如果无解或不可行，返回空或错误信息，这里简单处理为打印状态
        print(f"Optimization ended with status {model.status}")
        results["total_profit"] = -1.0 # 指示错误
        
    return results

if __name__ == "__main__":
    boundary_conditions = {
        "time_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96],
        "time_step": 0.25,
        "node_ids": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "node_unit_mapping": {
            "4": ["g_c1", "g_c2"],
            "5": ["g_g1"]
        },
        "unit_info": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node_location": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 150, "marginal_cost": 280},
                    {"segment_id": 1, "capacity_limit": 16.67, "marginal_cost": 300},
                    {"segment_id": 2, "capacity_limit": 16.67, "marginal_cost": 320},
                    {"segment_id": 3, "capacity_limit": 16.67, "marginal_cost": 340},
                    {"segment_id": 4, "capacity_limit": 16.67, "marginal_cost": 360},
                    {"segment_id": 5, "capacity_limit": 16.67, "marginal_cost": 380},
                    {"segment_id": 6, "capacity_limit": 16.67, "marginal_cost": 400},
                    {"segment_id": 7, "capacity_limit": 16.67, "marginal_cost": 420},
                    {"segment_id": 8, "capacity_limit": 16.67, "marginal_cost": 440},
                    {"segment_id": 9, "capacity_limit": 16.67, "marginal_cost": 460}
                ],
                "no_load_cost": 80,
                "startup_cost": 450000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 300,
                "ramp_up_rate": 70,
                "ramp_down_rate": 70,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node_location": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 300, "marginal_cost": 230},
                    {"segment_id": 1, "capacity_limit": 33.33, "marginal_cost": 250},
                    {"segment_id": 2, "capacity_limit": 33.33, "marginal_cost": 270},
                    {"segment_id": 3, "capacity_limit": 33.33, "marginal_cost": 290},
                    {"segment_id": 4, "capacity_limit": 33.33, "marginal_cost": 310},
                    {"segment_id": 5, "capacity_limit": 33.33, "marginal_cost": 330},
                    {"segment_id": 6, "capacity_limit": 33.33, "marginal_cost": 350},
                    {"segment_id": 7, "capacity_limit": 33.33, "marginal_cost": 370},
                    {"segment_id": 8, "capacity_limit": 33.33, "marginal_cost": 390},
                    {"segment_id": 9, "capacity_limit": 33.33, "marginal_cost": 410}
                ],
                "no_load_cost": 100,
                "startup_cost": 600000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 600,
                "ramp_up_rate": 50,
                "ramp_down_rate": 50,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node_location": "5",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 50, "marginal_cost": 550},
                    {"segment_id": 1, "capacity_limit": 5.56, "marginal_cost": 570},
                    {"segment_id": 2, "capacity_limit": 5.56, "marginal_cost": 590},
                    {"segment_id": 3, "capacity_limit": 5.56, "marginal_cost": 610},
                    {"segment_id": 4, "capacity_limit": 5.56, "marginal_cost": 630},
                    {"segment_id": 5, "capacity_limit": 5.56, "marginal_cost": 650},
                    {"segment_id": 6, "capacity_limit": 5.56, "marginal_cost": 670},
                    {"segment_id": 7, "capacity_limit": 5.56, "marginal_cost": 690},
                    {"segment_id": 8, "capacity_limit": 5.56, "marginal_cost": 710},
                    {"segment_id": 9, "capacity_limit": 5.56, "marginal_cost": 730}
                ],
                "no_load_cost": 50,
                "startup_cost": 50000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "min_eco_output": 0,
                "max_output": 100,
                "ramp_up_rate": 100,
                "ramp_down_rate": 100,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            }
        },
        "market_forecast": {
            "4": {
                "alpha": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                "beta": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
            },
            "5": {
                "alpha": [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77],
                "beta": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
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