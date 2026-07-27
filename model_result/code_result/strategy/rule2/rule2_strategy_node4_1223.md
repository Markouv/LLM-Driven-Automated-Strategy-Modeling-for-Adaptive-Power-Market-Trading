```json
{
    "input_structure": {
        "T": {
            "type": "int",
            "desc": "日前市场的时间点总数 (96)",
            "is_nested": false
        },
        "dt": {
            "type": "float",
            "desc": "每个时段的持续时间 (0.25小时)",
            "is_nested": false
        },
        "unit_ids": {
            "type": "list[str]",
            "desc": "发电机组集合 G (例如: ['g_coal_300', ...])",
            "is_nested": false
        },
        "node_ids": {
            "type": "list[str]",
            "desc": "电网节点集合 J (例如: ['1', '2', ...])",
            "is_nested": false
        },
        "node_unit_mapping": {
            "type": "dict[str, list[str]]",
            "desc": "节点与机组的映射关系 G_j, key为节点ID, value为该节点的机组ID列表",
            "is_nested": false
        },
        "unit_characteristics": {
            "type": "dict[str, dict]",
            "desc": "机组物理特性与成本参数, key为机组ID",
            "is_nested": true,
            "nested_structure": {
                "no_load_cost": {
                    "type": "float",
                    "desc": "空载成本 C_g^nl (元/h)",
                    "is_nested": false
                },
                "startup_cost": {
                    "type": "float",
                    "desc": "启动成本 C_g^su (元/次)",
                    "is_nested": false
                },
                "min_eco_output": {
                    "type": "float",
                    "desc": "经济出力下限 Q_g^eco,min (MW)",
                    "is_nested": false
                },
                "max_output": {
                    "type": "float",
                    "desc": "最大技术出力 Q_g^max (MW)",
                    "is_nested": false
                },
                "ramp_up_rate": {
                    "type": "float",
                    "desc": "向上爬坡速率 R_g^up (MW/15min)",
                    "is_nested": false
                },
                "ramp_down_rate": {
                    "type": "float",
                    "desc": "向下爬坡速率 R_g^down (MW/15min)",
                    "is_nested": false
                },
                "min_on_time": {
                    "type": "int",
                    "desc": "最小连续开机时间 T_g^on,min (时段数)",
                    "is_nested": false
                },
                "min_off_time": {
                    "type": "int",
                    "desc": "最小连续停机时间 T_g^off,min (时段数)",
                    "is_nested": false
                },
                "initial_status": {
                    "type": "int",
                    "desc": "初始运行状态 U_{g,0} (1开, 0停)",
                    "is_nested": false
                },
                "initial_on_duration": {
                    "type": "int",
                    "desc": "初始已连续开机时间 T_{g,0}^on (时段数)",
                    "is_nested": false
                },
                "initial_off_duration": {
                    "type": "int",
                    "desc": "初始已连续停机时间 T_{g,0}^off (时段数)",
                    "is_nested": false
                },
                "cost_segments": {
                    "type": "list[dict]",
                    "desc": "机组分段成本信息",
                    "is_nested": true,
                    "nested_structure": {
                        "segment_id": {
                            "type": "int",
                            "desc": "分段编号 n",
                            "is_nested": false
                        },
                        "marginal_cost": {
                            "type": "float",
                            "desc": "分段边际成本 C_{g,n}^seg (元/MWh)",
                            "is_nested": false
                        },
                        "segment_capacity": {
                            "type": "float",
                            "desc": "分段容量上限 Q_{g,n}^seg,max (MW)",
                            "is_nested": false
                        }
                    }
                }
            }
        },
        "long_term_contracts": {
            "type": "dict[str, dict]",
            "desc": "中长期合约信息, key为机组ID",
            "is_nested": true,
            "nested_structure": {
                "price": {
                    "type": "list[float]",
                    "desc": "合约价格序列 P_{g,t}^LT (长度为T)",
                    "is_nested": false
                },
                "quantity": {
                    "type": "list[float]",
                    "desc": "合约电量序列 Q_{g,t}^LT (长度为T)",
                    "is_nested": false
                }
            }
        },
        "market_price_params": {
            "type": "dict[str, dict]",
            "desc": "节点价格-出力关系参数 (古诺模型), key为节点ID",
            "is_nested": true,
            "nested_structure": {
                "intercept_a": {
                    "type": "list[float]",
                    "desc": "价格截距参数 a_{j,t} (长度为T)",
                    "is_nested": false
                },
                "slope_b": {
                    "type": "list[float]",
                    "desc": "价格斜率参数 b_{j,t} (长度为T, >0)",
                    "is_nested": false
                }
            }
        }
    },
    "output_structure": {
        "total_profit": {
            "type": "float",
            "desc": "最大化的总利润目标函数值 Pi_total",
            "is_nested": false
        },
        "unit_decisions": {
            "type": "dict[str, dict]",
            "desc": "机组优化决策结果, key为机组ID",
            "is_nested": true,
            "nested_structure": {
                "status_u": {
                    "type": "list[int]",
                    "desc": "运行状态 u_{g,t} (0/1序列)",
                    "is_nested": false
                },
                "startup_y": {
                    "type": "list[int]",
                    "desc": "启动动作 y_{g,t} (0/1序列)",
                    "is_nested": false
                },
                "shutdown_z": {
                    "type": "list[int]",
                    "desc": "停机动作 z_{g,t} (0/1序列)",
                    "is_nested": false
                },
                "power_output_q": {
                    "type": "list[float]",
                    "desc": "计划总出力 q_{g,t} (MW序列)",
                    "is_nested": false
                },
                "segment_power_q_n": {
                    "type": "list[list[float]]",
                    "desc": "分段出力详情 q_{g,t,n} (外层为时间t, 内层为分段n)",
                    "is_nested": false
                }
            }
        },
        "market_outcomes": {
            "type": "dict[str, dict]",
            "desc": "内生化的市场出清结果, key为节点ID",
            "is_nested": true,
            "nested_structure": {
                "node_total_output": {
                    "type": "list[float]",
                    "desc": "节点总出力 q_{j,t}^total (MW序列)",
                    "is_nested": false
                },
                "cleared_price_DA": {
                    "type": "list[float]",
                    "desc": "日前出清价格 P_{j,t}^DA,clear (元/MWh序列)",
                    "is_nested": false
                }
            }
        }
    }
}
```
```python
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
```

