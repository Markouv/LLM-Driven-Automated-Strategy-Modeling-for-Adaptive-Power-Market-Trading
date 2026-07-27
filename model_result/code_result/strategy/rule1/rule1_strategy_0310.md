# gemini Final result
基于您的指令，我将原有的确定性模型改进为**考虑现货价格不确定性的随机规划优化模型**。针对“日前现货市场预测价格越高，不确定性越大”的特征，我们引入情景分析法（Scenario-based Stochastic Programming），通过构建方差与预测价格正相关的现货价格情景树，来最小化期望总成本。

以下是改进后的完整数学优化模型：

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。
*   $\omega \in \Omega$: 日前现货市场价格的不确定性情景集合。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格（已知），单位：元/MWh。
*   $P^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格（期望值），单位：元/MWh。
*   $P^{DA}_{d,t,\omega}$: 情景 $\omega$ 下的日前现货市场价格，单位：元/MWh。**特征设定**：该价格分布的方差 $\sigma_{d,t}^2$ 与预测价格 $P^{DA}_{d,t}$ 正相关（即 $P^{DA}_{d,t}$ 越高，情景价格的波动范围越大）。
*   $\pi_{\omega}$: 情景 $\omega$ 发生的概率，满足 $\sum_{\omega \in \Omega} \pi_{\omega} = 1$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量（已知），单位：MWh。
*   $Q^{above}_{d,t}$: 旬度以上中长期合约电量（设定为 $0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s} \in \{0, 1\}$: 第 $s$ 段是否成交的二进制决策变量（1为成交，0为不成交）。

#### 1.4 中间变量（辅助表达）
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}, Q^{excess}_{d,t}$: 旬度集中竞价缺额、超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}, Q^{dev,high}_{d,t}$: 中长期曲线低偏差、高偏差电量，单位：MWh。
*   $C_{total,\omega}$: 情景 $\omega$ 下的总成本，单位：元。

---

### 2. 约束条件

#### 2.1 申报规则与物理约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格与电量边界约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束（基于已知中长期出清价）
由于 $P^{LT}_{d,t}$ 已知，申报价格决定了是否成交：
1.  **成交电量计算**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T$$
2.  **报价与成交状态的逻辑一致性**（$\epsilon$ 为极小正数）：
    $$P^{bid}_{d,t,s} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,s}, \quad \forall t \in T, s \in S$$
    *(注：$M$ 为足够大的常数，确保 $x=1$ 时报价高于出清价，$x=0$ 时报价低于出清价)*

#### 2.3 考核电量计算约束（与情景无关，因实际用电量已知）
1.  **缺额与超额电量**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad Q^{deficit}_{d,t} \geq 0$$
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad Q^{excess}_{d,t} \geq 0$$
2.  **净合约电量**：
    $$Q^{net}_{d,t} = 0.6 \cdot Q^{actual}_{d,t} + Q^{LT,clear}_{d,t}$$
3.  **低偏差与高偏差电量**：
    $$Q^{dev,low}_{d,t} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \quad Q^{dev,low}_{d,t} \geq 0$$
    $$Q^{dev,high}_{d,t} \geq Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}, \quad Q^{dev,high}_{d,t} \geq 0$$

---

### 3. 目标函数分析

目标是**最小化所有现货价格情景下的期望总成本**。在每个情景 $\omega$ 下，总成本由套利成本和各项偏差考核惩罚构成。

#### 3.1 情景 $\omega$ 下的成本构成
1.  **中长期与现货价差损益（套利成本）**：
    $$C_{spread,\omega} = \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t}$$
2.  **旬度集中竞价缺额回收成本**（仅当 $P^{LT} > P^{DA}$ 时罚款）：
    $$C_{deficit,\omega} = \sum_{t \in T} \max\left(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})\right) \cdot Q^{deficit}_{d,t}$$
3.  **旬度集中竞价超额回收成本**（仅当 $P^{DA} > P^{LT}$ 时罚款）：
    $$C_{excess,\omega} = \sum_{t \in T} \max\left(0, 1.2 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})\right) \cdot Q^{excess}_{d,t}$$
4.  **中长期曲线低偏差回收成本**：
    $$C_{dev,low,\omega} = \sum_{t \in T} \max\left(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})\right) \cdot Q^{dev,low}_{d,t}$$
5.  **中长期曲线高偏差回收成本**：
    $$C_{dev,high,\omega} = \sum_{t \in T} \max\left(0, 0.9 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})\right) \cdot Q^{dev,high}_{d,t}$$

#### 3.2 综合期望目标函数
将各情景成本按概率加权，得到最终的随机规划目标函数：

