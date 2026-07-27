好的，作为专注于电力市场和数学优化问题的专家，我将基于您提供的详细数学模型和具体的边界条件，对模型进行对齐与简化。

核心任务是将通用化的数学模型（`<math_model>`）与您提供的具体竞赛场景（`<boundary_condition>`）相结合，并根据补充信息中的简化要求，移除不必要的约束，最终形成一个针对当前问题的、更具体、更简洁的优化模型。

以下是对齐和简化后的数学优化模型。

***

### **模型对齐与简化说明**

1.  **模型结构**: 保持了以“我方”利润最大化为目标，内嵌市场出清的双层优化模型结构。
2.  **参数对齐**: 将边界条件中的具体数值（如机组成本、节点分布、负荷曲线、断面限值、灵敏度因子等）明确对应到模型的参数符号中。
3.  **约束简化**: 根据`<补充信息>`，模型进行了以下关键简化：
    *   **移除了爬坡约束**: `R_g^{up}, R_g^{down}`相关约束被删除。
    *   **移除了最小开停机时间约束**: `T_g^{on,min}, T_g^{off,min}`相关约束被删除。
    *   **简化了初始状态**: 所有机组初始状态为开机，且无最小开机时间限制，这简化了$t=1$时刻的决策，但保留了开关机决策变量`u, y, z`，因为在交易周期内仍可能选择关停机组以节约成本。
4.  **对手行为明确化**: 根据“均衡博弈”和“机器人报价”的假设，将对手报价行为更具体地定义在模型中。

---

### **简化后的数学优化模型**

#### **1. 符号定义 (已对齐)**

#### **集合与下标**

*   $t \in \mathcal{T}$: 日前市场的时间点集合, $\mathcal{T} = \{1, 2, ..., 96\}$。
*   $g \in \mathcal{G}$: **我方**发电公司的机组集合, $\mathcal{G} = \{G_{300}, G_{600}, G_{100}\}$。
*   $i \in \mathcal{I}$: 市场中**所有**发电公司的机组集合, $\mathcal{I} = \mathcal{G} \cup \mathcal{G}^{comp} \cup \mathcal{G}^{npc}$ (我方、竞赛对手、非竞赛机组)。
*   $j \in \mathcal{J}$: 系统中的节点集合, $\mathcal{J} = \{1, 2, 3, 4, 5\}$。
*   $l \in \mathcal{L}$: 系统中的输电断面集合, $\mathcal{L} = \{l_{1-2}, l_{1-3}, l_{1-4}, l_{2-4}, l_{3-4}, l_{4-5}\}$。
*   $n \in \mathcal{N}_i$: 机组 $i$ 的出力成本/报价分段集合, $\mathcal{N}_i = \{1, 2, ..., 10\}$。

#### **已知参数 (已对齐)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 我方机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 我方机组 $g$ 在时段 $t$ 的模拟实时市场价格与电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 我方机组 $g$ 第 $n$ 段的边际成本和容量上限 (根据`<机组信息>`表格具体赋值)。
*   $C_g^{nl}, C_g^{su}$: 我方机组 $g$ 的空载成本和启动成本 (根据`<机组信息>`表格具体赋值)。
*   $Q_g^{eco,min}, Q_g^{max}$: 我方机组 $g$ 的经济出力下限和最大技术出力。例如，对$G_{300}$，$Q_g^{max}=300$ MW。
*   $D_{j,t}^{comp}, D_{j,t}^{npc}$: 节点 $j$ 在时段 $t$ 的竞赛负荷与非竞赛负荷。$D_{j,t} = D_{j,t}^{comp} + D_{j,t}^{npc}$。
*   $F_l^{max}$: 断面 $l$ 的最大输电容量 ($F_{l_{4-5}}^{max}=600$ MW, 其他为 $2000$ MW)。
*   $GSF_{l,j}$: 功率转移分布因子 (根据`<灵敏度信息>`表格具体赋值)。
*   $Loc_i$: 机组 $i$ 所在的节点编号 ($Loc_{G_{300}}=4, Loc_{G_{600}}=4, Loc_{G_{100}}=5$)。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。

#### **优化变量**

*   **上层决策变量 (我方)**:
    *   $P_{g,t,n}^{DA,bid}$: 我方机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格。
    *   $Q_{g,t,n}^{DA,bid}$: 我方机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量。
    *   $u_{g,t}, y_{g,t}, z_{g,t}$: 我方机组 $g$ 的运行、启动、停机状态 (二进制)。
    *   $q_{g,t}, q_{g,t,n}$: 我方机组 $g$ 的计划总出力与分段出力。
*   **下层及关联变量 (市场出清)**:
    *   $Q_{i,t,n}^{DA,clear}$: 所有机组 $i$ 在时段 $t$ 第 $n$ 段的出清电量。
    *   $Q_{i,t}^{DA,clear}$: 所有机组 $i$ 在时段 $t$ 的总出清电量。
    *   $P_{j,t}^{DA,clear}$: 节点 $j$ 在时段 $t$ 的出清价格 (LMP)。
    *   $P_{g,t}^{DA,clear}$: 我方机组 $g$ 的出清价格。

---

### **2. 目标函数 (上层)**

