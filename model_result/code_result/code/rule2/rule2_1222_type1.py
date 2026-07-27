import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于数学模型求解发电机组日前报价策略优化问题。
    """
    # ==========================================
    # 1. 数据解包 (Data Unpacking)
    # ==========================================
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    unit_ids = boundary_conditions['unit_ids']
    node_ids = boundary_conditions['node_ids']
    da_lmp_forecast = boundary_conditions['da_lmp_forecast']
    unit_params = boundary_conditions['unit_params']

    # 创建模型
    model = gp.Model("Generator_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解器日志输出，保持接口整洁

    # ==========================================
    # 2. 预计算参数 (Pre-calculation)
    # ==========================================
    # 计算 phi_{g,t,n}：成本可中标指示参数
    # phi[g][t][n] = 1 if LMP >= Cost else 0
    phi = {}
    for g in unit_ids:
        u_p = unit_params[g]
        node = u_p['node']
        segments = u_p['segments']
        phi[g] = []
        for t in range(T):
            lmp = da_lmp_forecast[node][t]
            phi_t = []
            for seg in segments:
                cost = seg['cost']
                if lmp >= cost:
                    phi_t.append(1)
                else:
                    phi_t.append(0)
            phi[g].append(phi_t)

    # ==========================================
    # 3. 定义变量 (Variables)
    # ==========================================
    # 字典存储变量，键格式为 (unit_id, t) 或 (unit_id, t, n)
    u = {}      # 开机状态
    y = {}      # 启动指示
    z = {}      # 停机指示
    q = {}      # 总出力
    q_seg = {}  # 分段出力
    q_bid = {}  # 日前分段报价电量
    # P_bid (报价价格) 是参数 C_seg，不需要作为决策变量，但在结果中需要输出
    # Q_clear (清算电量) 由 q * dt 计算，不需要作为决策变量

    for g in unit_ids:
        num_segments = len(unit_params[g]['segments'])
        for t in range(T):
            # 0/1 变量
            u[g, t] = model.addVar(vtype=GRB.BINARY, name=f"u_{g}_{t}")
            y[g, t] = model.addVar(vtype=GRB.BINARY, name=f"y_{g}_{t}")
            z[g, t] = model.addVar(vtype=GRB.BINARY, name=f"z_{g}_{t}")
            
            # 连续变量
            q[g, t] = model.addVar(lb=0, name=f"q_{g}_{t}")
            
            for n in range(num_segments):
                q_seg[g, t, n] = model.addVar(lb=0, name=f"q_seg_{g}_{t}_{n}")
                q_bid[g, t, n] = model.addVar(lb=0, name=f"q_bid_{g}_{t}_{n}")

    # ==========================================
    # 4. 定义约束 (Constraints)
    # ==========================================
    
    for g in unit_ids:
        p = unit_params[g]
        segments = p['segments']
        num_segments = len(segments)
        
        # 初始状态参数
        u_init = p['initial_status']
        # 由于模型中未明确给出 q_{g,0} (初始出力)，为保证爬坡约束可行性，
        # 这里假设初始出力为 0 (若关机) 或 最小技术出力 (若开机)。
        # 这是一个常见的工程假设，若有具体数据可替换。
        q_init = u_init * p['p_min'] 

        for t in range(T):
            # --- 机组运行逻辑约束 ---
            
            # 1. 启停状态关系: u_{t} - u_{t-1} = y_{t} - z_{t}
            if t == 0:
                model.addConstr(u[g, t] - u_init == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            else:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            
            # 2. 启停互斥: y_{t} + z_{t} <= 1
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

            # --- 机组物理与动态约束 ---
            
            # 3. 出力上下限: P_min * u <= q <= P_max * u
            model.addConstr(q[g, t] >= p['p_min'] * u[g, t], name=f"min_pow_{g}_{t}")
            model.addConstr(q[g, t] <= p['p_max'] * u[g, t], name=f"max_pow_{g}_{t}")
            
            # 4. 爬坡/下坡
            # q_{t} - q_{t-1} <= R_up * u_{t-1} + P_max * y_{t}
            # q_{t-1} - q_{t} <= R_down * u_{t} + P_max * z_{t}
            if t == 0:
                prev_q = q_init
                prev_u = u_init
            else:
                prev_q = q[g, t-1]
                prev_u = u[g, t-1]
            
            model.addConstr(q[g, t] - prev_q <= p['ramp_up'] * prev_u + p['p_max'] * y[g, t], name=f"ramp_up_{g}_{t}")
            model.addConstr(prev_q - q[g, t] <= p['ramp_down'] * u[g, t] + p['p_max'] * z[g, t], name=f"ramp_down_{g}_{t}")

            # 5. 最小开机时间
            # sum(u_tau) >= T_on_min * y_t
            # 注意：需要处理 t < T_on_min 的情况，以及利用历史状态
            T_on_min = p['min_on_time']
            if t >= T_on_min - 1: # Python index, t=0 is math t=1
                # 对应数学公式: sum_{tau=t-T_on_min+1}^{t} u_{tau}
                # Python range end is exclusive, so t+1
                # Start index: t - T_on_min + 1
                expr = gp.LinExpr()
                for tau in range(t - T_on_min + 1, t + 1):
                    expr += u[g, tau]
                model.addConstr(expr >= T_on_min * y[g, t], name=f"min_on_{g}_{t}")
            else:
                # 对于初始时段，如果历史运行时间不足，需要强制运行 (这里简化处理，假设历史满足或仅约束当前窗口)
                # 严格按照数学模型公式，当 t < T_on_min 时该约束不适用(公式中有 t >= T_on_min 条件)
                # 但为了物理可行性，通常需要考虑初始状态的剩余最小开机时间。
                # 根据题目要求“基于数学模型”，我们严格实现公式中的条件 t >= T_on_min。
                # 对于 t < T_on_min 的部分，我们通过边界条件隐式约束（如果需要）。
                # 补充：为了防止求解器在 t < T_on_min 时随意启停，我们添加对历史状态的考虑
                # 如果 t < T_on_min，求和下标可能小于0。
                # 定义 u[g, tau] = u_init for tau < 0
                expr = gp.LinExpr()
                start_idx = t - T_on_min + 1
                for tau in range(start_idx, t + 1):
                    if tau < 0:
                        expr += u_init
                    else:
                        expr += u[g, tau]
                model.addConstr(expr >= T_on_min * y[g, t], name=f"min_on_init_{g}_{t}")

            # 6. 最小停机时间
            # sum(1 - u_tau) >= T_off_min * z_t
            T_off_min = p['min_off_time']
            expr_off = gp.LinExpr()
            start_idx_off = t - T_off_min + 1
            for tau in range(start_idx_off, t + 1):
                if tau < 0:
                    expr_off += (1 - u_init)
                else:
                    expr_off += (1 - u[g, tau])
            model.addConstr(expr_off >= T_off_min * z[g, t], name=f"min_off_{g}_{t}")

            # --- 出力分段与上限 ---
            
            # 7. 总出力与分段出力一致: q_t = sum(q_seg)
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")
            
            # 8. 分段物理上限: 0 <= q_seg <= Q_seg_max * u
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= segments[n]['capacity'] * u[g, t], name=f"seg_cap_{g}_{t}_{n}")

            # --- 日前报价与报量一致性 ---
            
            # 9. 报量与可用容量一致: 0 <= Q_bid <= Q_seg_max * u
            for n in range(num_segments):
                model.addConstr(q_bid[g, t, n] <= segments[n]['capacity'] * u[g, t], name=f"bid_cap_{g}_{t}_{n}")
            
            # 10. 总报量等于最大出力: sum(Q_bid) = P_max * u
            model.addConstr(gp.quicksum(q_bid[g, t, n] for n in range(num_segments)) == p['p_max'] * u[g, t], name=f"bid_sum_{g}_{t}")
            
            # 11. 报价为成本基准 (P_bid = C_seg) - 这是一个赋值，体现在目标函数和结果中，无需约束变量
            
            # --- 价格接受者清算映射 ---
            
            # 12. 分段可中标性
            for n in range(num_segments):
                # q_seg <= Q_bid
                model.addConstr(q_seg[g, t, n] <= q_bid[g, t, n], name=f"clear_bid_lim_{g}_{t}_{n}")
                # q_seg <= phi * Q_seg_max
                # phi[g][t][n] 是 0 或 1
                phi_val = phi[g][t][n]
                model.addConstr(q_seg[g, t, n] <= phi_val * segments[n]['capacity'], name=f"clear_phi_lim_{g}_{t}_{n}")

    # ==========================================
    # 5. 目标函数 (Objective Function)
    # ==========================================
    # Max Pi_total = Pi_LT + Pi_DA - C_total
    
    obj_expr = gp.LinExpr()
    
    for g in unit_ids:
        p = unit_params[g]
        node = p['node']
        segments = p['segments']
        contract_P = p['contract_price']
        contract_Q = p['contract_quantity']
        
        for t in range(T):
            lmp = da_lmp_forecast[node][t]
            
            # 1. 中长期合约收益 (Pi_LT)
            # (P_LT - L_DA) * Q_LT
            term_lt = (contract_P[t] - lmp) * contract_Q[t]
            obj_expr += term_lt
            
            # 2. 日前全额结算收益 (Pi_DA)
            # L_DA * q_t * dt
            term_da = lmp * q[g, t] * dt
            obj_expr += term_da
            
            # 3. 总发电成本 (C_total)
            # 分段成本: sum(C_seg * q_seg) * dt
            term_seg_cost = gp.quicksum(segments[n]['cost'] * q_seg[g, t, n] for n in range(len(segments))) * dt
            # 空载成本: C_nl * u * dt
            term_nl_cost = p['cost_no_load'] * u[g, t] * dt
            # 启动成本: C_su * y
            term_su_cost = p['cost_startup'] * y[g, t]
            
            obj_expr -= (term_seg_cost + term_nl_cost + term_su_cost)

    model.setObjective(obj_expr, GRB.MAXIMIZE)

    # ==========================================
    # 6. 求解 (Solve)
    # ==========================================
    model.optimize()

    # ==========================================
    # 7. 结果打包 (Result Packaging)
    # ==========================================
    results = {
        'objective_value': 0.0,
        'unit_results': {}
    }

    if model.status == GRB.OPTIMAL:
        results['objective_value'] = model.objVal
        
        for g in unit_ids:
            p = unit_params[g]
            segments = p['segments']
            num_segments = len(segments)
            node = p['node']
            
            u_res = []
            y_res = []
            z_res = []
            q_res = []
            q_seg_res = []
            da_bid_q_res = []
            da_bid_p_res = []
            da_clear_q_res = []
            da_clear_p_res = []
            
            for t in range(T):
                # 提取变量值
                u_val = int(round(u[g, t].X))
                y_val = int(round(y[g, t].X))
                z_val = int(round(z[g, t].X))
                q_val = q[g, t].X
                
                u_res.append(u_val)
                y_res.append(y_val)
                z_res.append(z_val)
                q_res.append(q_val)
                
                # 分段数据
                seg_pow_t = []
                bid_q_t = []
                bid_p_t = []
                
                for n in range(num_segments):
                    seg_pow_t.append(q_seg[g, t, n].X)
                    bid_q_t.append(q_bid[g, t, n].X)
                    bid_p_t.append(segments[n]['cost']) # 报价价格 = 成本
                
                q_seg_res.append(seg_pow_t)
                da_bid_q_res.append(bid_q_t)
                da_bid_p_res.append(bid_p_t)
                
                # 清算数据
                # Q_clear = q * dt
                da_clear_q_res.append(q_val * dt)
                # P_clear = LMP
                da_clear_p_res.append(da_lmp_forecast[node][t])
            
            results['unit_results'][g] = {
                'is_on': u_res,
                'is_startup': y_res,
                'is_shutdown': z_res,
                'power_output': q_res,
                'segment_power_output': q_seg_res,
                'da_bid_quantity': da_bid_q_res,
                'da_bid_price': da_bid_p_res,
                'da_cleared_quantity': da_clear_q_res,
                'da_cleared_price': da_clear_p_res
            }
    else:
        print(f"Optimization ended with status {model.status}")
        # 如果未找到最优解，返回空结构或部分结果，视具体需求而定
        # 这里保持结构但数据为空或默认值
        pass

    return results

if __name__ == "__main__":
    boundary_conditions = {
        "T": 96,
        "dt": 0.25,
        "node_ids": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "unit_params": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node": "4",
                "num_segments": 10,
                "segments": [
                    {"capacity": 150, "cost": 280},
                    {"capacity": 16.67, "cost": 300},
                    {"capacity": 16.67, "cost": 320},
                    {"capacity": 16.67, "cost": 340},
                    {"capacity": 16.67, "cost": 360},
                    {"capacity": 16.67, "cost": 380},
                    {"capacity": 16.67, "cost": 400},
                    {"capacity": 16.67, "cost": 420},
                    {"capacity": 16.67, "cost": 440},
                    {"capacity": 16.67, "cost": 460}
                ],
                "cost_no_load": 80,
                "cost_startup": 450000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "p_min": 0,
                "p_max": 300,
                "ramp_up": 70,
                "ramp_down": 70,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node": "4",
                "num_segments": 10,
                "segments": [
                    {"capacity": 300, "cost": 230},
                    {"capacity": 33.33, "cost": 250},
                    {"capacity": 33.33, "cost": 270},
                    {"capacity": 33.33, "cost": 290},
                    {"capacity": 33.33, "cost": 310},
                    {"capacity": 33.33, "cost": 330},
                    {"capacity": 33.33, "cost": 350},
                    {"capacity": 33.33, "cost": 370},
                    {"capacity": 33.33, "cost": 390},
                    {"capacity": 33.33, "cost": 410}
                ],
                "cost_no_load": 100,
                "cost_startup": 600000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "p_min": 0,
                "p_max": 600,
                "ramp_up": 50,
                "ramp_down": 50,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node": "5",
                "num_segments": 10,
                "segments": [
                    {"capacity": 50, "cost": 550},
                    {"capacity": 5.56, "cost": 570},
                    {"capacity": 5.56, "cost": 590},
                    {"capacity": 5.56, "cost": 610},
                    {"capacity": 5.56, "cost": 630},
                    {"capacity": 5.56, "cost": 650},
                    {"capacity": 5.56, "cost": 670},
                    {"capacity": 5.56, "cost": 690},
                    {"capacity": 5.56, "cost": 710},
                    {"capacity": 5.56, "cost": 730}
                ],
                "cost_no_load": 50,
                "cost_startup": 50000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "p_min": 0,
                "p_max": 100,
                "ramp_up": 100,
                "ramp_down": 100,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            }
        },
        "da_lmp_forecast": {
            "4" : [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
            "5" : [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77]
        },
        "Q_LT": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        },
        "P_LT": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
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
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type1.json", "w") as f:
        json.dump(result, f, indent=4)