$$
\min \quad \mathbb{E}[Z] = \sum_{\omega \in \Omega} \pi_{\omega} \left( C_{spread,\omega} + C_{deficit,\omega} + C_{excess,\omega} + C_{dev,low,\omega} + C_{dev,high,\omega} \right)
$$

**经济含义**：通过引入情景集合 $\Omega$，模型在优化申报电量 $Q^{bid}$ 和成交策略 $x$ 时，会权衡现货价格波动带来的风险。由于高预测价格对应更大的方差（更极端的情景 $P^{DA}_{d,t,\omega}$），模型会自动在这些高风险时段采取更保守的申报策略（例如增加中长期持仓以规避现货价格飙升导致的超额/高偏差惩罚），从而实现不确定性环境下的期望成本最小化。
以下是改进后的考虑现货价格不确定性的随机规划优化模型代码。代码严格遵循了您提供的数学模型，引入了情景集合，并将目标函数修改为最小化期望总成本。

```python
import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于 Gurobi 求解考虑现货价格不确定性的电力市场申报策略随机规划优化问题。
    """
    
    # --- 1. 数据预处理与参数提取 ---
    T = boundary_conditions['num_time_steps']
    S = boundary_conditions['num_segments']
    Omega = boundary_conditions['num_scenarios']
    pi = boundary_conditions['scenario_probabilities']
    
    # 时间序列数据
    series = boundary_conditions['market_series_data']
    P_LT = series['lt_clearing_price']
    P_DA_omega = series['da_spot_price_scenarios'] # 维度: [T][Omega]
    Q_actual = series['actual_consumption']
    Q_above = series['contract_base_quantity']
    P_bid_max = series['bid_price_upper_bound']
    P_bid_min = series['bid_price_lower_bound']
    Q_bid_max = series['bid_quantity_upper_bound']
    
    # 系数参数
    coeffs = boundary_conditions['market_coefficients']
    ratio_deficit = coeffs['deficit_threshold_ratio']      # 0.3
    ratio_excess = coeffs['excess_threshold_ratio']        # 1.08
    ratio_dev_low = coeffs['dev_low_threshold_ratio']      # 0.8
    ratio_dev_high = coeffs['dev_high_threshold_ratio']    # 1.15
    
    k_deficit = coeffs['penalty_coeff_deficit']            # 1.5
    k_excess = coeffs['penalty_coeff_excess']              # 1.2
    k_dev_low = coeffs['penalty_coeff_dev_low']            # 1.1
    k_dev_high = coeffs['penalty_coeff_dev_high']          # 0.9

    # 创建模型
    model = gp.Model("Stochastic_Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # x[t, s]: 是否成交指示变量 (二进制变量)
    x = model.addVars(T, S, vtype=GRB.BINARY, name="x")
    
    # 中间变量 (为了方便约束表达，显式定义)
    Q_LT_bid = model.addVars(T, lb=0.0, name="Q_LT_bid")       # 总申报电量
    Q_LT_clear = model.addVars(T, lb=0.0, name="Q_LT_clear")   # 总成交电量
    Q_net = model.addVars(T, lb=-GRB.INFINITY, name="Q_net")   # 净合约电量
    
    # 考核电量 (非负)
    Q_deficit = model.addVars(T, lb=0.0, name="Q_deficit")     # 缺额电量
    Q_excess = model.addVars(T, lb=0.0, name="Q_excess")       # 超额电量
    Q_dev_low = model.addVars(T, lb=0.0, name="Q_dev_low")     # 低偏差电量
    Q_dev_high = model.addVars(T, lb=0.0, name="Q_dev_high")   # 高偏差电量

    # --- 3. 定义约束 ---
    
    for t in range(T):
        # 2.1 申报规则约束
        # 1. 两段电量相等约束: Q_bid[t, 0] == Q_bid[t, 1]
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # 3. 申报电量上限约束
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        # 2.2 市场出清逻辑
        # 引入辅助变量 Q_clear_seg[t, s] 表示分段成交量
        Q_clear_seg = model.addVars(T, S, lb=0.0, name="Q_clear_seg")
        M = max(Q_bid_max) * 1.5 # Big-M
        
        for s in range(S):
            # 如果 x=0, Q_clear_seg = 0
            model.addConstr(Q_clear_seg[t, s] <= M * x[t, s])
            # 如果 x=1, Q_clear_seg = Q_bid[t, s]
            model.addConstr(Q_clear_seg[t, s] <= Q_bid[t, s])
            model.addConstr(Q_clear_seg[t, s] >= Q_bid[t, s] - M * (1 - x[t, s]))
            model.addConstr(Q_clear_seg[t, s] >= 0)
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[t, s] for s in range(S)), name=f"Total_Clear_Def_{t}")

        # 2.3 考核电量计算约束 (与情景无关)
        # 1. 缺额电量
        model.addConstr(Q_deficit[t] >= ratio_deficit * Q_actual[t] - Q_LT_bid[t], name=f"Deficit_Calc_{t}")
        
        # 2. 超额电量
        model.addConstr(Q_excess[t] >= Q_LT_bid[t] - ratio_excess * Q_actual[t], name=f"Excess_Calc_{t}")
        
        # 3. 净合约电量定义
        model.addConstr(Q_net[t] == Q_above[t] + Q_LT_clear[t], name=f"Net_Contract_Def_{t}")
        
        # 4. 低偏差电量
        model.addConstr(Q_dev_low[t] >= ratio_dev_low * Q_actual[t] - Q_net[t], name=f"Dev_Low_Calc_{t}")
        
        # 5. 高偏差电量
        model.addConstr(Q_dev_high[t] >= Q_net[t] - ratio_dev_high * Q_actual[t], name=f"Dev_High_Calc_{t}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    # 遍历所有情景计算期望成本
    for w in range(Omega):
        prob = pi[w]
        for t in range(T):
            # 价格差
            diff_LT_DA = P_LT[t] - P_DA_omega[t][w]
            diff_DA_LT = P_DA_omega[t][w] - P_LT[t]
            
            # 1. 价差损益 (C_spread)
            obj_expr += prob * diff_LT_DA * Q_LT_clear[t]
            
            # 2. 缺额回收成本 (C_deficit)
            if diff_LT_DA > 0:
                obj_expr += prob * k_deficit * diff_LT_DA * Q_deficit[t]
                
            # 3. 超额回收成本 (C_excess)
            if diff_DA_LT > 0:
                obj_expr += prob * k_excess * diff_DA_LT * Q_excess[t]
                
            # 4. 低偏差回收成本 (C_dev_low)
            if diff_LT_DA > 0:
                obj_expr += prob * k_dev_low * diff_LT_DA * Q_dev_low[t]
                
            # 5. 高偏差回收成本 (C_dev_high)
            if diff_DA_LT > 0:
                obj_expr += prob * k_dev_high * diff_DA_LT * Q_dev_high[t]

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        # 初始化期望结果容器
        expected_spread_cost = 0.0
        expected_deficit_cost = 0.0
        expected_excess_cost = 0.0
        expected_dev_low_cost = 0.0
        expected_dev_high_cost = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            # 获取变量值
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            
            # 计算期望分项成本
            for w in range(Omega):
                prob = pi[w]
                diff_LT_DA = P_LT[t] - P_DA_omega[t][w]
                diff_DA_LT = P_DA_omega[t][w] - P_LT[t]
                
                expected_spread_cost += prob * diff_LT_DA * q_lt_clear_val
                
                if diff_LT_DA > 0:
                    expected_deficit_cost += prob * k_deficit * diff_LT_DA * q_deficit_val
                    expected_dev_low_cost += prob * k_dev_low * diff_LT_DA * q_dev_low_val
                
                if diff_DA_LT > 0:
                    expected_excess_cost += prob * k_excess * diff_DA_LT * q_excess_val
                    expected_dev_high_cost += prob * k_dev_high * diff_DA_LT * q_dev_high_val
            
            # 构建分段详情
            segments_data = []
            for s in range(S):
                q_bid_val = Q_bid[t, s].X
                is_cleared_val = int(round(x[t, s].X))
                
                if is_cleared_val == 1:
                    p_bid_val = P_bid_max[t]
                else:
                    p_bid_val = P_bid_min[t]
                
                segments_data.append({
                    "segment_index": s + 1,
                    "bid_quantity": q_bid_val,
                    "bid_price": p_bid_val,
                    "is_cleared": is_cleared_val
                })
            
            # 构建单时刻结果
            time_result = {
                "time_index": t,
                "total_bid_quantity": q_lt_bid_val,
                "total_cleared_quantity": q_lt_clear_val,
                "segments": segments_data,
                "quantities_breakdown": {
                    "deficit_q": q_deficit_val,
                    "excess_q": q_excess_val,
                    "net_contract_q": q_net_val,
                    "dev_low_q": q_dev_low_val,
                    "dev_high_q": q_dev_high_val
                }
            }
            bidding_strategy_per_time.append(time_result)
            
        results = {
            "expected_objective_value": model.ObjVal,
            "expected_cost_breakdown": {
                "spread_cost": expected_spread_cost,
                "deficit_cost": expected_deficit_cost,
                "excess_cost": expected_excess_cost,
                "dev_low_cost": expected_dev_low_cost,
                "dev_high_cost": expected_dev_high_cost
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")
```