最大化我方发电公司的总利润 $\Pi_{total}$。
$$
\max_{
\substack{
P_{g,t,n}^{DA,bid}, Q_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}, q_{g,t}, q_{g,t,n}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}} \left[
\underbrace{(P_{g,t}^{LT} - P_{g,t}^{DA,clear}) Q_{g,t}^{LT}}_{\Pi_{LT}} + \underbrace{P_{g,t}^{DA,clear} Q_{g,t}^{DA,clear}}_{\Pi_{DA}} + \underbrace{P_{g,t}^{RT} (Q_{g,t}^{DA,clear} - Q_{g,t}^{RT})}_{\Pi_{RT}}
- \underbrace{\left( \left( \sum_{n \in \mathcal{N}_g} C_{g,n}^{seg} q_{g,t,n} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)}_{C_{total}}
\right]
$$
其中，$P_{g,t}^{DA,clear}$ 和 $Q_{g,t}^{DA,clear}$ 是下层市场出清问题的结果。

---

### **3. 约束条件**

#### **上层约束 (我方发电公司的决策约束)**

1.  **机组运行逻辑约束**:
    $$ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ y_{g,t} + z_{g,t} \le 1 \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    (初始状态 $u_{g,0}=1, y_{g,0}=0, z_{g,0}=0$)

2.  **机组物理约束 (已简化)**:
    $$ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    *(注：爬坡和最小开停机时间约束已根据边界条件移除)*

3.  **出力与成本计算约束**:
    $$ q_{g,t} = \sum_{n \in \mathcal{N}_g} q_{g,t,n} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$

4.  **日前市场申报约束**:
    $$ \sum_{n \in \mathcal{N}_g} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ -200 \le P_{g,t,n}^{DA,bid} \le 1000 \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$
    $$ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \{1, ..., 9\} $$

#### **下层约束 (市场出清模型)**

下层问题是市场出清，其输入为所有机组的报价，输出为出清电量和电价。

**下层目标函数：最小化系统总购电成本**
$$ \min \sum_{t \in \mathcal{T}} \left( \sum_{g \in \mathcal{G}} \sum_{n \in \mathcal{N}_g} P_{g,t,n}^{DA,bid} \cdot Q_{g,t,n}^{DA,clear} + \sum_{i \in \mathcal{G}^{comp} \cup \mathcal{G}^{npc}} \sum_{n \in \mathcal{N}_i} P_{i,t,n}^{DA,bid,opp} \cdot Q_{i,t,n}^{DA,clear} \right) $$

**下层约束条件：**

5.  **对手报价行为假设 (已明确)**:
    *   **竞赛对手 ($i \in \mathcal{G}^{comp}$)**: 报价行为与我方相同。这在双层模型中意味着他们的报价 $P_{i,t,n}^{DA,bid,opp}, Q_{i,t,n}^{DA,bid,opp}$ 也是变量，且与我方同类型机组的报价策略相关联（例如，相等）。为简化，可假设其报价与我方同类型机组一致：
        $$ P_{i,t,n}^{DA,bid,opp} = P_{g,t,n}^{DA,bid} \quad \text{if type}(i) = \text{type}(g), \forall i \in \mathcal{G}^{comp} $$
        $$ Q_{i,t,n}^{DA,bid,opp} = Q_{g,t,n}^{DA,bid} \quad \text{if type}(i) = \text{type}(g), \forall i \in \mathcal{G}^{comp} $$
    *   **非竞赛机组 ($i \in \mathcal{G}^{npc}$)**: 按边际成本加随机扰动报价（作为已知参数输入）。
        $$ P_{i,t,n}^{DA,bid,opp} = C_{i,n}^{seg} + \epsilon_{i,t,n} \quad \forall i \in \mathcal{G}^{npc} $$
        $$ \sum_{n \in \mathcal{N}_i} Q_{i,t,n}^{DA,bid,opp} = Q_i^{max} \quad \forall i \in \mathcal{G}^{npc} $$

6.  **系统功率平衡约束**:
    $$ \sum_{i \in \mathcal{I}} Q_{i,t}^{DA,clear} = \sum_{j \in \mathcal{J}} D_{j,t} \quad \forall t \in \mathcal{T} \quad (\text{对偶变量: } \lambda_t) $$

7.  **机组出力与分段出力关系**:
    $$ Q_{i,t}^{DA,clear} = \sum_{n \in \mathcal{N}_i} Q_{i,t,n}^{DA,clear} \quad \forall i \in \mathcal{I}, \forall t \in \mathcal{T} $$

8.  **机组分段出力上限约束**:
    $$ 0 \le Q_{g,t,n}^{DA,clear} \le Q_{g,t,n}^{DA,bid} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$
    $$ 0 \le Q_{i,t,n}^{DA,clear} \le Q_{i,t,n}^{DA,bid,opp} \quad \forall i \in \mathcal{G}^{comp} \cup \mathcal{G}^{npc}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_i $$

9.  **输电断面约束**:
    $$ -F_l^{max} \le \sum_{j \in \mathcal{J}} GSF_{l,j} \left( \sum_{i \in \mathcal{I}, Loc_i=j} Q_{i,t}^{DA,clear} - D_{j,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L}, \forall t \in \mathcal{T} \quad (\text{对偶变量: } \mu_{l,t}^+, \mu_{l,t}^-) $$

10. **节点电价定义**:
    $$ P_{j,t}^{DA,clear} = \lambda_t + \sum_{l \in \mathcal{L}} GSF_{l,j} (\mu_{l,t}^+ - \mu_{l,t}^-) \quad \forall j \in \mathcal{J}, \forall t \in \mathcal{T} $$

11. **机组出清价格关联**:
    $$ P_{g,t}^{DA,clear} = P_{j,t}^{DA,clear} \quad \text{if } Loc_g = j, \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$

***

这个对齐和简化后的模型现在更紧密地反映了您所面临的具体竞赛环境。它保留了双层优化的核心逻辑，同时通过移除不相关的约束和明确参数来降低复杂性，使其更适合于求解和策略分析。
好的，作为专注于电力市场和数学优化问题的专家，我将为您构建相应的Python代码。

以下代码将严格按照您的要求，分为数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图七个部分，并封装在一个函数中。该模型是一个双层优化模型，通过KKT条件和Big-M方法将其转化为单层的混合整数线性规划（MILP）问题进行求解。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_bidding_strategy(boundary_conditions):
    """
    Solves the strategic bidding optimization problem for a generation company.

    This function takes boundary conditions, formulates a bilevel optimization problem
    as a single MILP using KKT conditions, solves it with Gurobi, and returns the results.

    Args:
        boundary_conditions (dict): A dictionary containing all necessary input data,
                                    such as generator info, costs, load data, network constraints, etc.

    Returns:
        dict: A dictionary containing the solution status, objective value, and various
              DataFrames with results for generation, bidding, and market prices.
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 从边界条件中提取参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    NODES = boundary_conditions['NODES']
    M = boundary_conditions['M']
    own_gen_info = boundary_conditions['own_gen_info']
    comp_gen_infos = {
        'comp1': boundary_conditions['comp1_gen_info'],
        'comp2': boundary_conditions['comp2_gen_info'],
        'comp3': boundary_conditions['comp3_gen_info'],
        'comp4': boundary_conditions['comp4_gen_info']
    }
    gen_costs = boundary_conditions['gen_costs']
    non_comp_gens_info = boundary_conditions['non_comp_gens_info']
    non_comp_costs = boundary_conditions['non_comp_costs']
    load_data = boundary_conditions['load_data']
    LINES = boundary_conditions['LINES']
    line_limits = boundary_conditions['line_limits']
    ptdf_data = boundary_conditions['ptdf_data']

    # 集合定义
    TIME = range(T)
    G_own_ids = list(own_gen_info.keys())
    
    # 整合所有机组信息
    all_gens = {}
    gen_counter = 0
    # 我方机组
    for gid, info in own_gen_info.items():
        gen_name = f"own_{gid}"
        all_gens[gen_name] = {**info, 'owner': 'own'}
    # 竞赛对手机组
    for comp_id, comp_info in comp_gen_infos.items():
        for gid, info in comp_info.items():
            gen_name = f"{comp_id}_{gid}"
            all_gens[gen_name] = {**info, 'owner': 'comp'}
    # 非竞赛机组
    for node_str, gen_counts in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gen_counts.items():
            capacity = int(gen_type.split('_')[1])
            for i in range(count):
                gen_name = f"npc_{node_id}_{gen_type}_{i+1}"
                all_gens[gen_name] = {
                    'type': gen_type,
                    'capacity': capacity,
                    'node': node_id,
                    'owner': 'npc'
                }
    
    G_ALL = list(all_gens.keys())
    G_OWN = [g for g, info in all_gens.items() if info['owner'] == 'own']
    G_COMP = [g for g, info in all_gens.items() if info['owner'] == 'comp']
    G_NPC = [g for g, info in all_gens.items() if info['owner'] == 'npc']

    # 处理成本分段
    N_SEGMENTS = 10
    SEGMENTS = range(N_SEGMENTS)
    
    gen_params = {}
    for g, info in all_gens.items():
        cap = info['capacity']
        if info['owner'] in ['own', 'comp']:
            cost_info = gen_costs[cap]
            gen_params[g] = {
                'seg_costs': cost_info['seg_costs'],
                'seg_caps': [cap * pct for pct in cost_info['seg_caps_pct']],
                'nl_cost': cost_info['nl_cost'],
                'su_cost': cost_info['su_cost'],
                'eco_min': cap * 0.5, # 假设最小经济出力为第一段容量
                'max_cap': cap,
                'node': info['node'],
                'type': info['type']
            }
        elif info['owner'] == 'npc':
            # 非竞赛机组简化为单段报价
            gen_params[g] = {
                'seg_costs': [non_comp_costs[info['type']]] * N_SEGMENTS,
                'seg_caps': [cap] + [0] * (N_SEGMENTS - 1), # 仅第一段有容量
                'nl_cost': 0, 'su_cost': 0, 'eco_min': 0,
                'max_cap': cap,
                'node': info['node'],
                'type': info['type']
            }

    # 处理负荷数据
    # 将 "0:00" 转换为 "24:00" 以便排序
    load_data_sorted = sorted(load_data.items(), key=lambda x: (int(x[0].split(':')[0]), int(x[0].split(':')[1])) if x[0] != "0:00" else (24,0))
    base_load_profile = [val for key, val in load_data_sorted]
    D = {(j, t): base_load_profile[t] * 3 for j in NODES for t in TIME}

    # PTDF 矩阵
    GSF = {(l, j): ptdf_data[l][j-1] for l in LINES for j in NODES}

    # 补充模型中缺失的参数
    P_LT, Q_LT = {}, {}
    P_RT, Q_RT = {}, {}
    for g in G_OWN:
        for t in TIME:
            P_LT[g, t] = 0  # 假设无中长期合约价格
            Q_LT[g, t] = 0  # 假设无中长期合约电量
            P_RT[g, t] = 0  # 假设无实时市场价格
            Q_RT[g, t] = 0  # 假设无实时市场电量

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining optimization model and variables...")
    
    model = gp.Model("StrategicBidding")

    # --- 上层变量 (我方决策) ---
    # 报价决策
    P_bid = model.addVars(G_OWN, TIME, SEGMENTS, lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(G_OWN, TIME, SEGMENTS, lb=0, name="Q_bid")
    # 机组启停与出力决策
    u = model.addVars(G_OWN, TIME, vtype=GRB.BINARY, name="u") # on/off status
    y = model.addVars(G_OWN, TIME, vtype=GRB.BINARY, name="y") # startup
    z = model.addVars(G_OWN, TIME, vtype=GRB.BINARY, name="z") # shutdown
    q = model.addVars(G_OWN, TIME, lb=0, name="q") # total generation
    q_seg = model.addVars(G_OWN, TIME, SEGMENTS, lb=0, name="q_seg") # segmental generation

    # --- 下层变量 (市场出清) ---
    # 出清电量
    Q_clear = model.addVars(G_ALL, TIME, SEGMENTS, lb=0, name="Q_clear")
    
    # --- 下层对偶变量 (用于KKT条件) ---
    lambda_ = model.addVars(TIME, lb=-GRB.INFINITY, name="lambda") # Power balance dual
    mu_pos = model.addVars(LINES, TIME, lb=0, name="mu_pos") # Line limit dual (+)
    mu_neg = model.addVars(LINES, TIME, lb=0, name="mu_neg") # Line limit dual (-)
    gamma = model.addVars(G_ALL, TIME, SEGMENTS, lb=0, name="gamma") # Generation capacity dual

    # --- 辅助变量 ---
    # 总出清电量
    Q_total_clear = model.addVars(G_ALL, TIME, lb=0, name="Q_total_clear")
    # 节点电价
    LMP = model.addVars(NODES, TIME, lb=-GRB.INFINITY, name="LMP")
    # 我方机组出清价格
    P_clear_own = model.addVars(G_OWN, TIME, lb=-GRB.INFINITY, name="P_clear_own")
    # 用于线性化KKT互补松弛条件的二进制变量
    b_gamma = model.addVars(G_ALL, TIME, SEGMENTS, vtype=GRB.BINARY, name="b_gamma")
    b_mu_pos = model.addVars(LINES, TIME, vtype=GRB.BINARY, name="b_mu_pos")
    b_mu_neg = model.addVars(LINES, TIME, vtype=GRB.BINARY, name="b_mu_neg")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    # --- 3.1 上层约束 (我方决策) ---
    print("  3.1. Upper-level constraints (Own GenCo)...")
    for t in TIME:
        for g in G_OWN:
            # 机组运行逻辑
            u_prev = 1.0 if t == 0 else u[g, t-1] # 初始状态为开机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], f"logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, f"startup_shutdown_{g}_{t}")

            # 物理出力约束
            model.addConstr(q[g, t] >= gen_params[g]['eco_min'] * u[g, t], f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= gen_params[g]['max_cap'] * u[g, t], f"max_cap_{g}_{t}")

            # 出力与成本计算
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in SEGMENTS), f"q_sum_{g}_{t}")
            for n in SEGMENTS:
                model.addConstr(q_seg[g, t, n] <= gen_params[g]['seg_caps'][n], f"q_seg_cap_{g}_{t}_{n}")

            # 日前市场申报约束
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in SEGMENTS) == gen_params[g]['max_cap'] * u[g, t], f"Q_bid_sum_{g}_{t}")
            for n in range(N_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], f"P_bid_monotonic_{g}_{t}_{n}")

    # --- 3.2 下层约束 (市场出清原始约束 - Primal Feasibility) ---
    print("  3.2. Lower-level constraints (Market Clearing Primal Feasibility)...")
    for t in TIME:
        # 系统功率平衡
        model.addConstr(
            gp.quicksum(Q_total_clear[i, t] for i in G_ALL) == sum(D[j, t] for j in NODES),
            f"power_balance_{t}"
        )
        # 输电断面约束
        for l in LINES:
            line_flow = gp.quicksum(GSF[l, j] * (
                gp.quicksum(Q_total_clear[i, t] for i in G_ALL if gen_params[i]['node'] == j) - D[j, t]
            ) for j in NODES)
            model.addConstr(line_flow <= line_limits[l], f"line_limit_pos_{l}_{t}")
            model.addConstr(line_flow >= -line_limits[l], f"line_limit_neg_{l}_{t}")

        for i in G_ALL:
            # 机组总出力与分段出力关系
            model.addConstr(Q_total_clear[i, t] == gp.quicksum(Q_clear[i, t, n] for n in SEGMENTS), f"Q_clear_sum_{i}_{t}")
            
            # 分段出力上限
            for n in SEGMENTS:
                if i in G_OWN:
                    model.addConstr(Q_clear[i, t, n] <= Q_bid[i, t, n], f"Q_clear_cap_{i}_{t}_{n}")
                elif i in G_COMP:
                    # 假设竞赛对手与我方同类型机组申报行为一致
                    own_equiv_g = [g_own for g_own in G_OWN if gen_params[g_own]['type'] == gen_params[i]['type']][0]
                    model.addConstr(Q_clear[i, t, n] <= Q_bid[own_equiv_g, t, n], f"Q_clear_cap_{i}_{t}_{n}")
                else: # G_NPC
                    model.addConstr(Q_clear[i, t, n] <= gen_params[i]['seg_caps'][n], f"Q_clear_cap_{i}_{t}_{n}")

    # --- 3.3 下层KKT条件 (Dual Feasibility & Complementary Slackness) ---
    print("  3.3. Lower-level KKT conditions...")
    # Dual Feasibility (来自下层目标函数的梯度)
    for t in TIME:
        for i in G_ALL:
            for n in SEGMENTS:
                # 获取申报价格
                if i in G_OWN:
                    bid_price = P_bid[i, t, n]
                elif i in G_COMP:
                    own_equiv_g = [g_own for g_own in G_OWN if gen_params[g_own]['type'] == gen_params[i]['type']][0]
                    bid_price = P_bid[own_equiv_g, t, n]
                else: # G_NPC
                    bid_price = gen_params[i]['seg_costs'][n]
                
                node_of_gen = gen_params[i]['node']
                
                dual_expr = (lambda_[t] + 
                             gp.quicksum(GSF[l, node_of_gen] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES) -
                             gamma[i, t, n])
                
                model.addConstr(bid_price - dual_expr == 0, f"dual_feasibility_{i}_{t}_{n}")

    # Complementary Slackness (线性化)
    print("  3.4. Linearizing Complementary Slackness conditions...")
    for t in TIME:
        # 输电断面约束的互补松弛
        for l in LINES:
            line_flow = gp.quicksum(GSF[l, j] * (
                gp.quicksum(Q_total_clear[i, t] for i in G_ALL if gen_params[i]['node'] == j) - D[j, t]
            ) for j in NODES)
            # mu_pos[l,t] * (line_limits[l] - line_flow) = 0
            model.addConstr(line_limits[l] - line_flow <= M * (1 - b_mu_pos[l, t]), f"cs_mu_pos_1_{l}_{t}")
            model.addConstr(mu_pos[l, t] <= M * b_mu_pos[l, t], f"cs_mu_pos_2_{l}_{t}")
            # mu_neg[l,t] * (line_flow - (-line_limits[l])) = 0
            model.addConstr(line_flow + line_limits[l] <= M * (1 - b_mu_neg[l, t]), f"cs_mu_neg_1_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * b_mu_neg[l, t], f"cs_mu_neg_2_{l}_{t}")

        # 机组出力上限的互补松弛
        for i in G_ALL:
            for n in SEGMENTS:
                # gamma[i,t,n] * (Q_bid[i,t,n] - Q_clear[i,t,n]) = 0
                if i in G_OWN:
                    q_bid_val = Q_bid[i, t, n]
                elif i in G_COMP:
                    own_equiv_g = [g_own for g_own in G_OWN if gen_params[g_own]['type'] == gen_params[i]['type']][0]
                    q_bid_val = Q_bid[own_equiv_g, t, n]
                else: # G_NPC
                    q_bid_val = gen_params[i]['seg_caps'][n]
                
                model.addConstr(q_bid_val - Q_clear[i, t, n] <= M * (1 - b_gamma[i, t, n]), f"cs_gamma_1_{i}_{t}_{n}")
                model.addConstr(gamma[i, t, n] <= M * b_gamma[i, t, n], f"cs_gamma_2_{i}_{t}_{n}")

    # --- 3.4 关联变量定义 ---
    print("  3.5. Defining linking variables (LMP, P_clear)...")
    for t in TIME:
        for j in NODES:
            model.addConstr(LMP[j, t] == lambda_[t] + gp.quicksum(GSF[l, j] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES), f"lmp_def_{j}_{t}")
    
    for t in TIME:
        for g in G_OWN:
            node_of_gen = gen_params[g]['node']
            model.addConstr(P_clear_own[g, t] == LMP[node_of_gen, t], f"p_clear_def_{g}_{t}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining the objective function...")

    # 总利润 = (日前市场收益 + 中长期合约收益调整 + 实时市场收益调整) - (生产成本 + 空载成本 + 启动成本)
    profit_da = gp.quicksum(P_clear_own[g, t] * Q_total_clear[g, t] * dt for g in G_OWN for t in TIME)
    profit_lt = gp.quicksum((P_LT[g, t] - P_clear_own[g, t]) * Q_LT[g, t] * dt for g in G_OWN for t in TIME)
    profit_rt = gp.quicksum(P_RT[g, t] * (Q_total_clear[g, t] - Q_RT[g, t]) * dt for g in G_OWN for t in TIME)

    cost_fuel = gp.quicksum(gen_params[g]['seg_costs'][n] * q_seg[g, t, n] * dt for g in G_OWN for t in TIME for n in SEGMENTS)
    cost_nl = gp.quicksum(gen_params[g]['nl_cost'] * u[g, t] * dt for g in G_OWN for t in TIME)
    cost_su = gp.quicksum(gen_params[g]['su_cost'] * y[g, t] for g in G_OWN for t in TIME)

    total_profit = profit_da + profit_lt + profit_rt - (cost_fuel + cost_nl + cost_su)
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the model...")
    
    # 设置 Gurobi 参数
    model.setParam('MIPGap', 0.01) # 1%的MIP gap
    model.setParam('TimeLimit', 3600) # 1小时时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束（如果模型中有）
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Output Results)
    # =============================================================================
    print("6. Processing and outputting results...")
    
    results = {'status': model.status}
    
    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        results['objective_value'] = model.ObjVal
        
        # 提取我方机组的运行和报价结果
        own_gen_results = []
        for t in TIME:
            for g in G_OWN:
                res = {
                    'Time': t,
                    'Generator': g,
                    'Type': gen_params[g]['type'],
                    'Status': u[g, t].X,
                    'Startup': y[g, t].X,
                    'Shutdown': z[g, t].X,
                    'Planned_Output_q': q[g, t].X,
                    'Cleared_Output_Q': Q_total_clear[g, t].X,
                    'Cleared_Price': P_clear_own[g, t].X
                }
                for n in SEGMENTS:
                    res[f'Bid_Price_{n}'] = P_bid[g, t, n].X
                    res[f'Bid_Qty_{n}'] = Q_bid[g, t, n].X
                own_gen_results.append(res)
        results['df_own_gens'] = pd.DataFrame(own_gen_results)

        # 提取节点电价
        lmp_results = []
        for t in TIME:
            for j in NODES:
                lmp_results.append({'Time': t, 'Node': j, 'LMP': LMP[j, t].X})
        results['df_lmp'] = pd.DataFrame(lmp_results)

        # 提取断面潮流
        line_flow_results = []
        for t in TIME:
            for l in LINES:
                flow = sum(GSF[l, j] * (
                    sum(Q_total_clear[i, t].X for i in G_ALL if gen_params[i]['node'] == j) - D[j, t]
                ) for j in NODES)
                line_flow_results.append({
                    'Time': t, 'Line': l, 'Flow': flow, 'Limit': line_limits[l]
                })
        results['df_line_flows'] = pd.DataFrame(line_flow_results)
        
        print(f"Optimal solution found. Total Profit: {model.ObjVal:,.2f}")
    else:
        print("No optimal solution found or optimization was interrupted.")
        print(f"Gurobi status code: {model.status}")

    return results

def plot_results(results, boundary_conditions):
    """
    Generates and displays plots based on the optimization results.
    """
    if 'df_own_gens' not in results:
        print("No data to plot.")
        return

    print("7. Plotting results...")
    
    df_own = results['df_own_gens']
    df_lmp = results['df_lmp']
    
    # 创建时间轴
    time_index = pd.to_datetime(pd.to_timedelta(np.arange(boundary_conditions['T']) * 15, unit='m'))

    # 图1: 我方机组出力
    fig1, ax1 = plt.subplots(figsize=(15, 7))
    
    # 使用pivot来堆叠出力
    output_pivot = df_own.pivot(index='Time', columns='Generator', values='Cleared_Output_Q')
    output_pivot.index = time_index
    output_pivot.plot(kind='area', stacked=True, ax=ax1, alpha=0.7)
    
    ax1.set_title('Own Generators Cleared Output', fontsize=16)
    ax1.set_xlabel('Time of Day', fontsize=12)
    ax1.set_ylabel('Power (MW)', fontsize=12)
    ax1.legend(title='Generator')
    ax1.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 图2: 节点电价 (LMP)
    fig2, ax2 = plt.subplots(figsize=(15, 7))
    
    lmp_pivot = df_lmp.pivot(index='Time', columns='Node', values='LMP')
    lmp_pivot.index = time_index
    lmp_pivot.plot(ax=ax2)
    
    ax2.set_title('Locational Marginal Prices (LMP) at Each Node', fontsize=16)
    ax2.set_xlabel('Time of Day', fontsize=12)
    ax2.set_ylabel('Price ($/MWh)', fontsize=12)
    ax2.legend(title='Node')
    ax2.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 图3: 某一台机组的报价曲线 vs 出清价格
    # 选择第一台机组进行展示
    g_to_plot = df_own['Generator'].unique()[0]
    df_g_plot = df_own[df_own['Generator'] == g_to_plot].copy()
    df_g_plot.index = time_index
    
    fig3, ax3 = plt.subplots(figsize=(15, 7))
    
    # 绘制分段报价
    for n in range(10):
        ax3.plot(df_g_plot.index, df_g_plot[f'Bid_Price_{n}'], label=f'Bid Price Seg {n+1}', alpha=0.6, linestyle='--')
    
    # 绘制出清价格
    ax3.plot(df_g_plot.index, df_g_plot['Cleared_Price'], label='Cleared Price (LMP)', color='black', linewidth=2.5)
    
    ax3.set_title(f'Bidding Strategy vs. Cleared Price for Generator {g_to_plot}', fontsize=16)
    ax3.set_xlabel('Time of Day', fontsize=12)
    ax3.set_ylabel('Price ($/MWh)', fontsize=12)
    ax3.legend(loc='upper left', bbox_to_anchor=(1, 1))
    ax3.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax3.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # =============================================================================
    # 定义边界条件 (Define Boundary Conditions)
    # =============================================================================
    boundary_conditions = {
        # 基本参数
        "T": 96,  # 96个15分钟时段
        "dt": 0.25,  # 时间段长度（小时）
        "NODES": [1, 2, 3, 4, 5],
        "M": 1e5,  # Big-M for linearization
        
        # 定义您的机组 (Own Generators)
        "own_gen_info": {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 定义竞赛对手机组
        "comp1_gen_info": {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 1},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 1},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        "comp2_gen_info": {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 2},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 2},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        "comp3_gen_info": {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 2},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 2},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        "comp4_gen_info": {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 3},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 3},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 定义机组成本参数
        "gen_costs": {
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
        },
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
        # 断面和断面限值
        "LINES": ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5'],
        "line_limits": {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        # PTDF矩阵
        "ptdf_data": {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }
    }
    
    # 调用函数求解
    results = solve_bidding_strategy(boundary_conditions)
    
    # 如果求解成功，则绘图
    if results['status'] == GRB.OPTIMAL or results['status'] == GRB.SUBOPTIMAL:
        plot_results(results, boundary_conditions)

```
好的，作为专注于电力市场和数学优化问题的专家，我将基于您提供的详细数学模型和具体的边界条件，对模型进行对齐与简化。

核心任务是将通用化的数学模型（`<math_model>`）与您提供的具体竞赛场景（`<boundary_condition>`）相结合，并根据补充信息中的简化要求，移除不必要的约束，最终形成一个针对当前问题的、更具体、更简洁的优化模型。

以下是对齐和简化后的数学优化模型。

***

### **模型对齐与简化说明**

1.  **模型结构**: 保持了以“我方”利润最大化为目标，内嵌市场出清的双层优化模型结构。
2.  **参数对齐**: 将边界条件中的具体数值（如机组成本、节点分布、负荷曲线、断面限值、灵敏度因子等）明确对应到模型的参数符号中。
3.  **约束简化**: 根据`<补充信息>`，模型进行了以下关键简化：
    *   **移除了爬坡约束**: `R_g^{up}, R_g^{down}`相关约束被删除。
    *   **移除了最小开停机时间约束**: `T_g^{on,min}, T_g^{off,min}`相关约束被删除。
    *   **简化了初始状态**: 所有机组初始状态为开机，且无最小开机时间限制，这简化了$t=1$时刻的决策，但保留了开关机决策变量`u, y, z`，因为在交易周期内仍可能选择关停机组以节约成本。
4.  **对手行为明确化**: 根据“均衡博弈”和“机器人报价”的假设，将对手报价行为更具体地定义在模型中。

---

### **简化后的数学优化模型**

#### **1. 符号定义 (已对齐)**

#### **集合与下标**

*   $t \in \mathcal{T}$: 日前市场的时间点集合, $\mathcal{T} = \{1, 2, ..., 96\}$。
*   $g \in \mathcal{G}$: **我方**发电公司的机组集合, $\mathcal{G} = \{G_{300}, G_{600}, G_{100}\}$。
*   $i \in \mathcal{I}$: 市场中**所有**发电公司的机组集合, $\mathcal{I} = \mathcal{G} \cup \mathcal{G}^{comp} \cup \mathcal{G}^{npc}$ (我方、竞赛对手、非竞赛机组)。
*   $j \in \mathcal{J}$: 系统中的节点集合, $\mathcal{J} = \{1, 2, 3, 4, 5\}$。
*   $l \in \mathcal{L}$: 系统中的输电断面集合, $\mathcal{L} = \{l_{1-2}, l_{1-3}, l_{1-4}, l_{2-4}, l_{3-4}, l_{4-5}\}$。
*   $n \in \mathcal{N}_i$: 机组 $i$ 的出力成本/报价分段集合, $\mathcal{N}_i = \{1, 2, ..., 10\}$。

#### **已知参数 (已对齐)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 我方机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 我方机组 $g$ 在时段 $t$ 的模拟实时市场价格与电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 我方机组 $g$ 第 $n$ 段的边际成本和容量上限 (根据`<机组信息>`表格具体赋值)。
*   $C_g^{nl}, C_g^{su}$: 我方机组 $g$ 的空载成本和启动成本 (根据`<机组信息>`表格具体赋值)。
*   $Q_g^{eco,min}, Q_g^{max}$: 我方机组 $g$ 的经济出力下限和最大技术出力。例如，对$G_{300}$，$Q_g^{max}=300$ MW。
*   $D_{j,t}^{comp}, D_{j,t}^{npc}$: 节点 $j$ 在时段 $t$ 的竞赛负荷与非竞赛负荷。$D_{j,t} = D_{j,t}^{comp} + D_{j,t}^{npc}$。
*   $F_l^{max}$: 断面 $l$ 的最大输电容量 ($F_{l_{4-5}}^{max}=600$ MW, 其他为 $2000$ MW)。
*   $GSF_{l,j}$: 功率转移分布因子 (根据`<灵敏度信息>`表格具体赋值)。
*   $Loc_i$: 机组 $i$ 所在的节点编号 ($Loc_{G_{300}}=4, Loc_{G_{600}}=4, Loc_{G_{100}}=5$)。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。

#### **优化变量**

*   **上层决策变量 (我方)**:
    *   $P_{g,t,n}^{DA,bid}$: 我方机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格。
    *   $Q_{g,t,n}^{DA,bid}$: 我方机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量。
    *   $u_{g,t}, y_{g,t}, z_{g,t}$: 我方机组 $g$ 的运行、启动、停机状态 (二进制)。
    *   $q_{g,t}, q_{g,t,n}$: 我方机组 $g$ 的计划总出力与分段出力。
*   **下层及关联变量 (市场出清)**:
    *   $Q_{i,t,n}^{DA,clear}$: 所有机组 $i$ 在时段 $t$ 第 $n$ 段的出清电量。
    *   $Q_{i,t}^{DA,clear}$: 所有机组 $i$ 在时段 $t$ 的总出清电量。
    *   $P_{j,t}^{DA,clear}$: 节点 $j$ 在时段 $t$ 的出清价格 (LMP)。
    *   $P_{g,t}^{DA,clear}$: 我方机组 $g$ 的出清价格。

---

### **2. 目标函数 (上层)**

最大化我方发电公司的总利润 $\Pi_{total}$。
$$
\max_{
\substack{
P_{g,t,n}^{DA,bid}, Q_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}, q_{g,t}, q_{g,t,n}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}} \left[
\underbrace{(P_{g,t}^{LT} - P_{g,t}^{DA,clear}) Q_{g,t}^{LT}}_{\Pi_{LT}} + \underbrace{P_{g,t}^{DA,clear} Q_{g,t}^{DA,clear}}_{\Pi_{DA}} + \underbrace{P_{g,t}^{RT} (Q_{g,t}^{DA,clear} - Q_{g,t}^{RT})}_{\Pi_{RT}}
- \underbrace{\left( \left( \sum_{n \in \mathcal{N}_g} C_{g,n}^{seg} q_{g,t,n} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)}_{C_{total}}
\right]
$$
其中，$P_{g,t}^{DA,clear}$ 和 $Q_{g,t}^{DA,clear}$ 是下层市场出清问题的结果。

---

### **3. 约束条件**

#### **上层约束 (我方发电公司的决策约束)**

1.  **机组运行逻辑约束**:
    $$ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ y_{g,t} + z_{g,t} \le 1 \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    (初始状态 $u_{g,0}=1, y_{g,0}=0, z_{g,0}=0$)

2.  **机组物理约束 (已简化)**:
    $$ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    *(注：爬坡和最小开停机时间约束已根据边界条件移除)*

3.  **出力与成本计算约束**:
    $$ q_{g,t} = \sum_{n \in \mathcal{N}_g} q_{g,t,n} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$

4.  **日前市场申报约束**:
    $$ \sum_{n \in \mathcal{N}_g} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ -200 \le P_{g,t,n}^{DA,bid} \le 1000 \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$
    $$ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \{1, ..., 9\} $$

#### **下层约束 (市场出清模型)**

下层问题是市场出清，其输入为所有机组的报价，输出为出清电量和电价。

**下层目标函数：最小化系统总购电成本**
$$ \min \sum_{t \in \mathcal{T}} \left( \sum_{g \in \mathcal{G}} \sum_{n \in \mathcal{N}_g} P_{g,t,n}^{DA,bid} \cdot Q_{g,t,n}^{DA,clear} + \sum_{i \in \mathcal{G}^{comp} \cup \mathcal{G}^{npc}} \sum_{n \in \mathcal{N}_i} P_{i,t,n}^{DA,bid,opp} \cdot Q_{i,t,n}^{DA,clear} \right) $$

**下层约束条件：**

5.  **对手报价行为假设 (已明确)**:
    *   **竞赛对手 ($i \in \mathcal{G}^{comp}$)**: 报价行为与我方相同。这在双层模型中意味着他们的报价 $P_{i,t,n}^{DA,bid,opp}, Q_{i,t,n}^{DA,bid,opp}$ 也是变量，且与我方同类型机组的报价策略相关联（例如，相等）。为简化，可假设其报价与我方同类型机组一致：
        $$ P_{i,t,n}^{DA,bid,opp} = P_{g,t,n}^{DA,bid} \quad \text{if type}(i) = \text{type}(g), \forall i \in \mathcal{G}^{comp} $$
        $$ Q_{i,t,n}^{DA,bid,opp} = Q_{g,t,n}^{DA,bid} \quad \text{if type}(i) = \text{type}(g), \forall i \in \mathcal{G}^{comp} $$
    *   **非竞赛机组 ($i \in \mathcal{G}^{npc}$)**: 按边际成本加随机扰动报价（作为已知参数输入）。
        $$ P_{i,t,n}^{DA,bid,opp} = C_{i,n}^{seg} + \epsilon_{i,t,n} \quad \forall i \in \mathcal{G}^{npc} $$
        $$ \sum_{n \in \mathcal{N}_i} Q_{i,t,n}^{DA,bid,opp} = Q_i^{max} \quad \forall i \in \mathcal{G}^{npc} $$

6.  **系统功率平衡约束**:
    $$ \sum_{i \in \mathcal{I}} Q_{i,t}^{DA,clear} = \sum_{j \in \mathcal{J}} D_{j,t} \quad \forall t \in \mathcal{T} \quad (\text{对偶变量: } \lambda_t) $$

7.  **机组出力与分段出力关系**:
    $$ Q_{i,t}^{DA,clear} = \sum_{n \in \mathcal{N}_i} Q_{i,t,n}^{DA,clear} \quad \forall i \in \mathcal{I}, \forall t \in \mathcal{T} $$

8.  **机组分段出力上限约束**:
    $$ 0 \le Q_{g,t,n}^{DA,clear} \le Q_{g,t,n}^{DA,bid} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$
    $$ 0 \le Q_{i,t,n}^{DA,clear} \le Q_{i,t,n}^{DA,bid,opp} \quad \forall i \in \mathcal{G}^{comp} \cup \mathcal{G}^{npc}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_i $$

9.  **输电断面约束**:
    $$ -F_l^{max} \le \sum_{j \in \mathcal{J}} GSF_{l,j} \left( \sum_{i \in \mathcal{I}, Loc_i=j} Q_{i,t}^{DA,clear} - D_{j,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L}, \forall t \in \mathcal{T} \quad (\text{对偶变量: } \mu_{l,t}^+, \mu_{l,t}^-) $$

10. **节点电价定义**:
    $$ P_{j,t}^{DA,clear} = \lambda_t + \sum_{l \in \mathcal{L}} GSF_{l,j} (\mu_{l,t}^+ - \mu_{l,t}^-) \quad \forall j \in \mathcal{J}, \forall t \in \mathcal{T} $$

11. **机组出清价格关联**:
    $$ P_{g,t}^{DA,clear} = P_{j,t}^{DA,clear} \quad \text{if } Loc_g = j, \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$

***

这个对齐和简化后的模型现在更紧密地反映了您所面临的具体竞赛环境。它保留了双层优化的核心逻辑，同时通过移除不相关的约束和明确参数来降低复杂性，使其更适合于求解和策略分析。
好的，作为一名专注于电力市场和数学优化问题的专家，我将基于您提供的数学优化模型和详细的边界条件，对模型进行对齐、简化，并输出一个更具体、更贴合实际竞赛场景的数学优化模型。

核心简化思路如下：
1.  **具体化集合与参数**：将通用的符号（如 $\mathcal{G}, \mathcal{J}$）替换为具体的机组和节点编号。
2.  **移除不适用约束**：根据`<补充信息>`，移除与爬坡、最小开停机时间相关的约束。
3.  **简化初始条件**：所有机组初始状态为长时间开机，因此启动成本和相关约束在 $t=1$ 时可以简化。
4.  **明确对手行为**：将对手（其他参赛者和非竞赛机组）的报价行为固化为模型参数，简化博弈过程。
5.  **整合目标函数**：将目标函数中的已知参数和变量进行合并，使其表达更清晰。

---

### **简化和对齐后的数学优化模型**

#### **1. 符号定义 (具体化)**

*   **集合与下标**
    *   $t \in \mathcal{T}$: 时间点集合, $\mathcal{T} = \{1, 2, ..., 96\}$ (每日96个15分钟时段)。
    *   $g \in \mathcal{G}$: **我方**机组集合, $\mathcal{G} = \{g_1, g_2, g_3\}$。
        *   $g_1$: 300MW燃煤机组 (位于节点4)。
        *   $g_2$: 600MW燃煤机组 (位于节点4)。
        *   $g_3$: 100MW燃气机组 (位于节点5)。
    *   $i \in \mathcal{I}$: 市场**所有**机组集合, $\mathcal{I} = \mathcal{G} \cup \mathcal{G}^{comp} \cup \mathcal{G}^{npc}$。
        *   $\mathcal{G}^{comp}$: 其他4组竞赛对手的机组集合 (共12台)。
        *   $\mathcal{G}^{npc}$: 35台非竞赛机组集合。
    *   $j \in \mathcal{J}$: 系统节点集合, $\mathcal{J} = \{1, 2, 3, 4, 5\}$。
    *   $l \in \mathcal{L}$: 输电断面集合, $\mathcal{L} = \{'1-2', '1-3', '1-4', '2-4', '3-4', '4-5'\}$。
    *   $n \in \mathcal{N}_i$: 机组 $i$ 的出力成本/报价分段集合, $\mathcal{N}_i = \{1, 2, ..., 10\}$。

*   **已知参数 (根据边界条件固化)**
    *   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 我方机组 $g$ 在时段 $t$ 的中长期合约价格和电量。
    *   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 我方机组 $g$ 在时段 $t$ 的模拟实时市场价格和电量。
    *   $C_{g,n}^{seg}, C_g^{nl}, C_g^{su}$: 我方机组 $g$ 的分段成本、空载成本、启动成本 (数值已在`<机组信息>`中给定)。
    *   $Q_g^{eco,min}, Q_g^{max}$: 我方机组 $g$ 的经济下限和最大出力 (例如，对$g_1$，$Q_{g_1}^{max}=300$ MW)。
    *   $D_{j,t}$: 节点 $j$ 在时段 $t$ 的总负荷 (MW)。根据`<负荷信息>`，$D_{j,t} = D_t^{comp} + D_t^{npc} = D_t^{comp} + 2 \cdot D_t^{comp} = 3 \cdot D_t^{comp}$，其中 $D_t^{comp}$ 为给定的竞赛负荷曲线。
    *   $F_l^{max}$: 断面 $l$ 的输电容量。$F_{'4-5'}^{max} = 600$ MW，其余为 $2000$ MW。
    *   $GSF_{l,j}$: 功率转移分布因子 (数值已在`<灵敏度信息>`中给定)。
    *   $Loc_i$: 机组 $i$ 所在的节点编号。$Loc_{g_1}=4, Loc_{g_2}=4, Loc_{g_3}=5$。
    *   $\Delta t$: 时段时长, 0.25小时。
    *   $P_{i,t,n}^{DA,bid,opp}, Q_{i,t,n}^{DA,bid,opp}$: **所有对手机组** ($i \in \mathcal{G}^{comp} \cup \mathcal{G}^{npc}$) 的日前市场报价。
        *   对于竞赛对手 ($i \in \mathcal{G}^{comp}$)，其报价行为与我方类似，可假设其按边际成本报价：$P_{i,t,n}^{DA,bid,opp} = C_{i,n}^{seg}$。
        *   对于非竞赛机组 ($i \in \mathcal{G}^{npc}$)，其报价为成本叠加随机扰动，在优化前可视为已知参数。
        *   所有对手机组申报电量为其最大出力：$\sum_{n} Q_{i,t,n}^{DA,bid,opp} = Q_i^{max}$。
    *   $u_{g,0}=1, y_{g,0}=0, z_{g,0}=0$: 所有我方机组初始状态为开机。

*   **优化变量 (上层)**
    *   $P_{g,t,n}^{DA,bid}$: 我方机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格。
    *   $Q_{g,t,n}^{DA,bid}$: 我方机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量。
    *   $u_{g,t}, y_{g,t}, z_{g,t}$: 我方机组 $g$ 的运行、启动、停机状态 (二进制)。

*   **中间变量 (下层及关联变量)**
    *   $Q_{i,t,n}^{DA,clear}$: 所有机组 $i$ 在时段 $t$ 第 $n$ 段的出清电量 (MW)。
    *   $Q_{i,t}^{DA,clear}$: 所有机组 $i$ 在时段 $t$ 的总出清电量 (MW)。
    *   $P_{j,t}^{DA,clear}$: 节点 $j$ 在时段 $t$ 的出清电价 (LMP, 元/MWh)。
    *   $P_{g,t}^{DA,clear}$: 我方机组 $g$ 在时段 $t$ 的出清电价 (元/MWh)。

---

### **2. 目标函数 (简化后)**

最大化我方发电公司的总利润 $\Pi_{total}$。

$$
\max \Pi_{total} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}} \left[
\underbrace{P_{g,t}^{DA,clear} (Q_{i,t}^{DA,clear} \cdot \Delta t - Q_{g,t}^{LT}) + P_{g,t}^{LT} Q_{g,t}^{LT}}_{\text{日前与中长期合并结算}} +
\underbrace{P_{g,t}^{RT} (Q_{i,t}^{DA,clear} \cdot \Delta t - Q_{g,t}^{RT})}_{\text{实时差量结算}} -
\underbrace{\left( \left( \sum_{n \in \mathcal{N}_g} C_{g,n}^{seg} \cdot Q_{i,t,n}^{DA,clear} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)}_{\text{总发电成本}}
\right]
$$

**说明**：
*   原模型中的 $\Pi_{LT}$ 和 $\Pi_{DA}$ 已合并，更符合“金融交割、物理执行”的结算逻辑。
*   原模型中的我方计划出力 $q_{g,t}$ 和 $q_{g,t,n}$ 在此模型中被下层的出清结果 $Q_{g,t}^{DA,clear}$ 和 $Q_{g,t,n}^{DA,clear}$ 替代，因为发电成本是基于实际出清（发电）量计算的。
*   $Q_{i,t}^{DA,clear}$ 的单位是MW，乘以 $\Delta t$ (小时) 后变为MWh，与合约电量单位对齐。

---

### **3. 约束条件 (简化和对齐后)**

#### **上层约束 (我方决策约束)**

1.  **机组运行逻辑约束** (不变):
    $$ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ y_{g,t} + z_{g,t} \le 1 \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$

2.  **日前市场申报约束** (不变):
    $$ \sum_{n \in \mathcal{N}_g} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$
    $$ -200 \le P_{g,t,n}^{DA,bid} \le 1000 \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$
    $$ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \{1, ..., 9\} $$

3.  **移除的约束**:
    *   `机组物理约束`中的爬坡约束、最小开停机时间约束均被移除。
    *   `出力与成本计算约束`中的 $q_{g,t}$ 相关约束被移除，因为成本直接与出清结果 $Q_{g,t,n}^{DA,clear}$ 关联。
    *   `对手报价行为假设`已作为参数固化，不再是约束。

#### **下层约束 (市场出清模型)**

下层问题是输入所有机组报价，输出出清电量和电价的优化问题。

**下层目标函数：最小化系统总购电成本**
$$ \min \sum_{t \in \mathcal{T}} \left( \sum_{g \in \mathcal{G}} \sum_{n \in \mathcal{N}_g} P_{g,t,n}^{DA,bid} \cdot Q_{g,t,n}^{DA,clear} + \sum_{i \in \mathcal{I}\setminus\mathcal{G}} \sum_{n \in \mathcal{N}_i} P_{i,t,n}^{DA,bid,opp} \cdot Q_{i,t,n}^{DA,clear} \right) $$

**下层约束条件：**

4.  **系统功率平衡约束**:
    $$ \sum_{i \in \mathcal{I}} \left( \sum_{n \in \mathcal{N}_i} Q_{i,t,n}^{DA,clear} \right) = \sum_{j \in \mathcal{J}} D_{j,t} \quad \forall t \in \mathcal{T} \quad (\text{对偶变量: } \lambda_t) $$

5.  **机组分段出力上限约束**:
    $$ 0 \le Q_{g,t,n}^{DA,clear} \le Q_{g,t,n}^{DA,bid} \quad \forall g \in \mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_g $$
    $$ 0 \le Q_{i,t,n}^{DA,clear} \le Q_{i,t,n}^{DA,bid,opp} \quad \forall i \in \mathcal{I}\setminus\mathcal{G}, \forall t \in \mathcal{T}, \forall n \in \mathcal{N}_i $$

6.  **输电断面约束**:
    $$ -F_l^{max} \le \sum_{j \in \mathcal{J}} GSF_{l,j} \left( \sum_{i \in \mathcal{I}, Loc_i=j} \left( \sum_{n \in \mathcal{N}_i} Q_{i,t,n}^{DA,clear} \right) - D_{j,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L}, \forall t \in \mathcal{T} \quad (\text{对偶变量: } \mu_{l,t}^+, \mu_{l,t}^-) $$

7.  **节点电价定义**:
    $$ P_{j,t}^{DA,clear} = \lambda_t + \sum_{l \in \mathcal{L}} GSF_{l,j} (\mu_{l,t}^+ - \mu_{l,t}^-) \quad \forall j \in \mathcal{J}, \forall t \in \mathcal{T} $$

8.  **我方机组出清价格关联**:
    $$ P_{g,t}^{DA,clear} = P_{j,t}^{DA,clear} \quad \text{if } Loc_g = j, \forall g \in \mathcal{G}, \forall t \in \mathcal{T} $$

这个简化和对齐后的模型，将所有已知的边界条件（如机组参数、负荷数据、网络参数、对手行为假设）都作为具体参数代入，并移除了不必要的约束，使得模型更加清晰、具体，可以直接用于后续的求解（例如通过KKT条件将其转化为单层的MPEC问题）。
好的，作为专注于电力市场和数学优化问题的专家，我将根据您提供的数学优化模型和边界条件，编写相应的Python代码。

该模型是一个双层优化问题（Bilevel Optimization），上层是发电公司的利润最大化问题，下层是市场出清的社会福利最大化（或成本最小化）问题。为了使用Gurobi求解，需要将这个双层模型转换为单层的数学规划问题。一种标准方法是利用下层优化问题的KKT（Karush-Kuhn-Tucker）条件来替代下层问题本身，从而形成一个单层的MPEC（Mathematical Program with Equilibrium Constraints）问题。

以下代码将严格遵循您的要求，包含数据预处理、变量定义、约束定义、目标函数、求解、结果输出和绘图七个部分，并封装在一个函数中。

```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_bidding_strategy(boundary_conditions):
    """
    Solves the electricity market bidding strategy optimization problem.

    Args:
        boundary_conditions (dict): A dictionary containing all necessary data,
                                    such as units_info, load_profile, network_info, etc.

    Returns:
        dict: A dictionary containing the optimization results and model status.
    """

    # =============================================================================
    # 1. Data Preprocessing
    # =============================================================================
    print("Step 1: Preprocessing data...")

    # Time periods (96 intervals of 15 minutes)
    T = 96
    time_periods = range(T)
    dt = 0.25  # Time interval in hours

    # Extracting data from boundary_conditions
    my_units_info = boundary_conditions['my_units_info']
    opponent_units_info = boundary_conditions['opponent_units_info']
    load_profile = boundary_conditions['load_profile']
    network_info = boundary_conditions['network_info']
    
    # Combine all units for market clearing
    all_units_info = pd.concat([my_units_info, opponent_units_info], ignore_index=True)
    
    # Sets
    MY_UNITS = my_units_info.index.tolist()
    ALL_UNITS = all_units_info.index.tolist()
    OPP_UNITS = opponent_units_info.index.tolist()
    NODES = sorted(list(all_units_info['node'].unique()))
    LINES = network_info['lines'].index.tolist()
    SEGMENTS = range(10) # 10 segments for bidding

    # Parameters
    P_max = all_units_info['capacity'].to_dict()
    P_min = {i: 0 for i in ALL_UNITS} # Assuming min power is 0 for simplicity, can be adjusted
    C_nl = all_units_info['no_load_cost'].to_dict()
    C_su = all_units_info['startup_cost'].to_dict()
    C_seg = {i: all_units_info.loc[i, 'seg_cost'] for i in ALL_UNITS}
    Q_seg_max = {i: all_units_info.loc[i, 'seg_cap'] for i in ALL_UNITS}
    
    # Load data
    # Total load at each node j and time t
    D_jt = {}
    for j in NODES:
        # Competition load + Non-competition load (2 * competition load)
        factor = 3.0 if j in load_profile['nodes'] else 0
        for t in time_periods:
            D_jt[j, t] = load_profile['load'][t] * factor / len(load_profile['nodes'])

    # Network parameters
    GSF = network_info['gsf']
    F_max = network_info['lines']['limit'].to_dict()
    
    # Unit locations
    unit_location = all_units_info['node'].to_dict()
    
    # Big-M for complementarity constraints
    M = 1e5

    # =============================================================================
    # 2. Define Model and Variables
    # =============================================================================
    print("Step 2: Defining model and variables...")
    
    model = gp.Model("BilevelBiddingStrategy")

    # --- Upper-level variables (My decisions) ---
    p_bid = model.addVars(MY_UNITS, time_periods, SEGMENTS, lb=-200, ub=1000, name="P_bid")
    q_bid = model.addVars(MY_UNITS, time_periods, SEGMENTS, lb=0, name="Q_bid")
    u = model.addVars(MY_UNITS, time_periods, vtype=GRB.BINARY, name="u")
    y = model.addVars(MY_UNITS, time_periods, vtype=GRB.BINARY, name="y") # Startup
    z = model.addVars(MY_UNITS, time_periods, vtype=GRB.BINARY, name="z") # Shutdown

    # --- Lower-level variables (Market clearing results) ---
    q_clear = model.addVars(ALL_UNITS, time_periods, SEGMENTS, lb=0, name="Q_clear")
    
    # --- Lower-level dual variables (for KKT conditions) ---
    lambda_ = model.addVars(time_periods, lb=-GRB.INFINITY, name="lambda_") # Power balance dual
    mu_pos = model.addVars(LINES, time_periods, lb=0, name="mu_pos") # Line limit dual (+)
    mu_neg = model.addVars(LINES, time_periods, lb=0, name="mu_neg") # Line limit dual (-)
    nu = model.addVars(ALL_UNITS, time_periods, SEGMENTS, lb=0, name="nu") # Bid quantity limit dual

    # --- Helper variables ---
    # Total cleared power for each unit
    Q_total_clear = model.addVars(ALL_UNITS, time_periods, name="Q_total_clear")
    # Node prices (LMP)
    lmp = model.addVars(NODES, time_periods, lb=-GRB.INFINITY, name="LMP")

    # =============================================================================
    # 3. Define Constraints
    # =============================================================================
    print("Step 3: Defining constraints...")

    # --- A. Upper-level constraints (My bidding rules) ---
    
    # Unit commitment logic
    for g in MY_UNITS:
        # Initial state: u_g,-1 = 1 (already running)
        model.addConstr(u[g, 0] - 1 == y[g, 0] - z[g, 0], name=f"uc_logic_init_{g}")
        for t in time_periods[1:]:
            model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
        for t in time_periods:
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"startup_shutdown_excl_{g}_{t}")

    # Bidding constraints
    for g in MY_UNITS:
        for t in time_periods:
            # Total bid quantity equals max capacity if unit is on
            model.addConstr(gp.quicksum(q_bid[g, t, n] for n in SEGMENTS) == P_max[g] * u[g, t], name=f"q_bid_total_{g}_{t}")
            # Bid prices must be non-decreasing
            for n in SEGMENTS[:-1]:
                model.addConstr(p_bid[g, t, n] <= p_bid[g, t, n+1], name=f"p_bid_monotonic_{g}_{t}_{n}")
            # Link my bid quantities to the fixed segment capacities
            for n in SEGMENTS:
                 model.addConstr(q_bid[g, t, n] == Q_seg_max[g][n] * u[g, t], name=f"q_bid_link_{g}_{t}_{n}")


    # --- B. KKT Conditions of the Lower-level Problem ---
    
    # Helper constraint for total cleared power
    for i in ALL_UNITS:
        for t in time_periods:
            model.addConstr(Q_total_clear[i, t] == gp.quicksum(q_clear[i, t, n] for n in SEGMENTS), name=f"q_total_clear_{i}_{t}")

    # 1. Stationarity Conditions (derivative of Lagrangian w.r.t. q_clear = 0)
    for t in time_periods:
        # For my units
        for g in MY_UNITS:
            for n in SEGMENTS:
                # Bid price from my decision variables
                bid_price = p_bid[g, t, n]
                # Sum of GSF terms for the unit's node
                gsf_sum = gp.quicksum(GSF.loc[l, f"节点{unit_location[g]}"] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
                model.addConstr(bid_price - lambda_[t] - gsf_sum - nu[g, t, n] <= 0, name=f"kkt_stationarity_my_{g}_{t}_{n}_leq")
                model.addConstr(bid_price - lambda_[t] - gsf_sum - nu[g, t, n] >= 0, name=f"kkt_stationarity_my_{g}_{t}_{n}_geq")

        # For opponent units
        for i in OPP_UNITS:
            for n in SEGMENTS:
                # Bid price is a fixed parameter for opponents
                bid_price = C_seg[i][n] # Assuming opponents bid at cost
                gsf_sum = gp.quicksum(GSF.loc[l, f"节点{unit_location[i]}"] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
                model.addConstr(bid_price - lambda_[t] - gsf_sum - nu[i, t, n] <= 0, name=f"kkt_stationarity_opp_{i}_{t}_{n}_leq")
                model.addConstr(bid_price - lambda_[t] - gsf_sum - nu[i, t, n] >= 0, name=f"kkt_stationarity_opp_{i}_{t}_{n}_geq")

    # 2. Primal Feasibility
    # 2a. Power balance
    for t in time_periods:
        total_generation = gp.quicksum(Q_total_clear[i, t] for i in ALL_UNITS)
        total_load = gp.quicksum(D_jt[j, t] for j in NODES)
        model.addConstr(total_generation == total_load, name=f"power_balance_{t}")

    # 2b. Transmission constraints
    for l in LINES:
        for t in time_periods:
            flow = gp.quicksum(GSF.loc[l, f"节点{j}"] * (gp.quicksum(Q_total_clear[i, t] for i in ALL_UNITS if unit_location[i] == j) - D_jt[j, t]) for j in NODES)
            model.addConstr(flow <= F_max[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(flow >= -F_max[l], name=f"line_limit_neg_{l}_{t}")

    # 2c. Generation limits
    for t in time_periods:
        # My units
        for g in MY_UNITS:
            for n in SEGMENTS:
                model.addConstr(q_clear[g, t, n] <= q_bid[g, t, n], name=f"gen_limit_my_{g}_{t}_{n}")
        # Opponent units (assuming they bid their max capacity)
        for i in OPP_UNITS:
            for n in SEGMENTS:
                 model.addConstr(q_clear[i, t, n] <= Q_seg_max[i][n], name=f"gen_limit_opp_{i}_{t}_{n}")

    # 3. Dual Feasibility (already incorporated in variable definitions, e.g., mu >= 0)

    # 4. Complementarity Slackness (linearized using Big-M)
    for t in time_periods:
        # For line limits
        for l in LINES:
            flow = gp.quicksum(GSF.loc[l, f"节点{j}"] * (gp.quicksum(Q_total_clear[i, t] for i in ALL_UNITS if unit_location[i] == j) - D_jt[j, t]) for j in NODES)
            # mu_pos * (F_max - flow) = 0
            model.addConstr(F_max[l] - flow <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"comp_slack_mu_pos_a_{l}_{t}")
            model.addConstr(mu_pos[l, t] <= M * model.getVarByName(f"comp_slack_mu_pos_a_{l}_{t}.b"), name=f"comp_slack_mu_pos_b_{l}_{t}")
            # mu_neg * (F_max + flow) = 0
            model.addConstr(F_max[l] + flow <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"comp_slack_mu_neg_a_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * model.getVarByName(f"comp_slack_mu_neg_a_{l}_{t}.b"), name=f"comp_slack_mu_neg_b_{l}_{t}")

        # For generation limits
        # My units
        for g in MY_UNITS:
            for n in SEGMENTS:
                # nu * (q_bid - q_clear) = 0
                model.addConstr(q_bid[g, t, n] - q_clear[g, t, n] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"comp_slack_nu_my_a_{g}_{t}_{n}")
                model.addConstr(nu[g, t, n] <= M * model.getVarByName(f"comp_slack_nu_my_a_{g}_{t}_{n}.b"), name=f"comp_slack_nu_my_b_{g}_{t}_{n}")
        # Opponent units
        for i in OPP_UNITS:
            for n in SEGMENTS:
                model.addConstr(Q_seg_max[i][n] - q_clear[i, t, n] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"comp_slack_nu_opp_a_{i}_{t}_{n}")
                model.addConstr(nu[i, t, n] <= M * model.getVarByName(f"comp_slack_nu_opp_a_{i}_{t}_{n}.b"), name=f"comp_slack_nu_opp_b_{i}_{t}_{n}")

    # --- C. Linking variables ---
    # Define LMP based on duals
    for j in NODES:
        for t in time_periods:
            gsf_sum = gp.quicksum(GSF.loc[l, f"节点{j}"] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
            model.addConstr(lmp[j, t] == lambda_[t] + gsf_sum, name=f"lmp_def_{j}_{t}")

    # =============================================================================
    # 4. Define Objective Function
    # =============================================================================
    print("Step 4: Defining the objective function...")
    
    total_profit = gp.LinExpr()
    for t in time_periods:
        for g in MY_UNITS:
            # Revenue
            g_node = unit_location[g]
            revenue = lmp[g_node, t] * Q_total_clear[g, t] * dt
            
            # Cost
            generation_cost = gp.quicksum(C_seg[g][n] * q_clear[g, t, n] for n in SEGMENTS) * dt
            no_load_cost = C_nl[g] * u[g, t] * dt
            startup_cost = C_su[g] * y[g, t]
            
            total_profit += revenue - (generation_cost + no_load_cost + startup_cost)

    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. Solve the Model
    # =============================================================================
    print("Step 5: Solving the optimization model...")
    
    # Set Gurobi parameters for MPEC
    model.setParam('MIPGap', 0.05) # Set a reasonable MIP gap
    model.setParam('TimeLimit', 600) # Set a time limit of 10 minutes
    model.setParam('NonConvex', 2) # To handle complementarity if not linearized
    
    model.optimize()

    # =============================================================================
    # 6. Result Output
    # =============================================================================
    print("Step 6: Outputting results...")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"\nOptimization finished with status: {model.status}")
        print(f"Total Profit: {model.ObjVal:.2f}")
        
        results['status'] = model.status
        results['profit'] = model.ObjVal
        
        # Store results in DataFrames
        my_units_names = my_units_info['name'].to_dict()
        
        # Bidding results
        bids_data = []
        for t in time_periods:
            for g in MY_UNITS:
                for n in SEGMENTS:
                    bids_data.append({
                        'time': t,
                        'unit': my_units_names[g],
                        'segment': n,
                        'p_bid': p_bid[g, t, n].X,
                        'q_bid': q_bid[g, t, n].X
                    })
        results['bids'] = pd.DataFrame(bids_data)
        
        # Clearing results
        clearing_data = []
        for t in time_periods:
            for g in MY_UNITS:
                clearing_data.append({
                    'time': t,
                    'unit': my_units_names[g],
                    'q_clear': Q_total_clear[g, t].X,
                    'lmp': lmp[unit_location[g], t].X,
                    'revenue': lmp[unit_location[g], t].X * Q_total_clear[g, t].X * dt,
                    'status': u[g, t].X
                })
        results['clearing'] = pd.DataFrame(clearing_data)
        
        # LMP results
        lmp_data = []
        for t in time_periods:
            for j in NODES:
                lmp_data.append({'time': t, 'node': j, 'lmp': lmp[j, t].X})
        results['lmp'] = pd.DataFrame(lmp_data)

    else:
        print(f"Optimization failed with status code: {model.status}")
        results['status'] = model.status

    return results

# =============================================================================
# 7. Plotting Function
# =============================================================================
def plot_results(results, boundary_conditions):
    """
    Visualizes the optimization results.
    """
    print("Step 7: Plotting results...")
    
    if 'clearing' not in results:
        print("No results to plot.")
        return

    clearing_df = results['clearing']
    lmp_df = results['lmp']
    my_units_names = boundary_conditions['my_units_info']['name'].tolist()
    
    # Create a time index for plotting
    time_index = pd.to_datetime(boundary_conditions['load_profile']['time'], format='%H:%M').dt.time
    time_stamps = [f"{t//4:02d}:{t%4*15:02d}" for t in range(96)]


    fig, axs = plt.subplots(3, 1, figsize=(15, 18), sharex=True)
    
    # --- Plot 1: My Units' Cleared Power ---
    ax1 = axs[0]
    for unit_name in my_units_names:
        unit_data = clearing_df[clearing_df['unit'] == unit_name]
        ax1.plot(unit_data['time'], unit_data['q_clear'], label=f'Cleared Power - {unit_name}')
    
    ax1.set_ylabel('Cleared Power (MW)')
    ax1.set_title('My Generation Units - Cleared Power Profile')
    ax1.legend()
    ax1.grid(True)

    # --- Plot 2: Locational Marginal Prices (LMP) ---
    ax2 = axs[1]
    my_nodes = sorted(list(boundary_conditions['my_units_info']['node'].unique()))
    for node in my_nodes:
        node_lmp = lmp_df[lmp_df['node'] == node]
        ax2.plot(node_lmp['time'], node_lmp['lmp'], label=f'LMP at Node {node}')
        
    ax2.set_ylabel('Price (Yuan/MWh)')
    ax2.set_title('Locational Marginal Prices (LMP) at My Units\' Nodes')
    ax2.legend()
    ax2.grid(True)

    # --- Plot 3: Bidding Curve for a specific unit and time ---
    ax3 = axs[2]
    bids_df = results['bids']
    # Plot for the first unit at a peak load hour (e.g., t=42, which is 10:30)
    t_plot = 42 
    unit_to_plot = my_units_names[0]
    
    bid_data_plot = bids_df[(bids_df['unit'] == unit_to_plot) & (bids_df['time'] == t_plot)].sort_values('segment')
    
    prices = bid_data_plot['p_bid'].tolist()
    quantities = bid_data_plot['q_bid'].cumsum().tolist()
    
    # Add the starting point (0, price_of_first_segment)
    prices.insert(0, prices[0])
    quantities.insert(0, 0)
    
    ax3.step(quantities, prices, where='post', label=f'Bid Curve for {unit_to_plot} at t={time_stamps[t_plot]}')
    
    # Add LMP line
    unit_node = boundary_conditions['my_units_info'][boundary_conditions['my_units_info']['name'] == unit_to_plot]['node'].iloc[0]
    lmp_at_t = lmp_df[(lmp_df['node'] == unit_node) & (lmp_df['time'] == t_plot)]['lmp'].iloc[0]
    ax3.axhline(y=lmp_at_t, color='r', linestyle='--', label=f'LMP at Node {unit_node} = {lmp_at_t:.2f}')
    
    ax3.set_xlabel('Cumulative Quantity (MW)')
    ax3.set_ylabel('Bid Price (Yuan/MWh)')
    ax3.set_title(f'Example Day-Ahead Bid Curve')
    ax3.legend()
    ax3.grid(True)

    # Common x-axis formatting
    plt.xticks(range(0, 97, 8), [time_stamps[i] for i in range(0, 97, 8)], rotation=45)
    plt.xlabel('Time of Day')
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # =============================================================================
    # Define Boundary Conditions as Input
    # This part would typically be loaded from external files (e.g., CSV, Excel)
    # =============================================================================
    
    # --- My Units (Player at Node 4) ---
    my_units_data = {
        'name': ['MyCoal_300', 'MyCoal_600', 'MyGas_100'],
        'type': ['Coal', 'Coal', 'Gas'],
        'node': [4, 4, 5],
        'capacity': [300, 600, 100],
        'no_load_cost': [80, 100, 50],
        'startup_cost': [450000, 600000, 50000],
        'seg_cost': [
            [280, 300, 320, 340, 360, 380, 400, 420, 440, 460], # 300MW Coal
            [230, 250, 270, 290, 310, 330, 350, 370, 390, 410], # 600MW Coal
            [550, 570, 590, 610, 630, 650, 670, 690, 710, 730]  # 100MW Gas
        ],
        'seg_cap': [
            [150, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67],
            [300, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33],
            [50, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56]
        ]
    }
    my_units_info = pd.DataFrame(my_units_data)

    # --- Opponent Units (Simplified) ---
    # 4 other competitors + 35 non-competitors
    # For simplicity, we create representative opponent units.
    # A more detailed model would list all 47 units.
    opp_units_data = {
        'name': [
            'Comp1_C300', 'Comp1_C600', 'Comp2_C300', 'Comp2_C600', 'Comp3_C300', 'Comp3_C600', 'Comp4_C300', 'Comp4_C600', # Competitors
            'Comp1_G100', 'Comp2_G100', 'Comp3_G100', 'Comp4_G100',
            'NPC_C300_1', 'NPC_C600_1', 'NPC_G100_1' # Representative Non-Competitors
        ],
        'type': ['Coal', 'Coal', 'Coal', 'Coal', 'Coal', 'Coal', 'Coal', 'Coal', 'Gas', 'Gas', 'Gas', 'Gas', 'Coal', 'Coal', 'Gas'],
        'node': [1, 1, 2, 2, 2, 2, 3, 3, 5, 5, 5, 5, 1, 2, 3], # Simplified locations
        'capacity': [300, 600, 300, 600, 300, 600, 300, 600, 100, 100, 100, 100, 300*10, 600*10, 100*5], # Aggregated NPC units
        'no_load_cost': [80, 100, 80, 100, 80, 100, 80, 100, 50, 50, 50, 50, 80, 100, 50],
        'startup_cost': [450000, 600000, 450000, 600000, 450000, 600000, 450000, 600000, 50000, 50000, 50000, 50000, 450000, 600000, 50000],
        'seg_cost': [
            [c*1.05 for c in my_units_data['seg_cost'][0]], [c*1.05 for c in my_units_data['seg_cost'][1]],
            [c*1.05 for c in my_units_data['seg_cost'][0]], [c*1.05 for c in my_units_data['seg_cost'][1]],
            [c*1.05 for c in my_units_data['seg_cost'][0]], [c*1.05 for c in my_units_data['seg_cost'][1]],
            [c*1.05 for c in my_units_data['seg_cost'][0]], [c*1.05 for c in my_units_data['seg_cost'][1]],
            [c*1.05 for c in my_units_data['seg_cost'][2]], [c*1.05 for c in my_units_data['seg_cost'][2]],
            [c*1.05 for c in my_units_data['seg_cost'][2]], [c*1.05 for c in my_units_data['seg_cost'][2]],
            [c*1.1 for c in my_units_data['seg_cost'][0]], [c*1.1 for c in my_units_data['seg_cost'][1]], [c*1.1 for c in my_units_data['seg_cost'][2]]
        ],
        'seg_cap': [
            my_units_data['seg_cap'][0], my_units_data['seg_cap'][1], my_units_data['seg_cap'][0], my_units_data['seg_cap'][1],
            my_units_data['seg_cap'][0], my_units_data['seg_cap'][1], my_units_data['seg_cap'][0], my_units_data['seg_cap'][1],
            my_units_data['seg_cap'][2], my_units_data['seg_cap'][2], my_units_data['seg_cap'][2], my_units_data['seg_cap'][2],
            [c*10 for c in my_units_data['seg_cap'][0]], [c*10 for c in my_units_data['seg_cap'][1]], [c*5 for c in my_units_data['seg_cap'][2]]
        ]
    }
    opponent_units_info = pd.DataFrame(opp_units_data)

    # --- Load Profile ---
    load_data = {
        'time': ['0:15', '0:30', '0:45', '1:00', '1:15', '1:30', '1:45', '2:00', '2:15', '2:30', '2:45', '3:00', '3:15', '3:30', '3:45', '4:00', '4:15', '4:30', '4:45', '5:00', '5:15', '5:30', '5:45', '6:00', '6:15', '6:30', '6:45', '7:00', '7:15', '7:30', '7:45', '8:00', '8:15', '8:30', '8:45', '9:00', '9:15', '9:30', '9:45', '10:00', '10:15', '10:30', '10:45', '11:00', '11:15', '11:30', '11:45', '12:00', '12:15', '12:30', '12:45', '13:00', '13:15', '13:30', '13:45', '14:00', '14:15', '14:30', '14:45', '15:00', '15:15', '15:30', '15:45', '16:00', '16:15', '16:30', '16:45', '17:00', '17:15', '17:30', '17:45', '18:00', '18:15', '18:30', '18:45', '19:00', '19:15', '19:30', '19:45', '20:00', '20:15', '20:30', '20:45', '21:00', '21:15', '21:30', '21:45', '22:00', '22:15', '22:30', '22:45', '23:00', '23:15', '23:30', '23:45', '0:00'],
        'load': [797.1276, 793.894, 786.5441, 774.7282, 771.7163, 764.1612, 755.2444, 757.24, 750.6881, 746.6748, 743.7327, 740.6529, 738.7653, 735.6136, 739.1668, 736.0828, 734.3405, 736.9103, 736.2777, 738.1591, 743.4193, 751.6267, 760.6268, 766.8515, 786.4654, 799.9669, 825.3609, 846.731, 869.0839, 900.5043, 926.2074, 950.9055, 964.6518, 981.7484, 989.1703, 988.0574, 993.7503, 995.5525, 998.9463, 995.712, 1000.257, 997.7708, 991.2205, 960.2665, 945.1954, 921.7768, 905.2902, 907.3183, 923.2239, 941.8349, 955.6689, 955.5683, 955.5588, 952.1439, 959.0636, 952.4401, 953.577, 958.952, 959.7296, 953.7838, 965.9529, 962.8362, 977.3198, 979.2609, 992.9179, 985.7811, 990.2856, 968.8051, 967.4703, 968.4291, 978.0475, 975.6211, 969.696, 971.2895, 966.944, 967.733, 962.0304, 951.7896, 955.1929, 942.8567, 944.5985, 939.5265, 940.9933, 933.0049, 930.7312, 920.7206, 911.1244, 904.355, 908.3428, 890.4441, 876.6101, 862.199, 844.1612, 826.3678, 816.5604, 803.965]
    }
    load_profile = {
        'nodes': [1, 2, 3, 4, 5],
        'time': load_data['time'][:-1], # Drop last 0:00
        'load': load_data['load'][:-1]
    }

    # --- Network Info ---
    gsf_data = {
        '断面/节点': ['断面1-2', '断面3-1', '断面4-1', '断面4-2', '断面4-3', '断面4-5'],
        '节点1': [0.365435, -0.48744, -0.14419, -0.36583, -0.48757, 0],
        '节点2': [-0.17845, -0.16137, -0.01784, -0.81848, -0.1616, 0],
        '节点3': [0.114856, 0.134451, -0.02017, -0.11501, -0.86251, 0],
        '节点4': [0.002083, -0.00255, 0.00474, -0.00211, -0.00274, 0],
        '节点5': [0, 0.003625, -0.00288, 0, 0.003655, -0.99645]
    }
    gsf_df = pd.DataFrame(gsf_data).set_index('断面/节点')
    
    lines_data = {
        'name': ['1-2', '1-3', '1-4', '2-4', '3-4', '4-5'],
        'limit': [2000, 2000, 2000, 2000, 2000, 600]
    }
    lines_df = pd.DataFrame(lines_data).set_index('name')
    # Match GSF index to lines_df index
    gsf_df.index = ['1-2', '1-3', '1-4', '2-4', '3-4', '4-5']

    network_info = {'gsf': gsf_df, 'lines': lines_df}

    # --- Bundle all boundary conditions ---
    boundary_conditions = {
        'my_units_info': my_units_info,
        'opponent_units_info': opponent_units_info,
        'load_profile': load_profile,
        'network_info': network_info
    }

    # --- Run the optimization and plotting ---
    final_results = solve_bidding_strategy(boundary_conditions)
    
    if final_results.get('status') in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        plot_results(final_results, boundary_conditions)

```
好的，作为专注于电力市场和数学优化的专家，我将为您构建相应的Python代码。

该代码将实现您提供的双层优化模型。为了使用Gurobi求解器处理这个双层问题，标准的做法是将其转化为一个单层的数学规划问题。这通常通过将下层优化问题（市场出清）替换为其KKT（Karush-Kuhn-Tucker）条件来实现。KKT条件包括原始可行性、对偶可行性和互补松弛条件。其中，互补松弛条件是非线性的，需要使用Big-M方法进行线性化，从而将整个模型转化为一个混合整数线性规划（MILP）问题。

以下是完整的Python代码，它被封装在一个函数中，并严格按照您要求的七个部分进行组织。

```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_bidding_strategy(boundary_conditions):
    """
    基于双层优化模型求解电力市场报价策略。

    Args:
        boundary_conditions (dict): 包含所有边界条件数据的字典。

    Returns:
        dict: 包含求解结果和图表的字典。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 时间参数
    T = 96  # 24小时，每15分钟一个点
    time_horizon = range(T)
    dt = 0.25  # 小时

    # 提取机组信息
    my_units_info = boundary_conditions['my_units']
    opp_units_info = boundary_conditions['opponent_units']
    all_units_info = my_units_info + opp_units_info
    
    # 集合定义
    MY_UNITS = [g['id'] for g in my_units_info]
    OPP_UNITS = [g['id'] for g in opp_units_info]
    ALL_UNITS = MY_UNITS + OPP_UNITS
    NODES = boundary_conditions['nodes']
    LINES = boundary_conditions['lines']
    N_SEGMENTS = 10 # 所有机组统一为10个报价段

    # 参数提取与处理
    # 将列表形式的机组信息转换为字典，方便按ID索引
    unit_params = {g['id']: g for g in all_units_info}
    for g_id in ALL_UNITS:
        unit_params[g_id]['seg_cost'] = np.array([s[1] for s in unit_params[g_id]['cost_segments']])
        unit_params[g_id]['seg_cap'] = np.array([s[0] for s in unit_params[g_id]['cost_segments']])
        unit_params[g_id]['p_min'] = unit_params[g_id]['seg_cap'][0] # 简化处理，最小经济出力等于第一段容量
        unit_params[g_id]['p_max'] = sum(unit_params[g_id]['seg_cap'])

    # 负荷数据
    load_data = boundary_conditions['load']
    total_load = {t: sum(load_data[j][t] for j in NODES) for t in time_horizon}

    # 断面和灵敏度数据
    line_limits = boundary_conditions['line_limits']
    gsf = boundary_conditions['gsf']

    # 补充模型中缺失的参数
    # 假设中长期和实时市场信息
    for g_id in MY_UNITS:
        unit_params[g_id]['p_lt'] = 0 # 假设无中长期合约
        unit_params[g_id]['price_lt'] = 0
        unit_params[g_id]['p_rt'] = 0 # 假设实时偏差为0
        unit_params[g_id]['price_rt'] = 300 # 假设实时市场平均价格

    # Big-M方法中的M值
    M = 1e5

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining variables...")
    
    model = gp.Model("BilevelBiddingStrategy")

    # --- 上层变量 (我方决策) ---
    # 报价决策
    p_bid = model.addVars(MY_UNITS, time_horizon, N_SEGMENTS, name="P_bid", lb=-200, ub=1000)
    
    # 机组运行状态 (简化模型，不考虑启停和爬坡，u=1)
    # u = model.addVars(MY_UNITS, time_horizon, vtype=GRB.BINARY, name="u")
    # y = model.addVars(MY_UNITS, time_horizon, vtype=GRB.BINARY, name="y")
    # z = model.addVars(MY_UNITS, time_horizon, vtype=GRB.BINARY, name="z")
    
    # 计划出力 (成本计算用)
    q_seg = model.addVars(MY_UNITS, time_horizon, N_SEGMENTS, name="q_seg")
    q_total = model.addVars(MY_UNITS, time_horizon, name="q_total")

    # --- 下层变量 (市场出清) ---
    # 所有机组各分段出清量
    q_clear_seg = model.addVars(ALL_UNITS, time_horizon, N_SEGMENTS, name="q_clear_seg")
    # 所有机组总出清量
    q_clear_total = model.addVars(ALL_UNITS, time_horizon, name="q_clear_total")

    # --- 下层对偶变量 (用于KKT条件) ---
    lambda_ = model.addVars(time_horizon, name="lambda", lb=-GRB.INFINITY) # 功率平衡约束
    mu = model.addVars(ALL_UNITS, time_horizon, N_SEGMENTS, name="mu") # 机组分段出力上限
    gamma_pos = model.addVars(LINES, time_horizon, name="gamma_pos") # 断面正向约束
    gamma_neg = model.addVars(LINES, time_horizon, name="gamma_neg") # 断面反向约束

    # --- KKT互补松弛线性化所需二元变量 ---
    z_mu = model.addVars(ALL_UNITS, time_horizon, N_SEGMENTS, vtype=GRB.BINARY, name="z_mu")
    z_gamma_pos = model.addVars(LINES, time_horizon, vtype=GRB.BINARY, name="z_gamma_pos")
    z_gamma_neg = model.addVars(LINES, time_horizon, vtype=GRB.BINARY, name="z_gamma_neg")

    # --- 辅助变量 ---
    # 节点电价LMP
    lmp = model.addVars(NODES, time_horizon, name="lmp", lb=-GRB.INFINITY)
    # 我方机组出清价格
    my_unit_lmp = model.addVars(MY_UNITS, time_horizon, name="my_unit_lmp", lb=-GRB.INFINITY)


    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    # --- 上层约束 (我方决策约束) ---
    # 报价单调性
    model.addConstrs((p_bid[g, t, n] <= p_bid[g, t, n + 1]
                      for g in MY_UNITS for t in time_horizon for n in range(N_SEGMENTS - 1)),
                     name="bid_monotonicity")

    # 计划出力与成本计算 (简化模型下，计划出力等于出清出力)
    model.addConstrs((q_total[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(N_SEGMENTS))
                      for g in MY_UNITS for t in time_horizon), name="my_total_q_calc")
    model.addConstrs((q_seg[g, t, n] <= unit_params[g]['seg_cap'][n]
                      for g in MY_UNITS for t in time_horizon for n in range(N_SEGMENTS)), name="my_seg_q_cap")
    # 关联计划出力与出清出力
    model.addConstrs((q_total[g, t] == q_clear_total[g, t]
                      for g in MY_UNITS for t in time_horizon), name="link_q_plan_clear")


    # --- 下层约束的KKT条件转化 ---
    # 对手机组报价假设 (按成本报价)
    opp_bid_prices = {
        (i, t, n): unit_params[i]['seg_cost'][n]
        for i in OPP_UNITS for t in time_horizon for n in range(N_SEGMENTS)
    }

    # KKT条件1: 下层问题的对偶可行性 (Dual Feasibility)
    # 这是由下层目标函数对各出清变量求导得到
    for t in time_horizon:
        for i in ALL_UNITS:
            node_j = unit_params[i]['node']
            # 节点注入对各断面的影响
            gsf_sum = gp.quicksum(gsf[l][node_j] * (gamma_pos[l, t] - gamma_neg[l, t]) for l in LINES)
            
            for n in range(N_SEGMENTS):
                bid_price = p_bid[i, t, n] if i in MY_UNITS else opp_bid_prices[i, t, n]
                model.addConstr(
                    bid_price - lambda_[t] - gsf_sum - mu[i, t, n] == 0,
                    name=f"KKT_dual_feasibility_{i}_{t}_{n}"
                )

    # KKT条件2: 下层问题的原始可行性 (Primal Feasibility)
    # 2a. 功率平衡
    model.addConstrs((gp.quicksum(q_clear_total[i, t] for i in ALL_UNITS) == total_load[t]
                      for t in time_horizon), name="power_balance")

    # 2b. 机组总出力与分段出力
    model.addConstrs((q_clear_total[i, t] == gp.quicksum(q_clear_seg[i, t, n] for n in range(N_SEGMENTS))
                      for i in ALL_UNITS for t in time_horizon), name="total_q_clear_calc")

    # 2c. 机组分段出力上限
    for t in time_horizon:
        for i in ALL_UNITS:
            for n in range(N_SEGMENTS):
                seg_capacity = unit_params[i]['seg_cap'][n]
                model.addConstr(q_clear_seg[i, t, n] <= seg_capacity, name=f"seg_q_clear_cap_upper_{i}_{t}_{n}")
                model.addConstr(q_clear_seg[i, t, n] >= 0, name=f"seg_q_clear_cap_lower_{i}_{t}_{n}")

    # 2d. 断面传输约束
    for t in time_horizon:
        for l in LINES:
            power_flow = gp.quicksum(gsf[l][j] * (
                gp.quicksum(q_clear_total[i, t] for i in ALL_UNITS if unit_params[i]['node'] == j) - load_data[j][t]
            ) for j in NODES)
            model.addConstr(power_flow <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(power_flow >= -line_limits[l], name=f"line_limit_neg_{l}_{t}")

    # KKT条件3: 互补松弛 (Complementary Slackness) - Big-M线性化
    # 3a. 机组分段出力上限的互补条件
    for t in time_horizon:
        for i in ALL_UNITS:
            for n in range(N_SEGMENTS):
                seg_capacity = unit_params[i]['seg_cap'][n]
                # mu[i,t,n] * (seg_capacity - q_clear_seg[i,t,n]) = 0
                model.addConstr(mu[i, t, n] <= M * z_mu[i, t, n], name=f"BigM_mu1_{i}_{t}_{n}")
                model.addConstr(seg_capacity - q_clear_seg[i, t, n] <= M * (1 - z_mu[i, t, n]), name=f"BigM_mu2_{i}_{t}_{n}")

    # 3b. 断面约束的互补条件
    for t in time_horizon:
        for l in LINES:
            power_flow = gp.quicksum(gsf[l][j] * (
                gp.quicksum(q_clear_total[i, t] for i in ALL_UNITS if unit_params[i]['node'] == j) - load_data[j][t]
            ) for j in NODES)
            
            # gamma_pos[l,t] * (line_limits[l] - power_flow) = 0
            model.addConstr(gamma_pos[l, t] <= M * z_gamma_pos[l, t], name=f"BigM_gamma_pos1_{l}_{t}")
            model.addConstr(line_limits[l] - power_flow <= M * (1 - z_gamma_pos[l, t]), name=f"BigM_gamma_pos2_{l}_{t}")

            # gamma_neg[l,t] * (line_limits[l] + power_flow) = 0
            model.addConstr(gamma_neg[l, t] <= M * z_gamma_neg[l, t], name=f"BigM_gamma_neg1_{l}_{t}")
            model.addConstr(line_limits[l] + power_flow <= M * (1 - z_gamma_neg[l, t]), name=f"BigM_gamma_neg2_{l}_{t}")

    # 辅助约束：定义LMP和我方机组出清价格
    for t in time_horizon:
        for j in NODES:
            gsf_sum = gp.quicksum(gsf[l][j] * (gamma_pos[l, t] - gamma_neg[l, t]) for l in LINES)
            model.addConstr(lmp[j, t] == lambda_[t] + gsf_sum, name=f"lmp_def_{j}_{t}")
    
    for t in time_horizon:
        for g in MY_UNITS:
            node_j = unit_params[g]['node']
            model.addConstr(my_unit_lmp[g, t] == lmp[node_j, t], name=f"my_unit_lmp_def_{g}_{t}")


    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining the objective function...")

    # 日前市场收益
    revenue_da = gp.quicksum(my_unit_lmp[g, t] * q_clear_total[g, t] * dt
                             for g in MY_UNITS for t in time_horizon)
    
    # 中长期合约结算 (假设为0)
    revenue_lt = gp.quicksum((unit_params[g]['price_lt'] - my_unit_lmp[g, t]) * unit_params[g]['p_lt']
                             for g in MY_UNITS for t in time_horizon)

    # 实时市场结算 (假设为0)
    revenue_rt = gp.quicksum(unit_params[g]['price_rt'] * (q_clear_total[g, t] - unit_params[g]['p_rt']) * dt
                             for g in MY_UNITS for t in time_horizon)

    # 总发电成本
    cost_var = gp.quicksum(unit_params[g]['seg_cost'][n] * q_seg[g, t, n] * dt
                           for g in MY_UNITS for t in time_horizon for n in range(N_SEGMENTS))
    # 简化模型，不考虑启停和空载成本
    # cost_nl = gp.quicksum(unit_params[g]['nl_cost'] * u[g, t] * dt for g in MY_UNITS for t in time_horizon)
    # cost_su = gp.quicksum(unit_params[g]['su_cost'] * y[g, t] for g in MY_UNITS for t in time_horizon)
    
    total_cost = cost_var # + cost_nl + cost_su

    # 目标：最大化总利润
    total_profit = revenue_da + revenue_lt + revenue_rt - total_cost
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the model...")
    
    # 设置Gurobi参数
    model.setParam('TimeLimit', 600) # 限制求解时间为600秒
    model.setParam('MIPGap', 0.01)   # 设置MIP gap为1%
    model.setParam('NonConvex', 2)   # 允许求解非凸二次目标或约束（虽然我们已线性化，但这是个好习惯）

    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Output Results)
    # =============================================================================
    print("6. Outputting results...")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Solve status: {model.status}")
        print(f"Objective value (Total Profit): {model.ObjVal:.2f}")

        # 提取关键结果
        results['status'] = 'Optimal' if model.status == GRB.OPTIMAL else 'Time Limit Reached'
        results['total_profit'] = model.ObjVal
        
        df_data = []
        for t in time_horizon:
            row = {'time_period': t}
            for g in MY_UNITS:
                row[f'{g}_bid_p1'] = p_bid[g, t, 0].X
                row[f'{g}_bid_p_last'] = p_bid[g, t, N_SEGMENTS-1].X
                row[f'{g}_cleared_q'] = q_clear_total[g, t].X
                row[f'{g}_lmp'] = my_unit_lmp[g, t].X
            for j in NODES:
                row[f'node_{j}_lmp'] = lmp[j, t].X
            df_data.append(row)
        
        results['dataframe'] = pd.DataFrame(df_data)
        print("\nResults DataFrame:")
        print(results['dataframe'].head())

    else:
        print(f"Optimization was stopped with status {model.status}")
        results['status'] = f'Error or Infeasible (Status Code: {model.status})'
        return results

    # =============================================================================
    # 7. 绘图 (Plotting)
    # =============================================================================
    print("7. Plotting results...")
    
    df = results['dataframe']
    time_index = pd.to_datetime(pd.date_range(start='2023-01-01', periods=T, freq='15min'))
    df.index = time_index

    # 图1: 我方机组中标电量与节点电价
    fig1, axes = plt.subplots(len(MY_UNITS), 1, figsize=(15, 5 * len(MY_UNITS)), sharex=True)
    if len(MY_UNITS) == 1: axes = [axes] # 保证axes是可迭代的
    
    for ax, g in zip(axes, MY_UNITS):
        ax.plot(df.index, df[f'{g}_cleared_q'], label=f'{g} Cleared Power (MW)', color='b', marker='.')
        ax.set_ylabel('Power (MW)', color='b')
        ax.tick_params(axis='y', labelcolor='b')
        ax.set_title(f'Cleared Power and Nodal Price for Unit {g}')
        
        ax2 = ax.twinx()
        ax2.plot(df.index, df[f'{g}_lmp'], label=f'{g} Nodal Price (LMP)', color='r', linestyle='--')
        ax2.set_ylabel('Price (Yuan/MWh)', color='r')
        ax2.tick_params(axis='y', labelcolor='r')
        
        lines, labels = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax2.legend(lines + lines2, labels + labels2, loc='upper left')

    fig1.tight_layout()
    plt.xlabel('Time')
    
    # 图2: 各节点LMP对比
    fig2, ax = plt.subplots(figsize=(15, 7))
    for j in NODES:
        ax.plot(df.index, df[f'node_{j}_lmp'], label=f'Node {j} LMP')
    ax.set_title('Nodal Price (LMP) Comparison Across All Nodes')
    ax.set_xlabel('Time')
    ax.set_ylabel('Price (Yuan/MWh)')
    ax.legend()
    ax.grid(True)

    # 设置x轴格式
    for fig in [fig1, fig2]:
        for ax in fig.get_axes():
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
            ax.xaxis.set_major_locator(mdates.HourLocator(interval=3))
            plt.setp(ax.get_xticklabels(), rotation=45, ha="right")

    results['plot_power_and_lmp'] = fig1
    results['plot_lmp_comparison'] = fig2
    
    # plt.show() # 在脚本运行时取消注释以显示图像

    return results


if __name__ == '__main__':
    # =============================================================================
    # 模拟边界条件输入
    # =============================================================================
    # 定义机组成本分段函数
    def create_cost_segments(p_max, base_cost, steps=10):
        segments = []
        capacity_per_step = p_max / steps
        for i in range(steps):
            segments.append((capacity_per_step, base_cost + i * 20))
        return segments

    # 我方机组 (节点4和节点5)
    my_units_data = [
        {'id': 'MyCoal300', 'type': 'coal', 'node': 4, 'p_max': 300, 'nl_cost': 80, 'su_cost': 450000,
         'cost_segments': create_cost_segments(300, 280)},
        {'id': 'MyCoal600', 'type': 'coal', 'node': 4, 'p_max': 600, 'nl_cost': 100, 'su_cost': 600000,
         'cost_segments': create_cost_segments(600, 230)},
        {'id': 'MyGas100', 'type': 'gas', 'node': 5, 'p_max': 100, 'nl_cost': 50, 'su_cost': 50000,
         'cost_segments': create_cost_segments(100, 550)}
    ]

    # 对手机组 (简化表示)
    opponent_units_data = [
        # 节点1
        {'id': 'OppC1_1', 'type': 'coal', 'node': 1, 'p_max': 900, 'cost_segments': create_cost_segments(900, 250)},
        # 节点2
        {'id': 'OppC2_1', 'type': 'coal', 'node': 2, 'p_max': 1800, 'cost_segments': create_cost_segments(1800, 260)},
        # 节点3
        {'id': 'OppC3_1', 'type': 'coal', 'node': 3, 'p_max': 900, 'cost_segments': create_cost_segments(900, 255)},
        # 节点5
        {'id': 'OppG5_1', 'type': 'gas', 'node': 5, 'p_max': 400, 'cost_segments': create_cost_segments(400, 560)},
        # 非竞赛机组 (聚合表示)
        {'id': 'NonCompC1', 'type': 'coal', 'node': 1, 'p_max': 3010, 'cost_segments': create_cost_segments(3010, 280)},
        {'id': 'NonCompC2', 'type': 'coal', 'node': 2, 'p_max': 3910, 'cost_segments': create_cost_segments(3910, 285)},
        {'id': 'NonCompC3', 'type': 'coal', 'node': 3, 'p_max': 3120, 'cost_segments': create_cost_segments(3120, 290)},
        {'id': 'NonCompC4', 'type': 'coal', 'node': 4, 'p_max': 3010, 'cost_segments': create_cost_segments(3010, 295)},
        {'id': 'NonCompC5', 'type': 'coal', 'node': 5, 'p_max': 2000, 'cost_segments': create_cost_segments(2000, 300)},
    ]

    # 负荷数据
    load_curve_raw = [
        797.13, 793.89, 786.54, 774.73, 771.72, 764.16, 755.24, 757.24, 750.69, 746.67, 743.73, 740.65,
        738.77, 735.61, 739.17, 736.08, 734.34, 736.91, 736.28, 738.16, 743.42, 751.63, 760.63, 766.85,
        786.47, 799.97, 825.36, 846.73, 869.08, 900.50, 926.21, 950.91, 964.65, 981.75, 989.17, 988.06,
        993.75, 995.55, 998.95, 995.71, 1000.26, 997.77, 991.22, 960.27, 945.20, 921.78, 905.29, 907.32,
        923.22, 941.83, 955.67, 955.57, 955.56, 952.14, 959.06, 952.44, 953.58, 958.95, 959.73, 953.78,
        965.95, 962.84, 977.32, 979.26, 992.92, 985.78, 990.29, 968.81, 967.47, 968.43, 978.05, 975.62,
        969.70, 971.29, 966.94, 967.73, 962.03, 951.79, 955.19, 942.86, 944.60, 939.53, 940.99, 933.00,
        930.73, 920.72, 911.12, 904.36, 908.34, 890.44, 876.61, 862.20, 844.16, 826.37, 816.56, 803.97
    ]
    
    load_dict = {j: {t: 0 for t in range(96)} for j in range(1, 6)}
    for t in range(96):
        # 竞赛负荷1000MW，非竞赛2000MW，均匀分布
        total_node_load = load_curve_raw[t] * (1 + 2) 
        for j in range(1, 6):
            load_dict[j][t] = total_node_load / 5

    # 最终的边界条件字典
    boundary_conditions_input = {
        'my_units': my_units_data,
        'opponent_units': opponent_units_data,
        'nodes': list(range(1, 6)),
        'lines': ['1-2', '1-3', '1-4', '2-4', '3-4', '4-5'],
        'line_limits': {'1-2': 2000, '1-3': 2000, '1-4': 2000, '2-4': 2000, '3-4': 2000, '4-5': 600},
        'gsf': {
            # 断面/节点
            '1-2': {1: 0.365, 2: -0.178, 3: 0.115, 4: 0.002, 5: 0.0},
            '1-3': {1: 0.487, 2: 0.161, 3: -0.134, 4: 0.003, 5: -0.004}, # 3-1反向
            '1-4': {1: 0.144, 2: 0.018, 3: 0.020, 4: -0.005, 5: 0.003}, # 4-1反向
            '2-4': {1: 0.366, 2: 0.818, 3: 0.115, 4: -0.002, 5: 0.0}, # 4-2反向
            '3-4': {1: 0.488, 2: 0.162, 3: 0.863, 4: -0.003, 5: -0.004}, # 4-3反向
            '4-5': {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.996, 5: -0.996} # 5-4反向
        },
        'load': load_dict
    }

    # 调用函数求解
    final_results = solve_bidding_strategy(boundary_conditions_input)

    # 显示结果
    if final_results.get('status', '').startswith('Optimal') or final_results.get('status', '').startswith('Time Limit'):
        print("\n--- Final Results ---")
        print(f"Status: {final_results['status']}")
        print(f"Total Profit: {final_results['total_profit']:.2f}")
        print("DataFrame Head:")
        print(final_results['dataframe'].head())
        
        # 显示图像
        plt.show()

```
好的，作为一名专注于电力市场和数学优化问题的专家，我将根据您提供的数学模型和边界条件，为您编写相应的Python代码。

该模型是一个双层优化问题，上层是发电公司的利润最大化决策，下层是市场出清。直接求解双层优化问题非常复杂，因此，我们将采用一种标准方法：将下层的市场出清优化问题用其KKT（Karush-Kuhn-Tucker）条件来代替。这样，整个双层模型就被转换成一个单层的、但包含互补松弛条件的数学规划问题（MPEC），可以通过Gurobi等商业求解器进行求解。

以下是完整的Python代码实现，严格按照您的要求分为七个部分，并封装在一个函数中。

```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

def solve_bidding_strategy(boundary_conditions):
    """
    基于双层优化模型求解发电公司的最优报价策略。

    Args:
        boundary_conditions (dict): 包含所有边界条件数据的字典。
                                    - 'my_units': 我方机组信息
                                    - 'opponent_units': 对手机组信息
                                    - 'all_units': 所有机组信息
                                    - 'nodes': 节点负荷信息
                                    - 'transmission': 断面限值和灵敏度信息
                                    - 'load_curve': 竞赛负荷曲线
                                    - 'params': 其他参数如时间点数等
    Returns:
        dict: 包含求解结果的字典。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Preprocessing data...")

    # 从边界条件中提取数据
    my_units_info = boundary_conditions['my_units']
    opponent_units_info = boundary_conditions['opponent_units']
    all_units_info = boundary_conditions['all_units']
    nodes_info = boundary_conditions['nodes']
    transmission_info = boundary_conditions['transmission']
    load_curve = boundary_conditions['load_curve']
    params = boundary_conditions['params']

    # 集合定义
    T = range(params['T'])  # 时间点集合
    MY_UNITS = list(my_units_info.keys())
    OPPONENT_UNITS = list(opponent_units_info.keys())
    ALL_UNITS = list(all_units_info.keys())
    NODES = list(nodes_info.keys())
    LINES = list(transmission_info['limits'].keys())
    
    # 时间步长
    dt = 0.25  # 0.25 小时

    # 提取负荷数据
    total_load = {}
    for t in T:
        total_load[t] = sum(nodes_info[j]['non_comp_load_factor'] * load_curve[t] * 2 + \
                            nodes_info[j]['comp_load_factor'] * load_curve[t] for j in NODES)

    # 假设的中长期和实时市场数据 (根据实际情况填充)
    # 这里我们用随机数或合理假设进行填充
    np.random.seed(42)
    P_LT = {g: np.random.uniform(250, 350, params['T']) for g in MY_UNITS}
    Q_LT = {g: my_units_info[g]['capacity'] * 0.5 for g in MY_UNITS} # 假设签订50%容量的中长期合约
    P_RT = {g: np.random.uniform(200, 800, params['T']) for g in MY_UNITS}
    Q_RT = {g: np.zeros(params['T']) for g in MY_UNITS} # 假设实时市场偏差为0，简化模型

    # 对手机组报价策略 (假设按真实成本报价)
    P_bid_opp = {}
    Q_bid_opp = {}
    for i in OPPONENT_UNITS:
        unit_info = opponent_units_info[i]
        P_bid_opp[i] = {}
        Q_bid_opp[i] = {}
        for t in T:
            P_bid_opp[i][t] = [seg['cost'] for seg in unit_info['cost_segments']]
            Q_bid_opp[i][t] = [seg['mw'] for seg in unit_info['cost_segments']]

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining optimization model and variables...")
    
    model = gp.Model("Bilevel_Bidding_Strategy")

    # --- 上层变量 (我方决策) ---
    # 报价决策
    P_bid = model.addVars(MY_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="P_bid", lb=-200, ub=1000)
    
    # 机组运行状态 (补充信息说不考虑，但模型中有，这里保留以保持模型完整性)
    u = model.addVars(MY_UNITS, T, vtype=GRB.BINARY, name="u")
    y = model.addVars(MY_UNITS, T, vtype=GRB.BINARY, name="y")
    z = model.addVars(MY_UNITS, T, vtype=GRB.BINARY, name="z")

    # 计划出力
    q = model.addVars(MY_UNITS, T, vtype=GRB.CONTINUOUS, name="q")
    q_seg = model.addVars(MY_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="q_seg")

    # --- 下层变量 (市场出清结果) ---
    # 所有机组各分段出清电量
    Q_clear_seg = model.addVars(ALL_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="Q_clear_seg")
    # 所有机组总出清电量
    Q_clear = model.addVars(ALL_UNITS, T, vtype=GRB.CONTINUOUS, name="Q_clear")

    # --- 下层对偶变量 (用于KKT条件) ---
    lambda_ = model.addVars(T, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lambda") # 功率平衡约束对偶
    mu_pos = model.addVars(LINES, T, vtype=GRB.CONTINUOUS, name="mu_pos") # 断面约束对偶 (+)
    mu_neg = model.addVars(LINES, T, vtype=GRB.CONTINUOUS, name="mu_neg") # 断面约束对偶 (-)
    # 分段出力上限约束的对偶变量
    nu_my = model.addVars(MY_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="nu_my")
    nu_opp = model.addVars(OPPONENT_UNITS, T, 10, vtype=GRB.CONTINUOUS, name="nu_opp")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    # --- 上层约束 (我方机组) ---
    for g in MY_UNITS:
        unit_info = my_units_info[g]
        for t in T:
            # 初始状态 (t=0)
            u_prev = 1 if t == 0 else u[g, t-1]
            q_prev = unit_info['capacity'] * 0.8 if t == 0 else q[g, t-1] # 假设初始出力80%

            # 运行逻辑 (补充信息说不考虑，但模型中有，这里保留)
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"logic_on_off_{g}_{t}")
            
            # 物理约束 (出力上下限)
            model.addConstr(q[g, t] >= unit_info['p_min'] * u[g, t], name=f"pmin_{g}_{t}")
            model.addConstr(q[g, t] <= unit_info['capacity'] * u[g, t], name=f"pmax_{g}_{t}")
            
            # 出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(10)), name=f"q_seg_sum_{g}_{t}")
            for n in range(10):
                model.addConstr(q_seg[g, t, n] <= unit_info['cost_segments'][n]['mw'], name=f"q_seg_max_{g}_{t}_{n}")

            # 申报价格单调性
            for n in range(9):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_monotonic_{g}_{t}_{n}")

    # --- 下层KKT条件 (替换市场出清模型) ---
    M = 1e5 # 大M用于互补松弛条件线性化
    
    for t in T:
        # 1. 下层原问题约束 (Primal Feasibility)
        # 功率平衡
        model.addConstr(gp.quicksum(Q_clear[i, t] for i in ALL_UNITS) == total_load[t], name=f"power_balance_{t}")
        
        # 机组总出力与分段出力
        for i in ALL_UNITS:
            model.addConstr(Q_clear[i, t] == gp.quicksum(Q_clear_seg[i, t, n] for n in range(10)), name=f"q_clear_sum_{i}_{t}")

        # 分段出力上限
        for g in MY_UNITS:
            for n in range(10):
                # 我方机组的申报容量是其成本段容量
                model.addConstr(Q_clear_seg[g, t, n] <= my_units_info[g]['cost_segments'][n]['mw'], name=f"q_clear_seg_max_my_{g}_{t}_{n}")
        for i in OPPONENT_UNITS:
            for n in range(10):
                model.addConstr(Q_clear_seg[i, t, n] <= Q_bid_opp[i][t][n], name=f"q_clear_seg_max_opp_{i}_{t}_{n}")

        # 输电断面约束
        for l in LINES:
            line_info = transmission_info['limits'][l]
            gsf = transmission_info['gsf'][l]
            
            flow = gp.quicksum(gsf[j] * (gp.quicksum(Q_clear[i, t] for i in ALL_UNITS if all_units_info[i]['node'] == j) - \
                                         (nodes_info[j]['non_comp_load_factor'] * load_curve[t] * 2 + \
                                          nodes_info[j]['comp_load_factor'] * load_curve[t])) for j in NODES)
            
            model.addConstr(flow <= line_info, name=f"line_max_{l}_{t}")
            model.addConstr(flow >= -line_info, name=f"line_min_{l}_{t}")

        # 2. 对偶可行性 (Dual Feasibility)
        for i in ALL_UNITS:
            node_j = all_units_info[i]['node']
            lmp_expr = lambda_[t] + gp.quicksum(transmission_info['gsf'][l][node_j] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
            
            for n in range(10):
                if i in MY_UNITS:
                    # 拉格朗日函数对 Q_clear_seg[g,t,n] 的偏导 = 0
                    model.addConstr(P_bid[i, t, n] - lmp_expr + nu_my[i, t, n] >= 0, name=f"kkt_dual_my_{i}_{t}_{n}")
                else: # i in OPPONENT_UNITS
                    model.addConstr(P_bid_opp[i][t][n] - lmp_expr + nu_opp[i, t, n] >= 0, name=f"kkt_dual_opp_{i}_{t}_{n}")

        # 3. 互补松弛条件 (Complementary Slackness) - 使用大M法线性化
        # 断面约束
        for l in LINES:
            line_info = transmission_info['limits'][l]
            gsf = transmission_info['gsf'][l]
            flow = gp.quicksum(gsf[j] * (gp.quicksum(Q_clear[i, t] for i in ALL_UNITS if all_units_info[i]['node'] == j) - \
                                         (nodes_info[j]['non_comp_load_factor'] * load_curve[t] * 2 + \
                                          nodes_info[j]['comp_load_factor'] * load_curve[t])) for j in NODES)
            
            # mu_pos[l,t] * (F_l^max - flow) = 0
            model.addConstr(line_info - flow <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_mu_pos_1_{l}_{t}")
            model.addConstr(mu_pos[l, t] <= M * model.getVars()[-1], name=f"cs_mu_pos_2_{l}_{t}")
            
            # mu_neg[l,t] * (flow + F_l^max) = 0
            model.addConstr(flow + line_info <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_mu_neg_1_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * model.getVars()[-1], name=f"cs_mu_neg_2_{l}_{t}")

        # 分段出力上限约束
        for g in MY_UNITS:
            for n in range(10):
                # nu_my[g,t,n] * (Q_bid - Q_clear_seg) = 0
                q_bid_val = my_units_info[g]['cost_segments'][n]['mw']
                model.addConstr(q_bid_val - Q_clear_seg[g, t, n] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_nu_my_1_{g}_{t}_{n}")
                model.addConstr(nu_my[g, t, n] <= M * model.getVars()[-1], name=f"cs_nu_my_2_{g}_{t}_{n}")
        
        for i in OPPONENT_UNITS:
            for n in range(10):
                # nu_opp[i,t,n] * (Q_bid_opp - Q_clear_seg) = 0
                q_bid_val = Q_bid_opp[i][t][n]
                model.addConstr(q_bid_val - Q_clear_seg[i, t, n] <= M * (1 - model.addVar(vtype=GRB.BINARY)), name=f"cs_nu_opp_1_{i}_{t}_{n}")
                model.addConstr(nu_opp[i, t, n] <= M * model.getVars()[-1], name=f"cs_nu_opp_2_{i}_{t}_{n}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining the objective function...")

    # 计算各节点LMP
    lmp = {}
    for t in T:
        for j in NODES:
            lmp[j, t] = lambda_[t] + gp.quicksum(transmission_info['gsf'][l][j] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)

    # 计算我方机组出清价格
    P_clear_my = {}
    for g in MY_UNITS:
        node_j = my_units_info[g]['node']
        for t in T:
            P_clear_my[g, t] = lmp[node_j, t]

    # 各部分收益与成本
    pi_LT = gp.quicksum((P_LT[g][t] - P_clear_my[g, t]) * Q_LT[g] for g in MY_UNITS for t in T)
    pi_DA = gp.quicksum(P_clear_my[g, t] * Q_clear[g, t] for g in MY_UNITS for t in T)
    pi_RT = gp.quicksum(P_RT[g][t] * (Q_clear[g, t] - Q_RT[g][t]) for g in MY_UNITS for t in T)
    
    cost_var = gp.quicksum(gp.quicksum(my_units_info[g]['cost_segments'][n]['cost'] * q_seg[g, t, n] for n in range(10)) * dt for g in MY_UNITS for t in T)
    cost_nl = gp.quicksum(my_units_info[g]['no_load_cost'] * u[g, t] * dt for g in MY_UNITS for t in T)
    cost_su = gp.quicksum(my_units_info[g]['startup_cost'] * y[g, t] for g in MY_UNITS for t in T)
    
    total_cost = cost_var + cost_nl + cost_su
    
    # 总利润
    total_profit = pi_LT + pi_DA + pi_RT - total_cost
    
    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Solving the model...")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.01) # 设置1%的MIP gap
    model.setParam('TimeLimit', 600) # 设置10分钟求解时间限制
    model.setParam('NonConvex', 2) # 允许求解包含互补松弛条件的非凸二次模型
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Result Output)
    # =============================================================================
    print("6. Outputting results...")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Objective value (Total Profit): {model.ObjVal:.2f}")
        
        results['status'] = 'Success'
        results['total_profit'] = model.ObjVal
        
        # 提取关键结果
        results['my_bids'] = {}
        results['my_cleared_power'] = {}
        results['my_unit_status'] = {}
        results['lmp'] = {}

        for g in MY_UNITS:
            results['my_bids'][g] = pd.DataFrame([[P_bid[g, t, n].X for n in range(10)] for t in T])
            results['my_cleared_power'][g] = pd.Series([Q_clear[g, t].X for t in T])
            results['my_unit_status'][g] = pd.Series([u[g, t].X for t in T])

        lmp_df = pd.DataFrame(index=T, columns=NODES)
        for t in T:
            for j in NODES:
                lmp_df.loc[t, j] = lmp[j, t].getValue()
        results['lmp'] = lmp_df

        # 打印第一个机组在第一个时段的报价
        g_sample = MY_UNITS[0]
        print(f"\n--- Sample Result for Unit {g_sample} at t=0 ---")
        print("Bid Prices:")
        for n in range(10):
            print(f"  Segment {n+1}: {P_bid[g_sample, 0, n].X:.2f} Yuan/MWh")
        print(f"Total Cleared Power: {Q_clear[g_sample, 0].X:.2f} MW")
        print(f"Node {my_units_info[g_sample]['node']} LMP: {lmp[my_units_info[g_sample]['node'], 0].getValue():.2f} Yuan/MWh")

    else:
        print(f"Optimization failed with status: {model.status}")
        results['status'] = 'Failure'

    # =============================================================================
    # 7. 绘图 (Plotting)
    # =============================================================================
    if results['status'] == 'Success':
        print("7. Plotting results...")
        
        # 生成时间轴
        time_index = [datetime(2023, 1, 1, 0, 0) + timedelta(minutes=15*t) for t in T]

        # 图1: 我方机组中标电量 vs 所在节点电价
        fig, axes = plt.subplots(len(MY_UNITS), 1, figsize=(15, 5 * len(MY_UNITS)), sharex=True)
        if len(MY_UNITS) == 1: axes = [axes] # 保证axes是可迭代的
        
        for i, g in enumerate(MY_UNITS):
            ax1 = axes[i]
            ax2 = ax1.twinx()
            
            node_j = my_units_info[g]['node']
            
            # 绘制中标电量
            ax1.bar(time_index, results['my_cleared_power'][g], width=0.01, color='skyblue', label=f'Unit {g} Cleared Power (MW)')
            ax1.set_ylabel('Cleared Power (MW)', color='skyblue')
            ax1.tick_params(axis='y', labelcolor='skyblue')
            ax1.set_ylim(0, my_units_info[g]['capacity'] * 1.1)

            # 绘制节点电价
            ax2.plot(time_index, results['lmp'][node_j], color='red', linestyle='-', marker='.', markersize=3, label=f'Node {node_j} LMP (Yuan/MWh)')
            ax2.set_ylabel('LMP (Yuan/MWh)', color='red')
            ax2.tick_params(axis='y', labelcolor='red')
            
            ax1.set_title(f'Cleared Power and Nodal Price for Unit {g}')
            ax1.grid(True, linestyle='--', alpha=0.6)
            
        plt.xlabel('Time')
        fig.tight_layout()
        plt.show()

        # 图2: 所有节点电价对比
        plt.figure(figsize=(15, 7))
        for j in NODES:
            plt.plot(time_index, results['lmp'][j], label=f'Node {j} LMP', marker='.', markersize=2)
        
        plt.title('Locational Marginal Prices (LMP) at All Nodes')
        plt.xlabel('Time')
        plt.ylabel('LMP (Yuan/MWh)')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()

    return results

if __name__ == '__main__':
    # =============================================================================
    # 模拟边界条件输入
    # =============================================================================
    # 定义机组成本分段结构
    def create_cost_segments(capacity, costs):
        segments = []
        num_segments = len(costs)
        # 第一个分段特殊处理
        if capacity == 300:
            mw_per_seg = [150] + [16.67] * 9
        elif capacity == 600:
            mw_per_seg = [300] + [33.33] * 9
        elif capacity == 100:
            mw_per_seg = [50] + [5.56] * 9
        else: # 非竞赛机组的通用逻辑
            mw_per_seg = [capacity / num_segments] * num_segments

        for i in range(num_segments):
            segments.append({'mw': mw_per_seg[i], 'cost': costs[i]})
        return segments

    # 我方机组 (假设为节点4的发电公司)
    my_units_data = {
        'C4_1': {'type': 'coal', 'capacity': 300, 'node': 4, 'p_min': 150, 'no_load_cost': 80, 'startup_cost': 450000,
                 'cost_segments': create_cost_segments(300, [280, 300, 320, 340, 360, 380, 400, 420, 440, 460])},
        'C4_2': {'type': 'coal', 'capacity': 600, 'node': 4, 'p_min': 300, 'no_load_cost': 100, 'startup_cost': 600000,
                 'cost_segments': create_cost_segments(600, [230, 250, 270, 290, 310, 330, 350, 370, 390, 410])},
        'G4_1': {'type': 'gas', 'capacity': 100, 'node': 5, 'p_min': 50, 'no_load_cost': 50, 'startup_cost': 50000,
                 'cost_segments': create_cost_segments(100, [550, 570, 590, 610, 630, 650, 670, 690, 710, 730])}
    }

    # 对手机组 (4个对手)
    opponent_units_data = {}
    opp_nodes = {1:1, 2:2, 3:3, 5:2} # 队伍1在节点1，队伍2、5在节点2，队伍3在节点3
    for team_id in [1, 2, 3, 5]:
        node_id = opp_nodes[team_id]
        opponent_units_data[f'C{team_id}_1'] = {'type': 'coal', 'capacity': 300, 'node': node_id, 'p_min': 150, 'cost_segments': create_cost_segments(300, [280, 300, 320, 340, 360, 380, 400, 420, 440, 460])}
        opponent_units_data[f'C{team_id}_2'] = {'type': 'coal', 'capacity': 600, 'node': node_id, 'p_min': 300, 'cost_segments': create_cost_segments(600, [230, 250, 270, 290, 310, 330, 350, 370, 390, 410])}
        opponent_units_data[f'G{team_id}_1'] = {'type': 'gas', 'capacity': 100, 'node': 5, 'p_min': 50, 'cost_segments': create_cost_segments(100, [550, 570, 590, 610, 630, 650, 670, 690, 710, 730])}

    # 非竞赛机组 (简化表示)
    non_comp_units = {
        'NC_C1': {'type': 'coal', 'capacity': 3010, 'node': 1, 'p_min': 1500, 'cost_segments': create_cost_segments(3010, np.linspace(200, 400, 10))},
        'NC_C2': {'type': 'coal', 'capacity': 3910, 'node': 2, 'p_min': 1900, 'cost_segments': create_cost_segments(3910, np.linspace(200, 400, 10))},
        'NC_C3': {'type': 'coal', 'capacity': 3120, 'node': 3, 'p_min': 1500, 'cost_segments': create_cost_segments(3120, np.linspace(200, 400, 10))},
        'NC_C4': {'type': 'coal', 'capacity': 3010, 'node': 4, 'p_min': 1500, 'cost_segments': create_cost_segments(3010, np.linspace(200, 400, 10))},
        'NC_C5': {'type': 'coal', 'capacity': 2000, 'node': 5, 'p_min': 1000, 'cost_segments': create_cost_segments(2000, np.linspace(200, 400, 10))},
    }
    opponent_units_data.update(non_comp_units)
    
    all_units_data = {**my_units_data, **opponent_units_data}

    # 节点信息
    nodes_data = {
        1: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        2: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        3: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        4: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
        5: {'comp_load_factor': 1, 'non_comp_load_factor': 1},
    }

    # 断面信息
    transmission_data = {
        'limits': {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        'gsf': {
            '1-2': {1: 0.365435, 2: -0.17845, 3: 0.114856, 4: 0.002083, 5: 0},
            '3-1': {1: -0.48744, 2: -0.16137, 3: 0.134451, 4: -0.00255, 5: 0.003625},
            '4-1': {1: -0.14419, 2: -0.01784, 3: -0.02017, 4: 0.00474, 5: -0.00288},
            '4-2': {1: -0.36583, 2: -0.81848, 3: -0.11501, 4: -0.00211, 5: 0},
            '4-3': {1: -0.48757, 2: -0.1616, 3: -0.86251, 4: -0.00274, 5: 0.003655}, # Corrected typo from ..86251
            '4-5': {1: 0, 2: 0, 3: 0, 4: 0, 5: -0.99645}
        }
    }

    # 负荷曲线
    load_data = [
        797.1276, 793.894, 786.5441, 774.7282, 771.7163, 764.1612, 755.2444, 757.24,
        750.6881, 746.6748, 743.7327, 740.6529, 738.7653, 735.6136, 739.1668, 736.0828,
        734.3405, 736.9103, 736.2777, 738.1591, 743.4193, 751.6267, 760.6268, 766.8515,
        786.4654, 799.9669, 825.3609, 846.731, 869.0839, 900.5043, 926.2074, 950.9055,
        964.6518, 981.7484, 989.1703, 988.0574, 993.7503, 995.5525, 998.9463, 995.712,
        1000.257, 997.7708, 991.2205, 960.2665, 945.1954, 921.7768, 905.2902, 907.3183,
        923.2239, 941.8349, 955.6689, 955.5683, 955.5588, 952.1439, 959.0636, 952.4401,
        953.577, 958.952, 959.7296, 953.7838, 965.9529, 962.8362, 977.3198, 979.2609,
        992.9179, 985.7811, 990.2856, 968.8051, 967.4703, 968.4291, 978.0475, 975.6211,
        969.696, 971.2895, 966.944, 967.733, 962.0304, 951.7896, 955.1929, 942.8567,
        944.5985, 939.5265, 940.9933, 933.0049, 930.7312, 920.7206, 911.1244, 904.355,
        908.3428, 890.4441, 876.6101, 862.199, 844.1612, 826.3678, 816.5604, 803.965
    ]

    # 组合成最终的边界条件字典
    boundary_conditions_input = {
        'my_units': my_units_data,
        'opponent_units': opponent_units_data,
        'all_units': all_units_data,
        'nodes': nodes_data,
        'transmission': transmission_data,
        'load_curve': load_data,
        'params': {'T': 96}
    }

    # 调用主函数求解
    final_results = solve_bidding_strategy(boundary_conditions_input)

```
