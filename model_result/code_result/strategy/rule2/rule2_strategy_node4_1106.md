
好的，作为电力市场和数学优化专家，我将根据您提供的完整数学模型和简化条件，对模型中的边界条件进行简化，并输出一个更精炼、更符合当前问题设定的数学优化模型。

核心的简化思路源于以下几点关键信息：
1.  **对称博弈假设**：所有竞赛对手的报价行为与您相同。这意味着我们不再需要为每个对手单独建模，而是可以将他们的机组视为与您同类型机组的“克隆”，采用相同的决策变量。
2.  **非竞赛机组行为固定**：非竞赛机组按成本加随机扰动报价，其报价行为可视为已知参数，而非优化变量。
3.  **物理约束的大幅简化**：忽略了爬坡、最小开/停机时间等复杂的时序耦合约束，使得每个时间点 $t$ 的决策变得相对独立，极大地降低了模型的复杂度。

以下是简化后的数学优化模型：

---

### **简化后的交易策略数学优化模型**

### **1. 符号定义 (已简化和调整)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您公司拥有的机组集合, $g \in \mathcal{G}^{own}$ (位于节点4的2台燃煤机组，位于节点5的1台燃气机组)。
*   $\mathcal{G}^{comp}$: 市场中所有**竞赛对手**的机组集合, $c \in \mathcal{G}^{comp}$。
*   $\mathcal{G}^{non-comp}$: 市场中所有**非竞赛**机组的集合, $j \in \mathcal{G}^{non-comp}$。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{comp} \cup \mathcal{G}^{non-comp}$: 系统中所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L}$ (特别关注断面4-5)。
*   $Type(g)$: 机组 $g$ 的类型（例如，'300MW燃煤', '600MW燃煤', '100MW燃气'）。

#### **已知参数 (输入数据)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 的模拟实时市场价格与中标电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 第 $n$ 段的边际成本与容量上限。
*   $C_g^{nl}, C_g^{su}$: 您公司机组 $g$ 的空载成本与启动成本。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的经济出力下限与最大技术出力。
*   $U_{g,0}$: 您公司机组 $g$ 的初始开机状态 (仅用于计算 $t=1$ 时的启动成本)。
*   $C_{j,t}^{bid}$: **(新增)** 非竞赛机组 $j$ 在时段 $t$ 的预测报价 (元/MWh)。
*   $Q_j^{max}$: 非竞赛机组 $j$ 的最大出力。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限 (MW)，特别地，$F_{4-5}^{max} = 600$ MW。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子。
*   $Map(k)$: 机组 $k$ (任意机组) 所在的节点编号。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。

#### **优化变量 (决策变量)**

*   $Q_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量 (MW)。
*   $P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格 (元/MWh)。
*   $u_{g,t}, y_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机、启动状态 (二进制)。

#### **中间变量 (辅助表达)**

*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。
*   $q_{c,t}$: 竞赛对手机组 $c$ 在时段 $t$ 的预测出力 (MW)。
*   $q_{j,t}$: 非竞赛机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP) (元/MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (元/MWh)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (元/MWh)。

### **2. 约束条件**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $ (其中 $z_{g,t}$ 可被替换为 $y_{g,t} - u_{g,t} + u_{g,t-1}$)。为简化，仅保留启动变量：
    $ y_{g,t} \ge u_{g,t} - u_{g,t-1} $
2.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
3.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n \in \mathcal{N}_g} q_{g,t,n} $
4.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
5.  **申报电量与机组容量一致性**: $ \sum_{n \in \mathcal{N}_g} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
6.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
7.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} $

*(注：原约束4和5关于爬坡和最小开/停机时间的约束已被移除)*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

8.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{c \in \mathcal{G}^{comp}} q_{c,t} + \sum_{j \in \mathcal{G}^{non-comp}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
9.  **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{k \in \mathcal{G}, Map(k)=i} q_{k,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
10. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
11. **KKT最优性条件关联约束 (线性化)**:
    *   **对您公司机组 $g \in \mathcal{G}^{own}$**:
        $$ P_{g,t,n}^{DA,bid} \ge P_{Map(g),t}^{DA,clear} - M \cdot (1 - b_{g,t,n}) \quad \forall n $$
        $$ P_{g,t,n-1}^{DA,bid} \le P_{Map(g),t}^{DA,clear} + M \cdot b_{g,t,n} \quad \forall n > 1 $$
        (其中 $b_{g,t,n}$ 是辅助二进制变量，表示LMP落在哪一段报价；$M$ 是一个足够大的数)
    *   **对竞赛对手机组 $c \in \mathcal{G}^{comp}$ (对称性假设)**:
        对于与您机组 $g$ 同类型的竞赛机组 $c$ ($Type(c) = Type(g)$)，其出力 $q_{c,t}$ 与您的机组 $g$ 的出力 $q_{g,t}$ 相同。
        $$ q_{c,t} = q_{g,t} \quad \forall c \in \mathcal{G}^{comp}, g \in \mathcal{G}^{own} \text{ s.t. } Type(c) = Type(g) $$
    *   **对非竞赛机组 $j \in \mathcal{G}^{non-comp}$**:
        $$ \text{if } C_{j,t}^{bid} \le P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = Q_j^{max} $$
        $$ \text{if } C_{j,t}^{bid} > P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = 0 $$
        (这组条件同样需要使用辅助二进制变量和“大M”法进行线性化)

### **3. 目标函数**

最大化公司总利润 $\Pi_{total}$。

$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
\Pi_{g,t}^{Revenue} - C_{g,t}^{Cost}
\right]
$$

其中，

*   **机组 $g$ 在时段 $t$ 的总收入 ($\Pi_{g,t}^{Revenue}$)**:
    $$ \Pi_{g,t}^{Revenue} = (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) Q_{g,t}^{LT} + P_{Map(g),t}^{DA,clear} (q_{g,t} \Delta t) + P_{g,t}^{RT} (q_{g,t} \Delta t - Q_{g,t}^{RT}) $$

*   **机组 $g$ 在时段 $t$ 的总成本 ($C_{g,t}^{Cost}$)**:
    $$ C_{g,t}^{Cost} = \left( \sum_{n \in \mathcal{N}_g} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} $$

**Subject to:**

*   **约束 1-7**: 您公司机组的简化运行与申报约束。
*   **约束 8-11**: 市场出清模拟约束 (经过线性化处理)。
*   所有变量的类型和取值范围约束。

---

这个简化后的模型在保持了原模型核心思想（通过模拟市场出清来优化报价）的同时，显著降低了计算的复杂性，使其更适用于求解一个基于对称博弈假设和简化物理约束的特定场景。
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个模块化的Python函数来求解该交易策略优化问题。

以下是完整的Python代码，它将所有逻辑封装在一个名为 `solve_bidding_strategy` 的函数中，并严格按照“数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出”六个部分进行组织。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np

def solve_bidding_strategy(boundary_conditions):
    """
    求解发电商在日前市场中的最优报价策略。

    该函数基于一个简化的数学优化模型，该模型通过模拟市场出清（使用KKT条件线性化）
    来最大化发电商的利润。模型假设所有竞赛对手采取与我方相同的报价策略（对称博弈）。

    Args:
        boundary_conditions (dict): 包含所有模型所需参数的字典。

    Returns:
        dict: 包含求解结果的字典，如最优报价、机组出力、市场价格和总利润。
              如果求解失败，则返回包含状态信息的字典。
    """

    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("--- 1. 数据预处理 ---")

    # 从边界条件字典中解包参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    NODES = boundary_conditions['NODES']
    M = boundary_conditions['M']
    own_gen_info = boundary_conditions['own_gen_info']
    gen_costs = boundary_conditions['gen_costs']
    load_data_raw = boundary_conditions['load_data']
    LINES = boundary_conditions['LINES']
    line_limits = boundary_conditions['line_limits']
    ptdf_data = boundary_conditions['ptdf_data']
    non_comp_gens_info = boundary_conditions['non_comp_gens_info']
    non_comp_costs = boundary_conditions['non_comp_costs']

    # --- 集合定义 ---
    TIME_PERIODS = range(T)
    OWN_GENS = list(own_gen_info.keys())
    N_SEGMENTS = 10 # 所有机组的报价分段数均为10

    # --- 处理竞赛对手机组 (Symmetric Game Assumption) ---
    comp_gen_info = {}
    competitor_nodes = [1, 2, 2, 3] # 4个对手所在的节点
    for i, node in enumerate(competitor_nodes):
        for g, info in own_gen_info.items():
            comp_gen_id = f"comp{i+1}_{g}"
            comp_gen_info[comp_gen_id] = info.copy()
            comp_gen_info[comp_gen_id]['node'] = node
    COMP_GENS = list(comp_gen_info.keys())

    # --- 处理非竞赛机组 ---
    non_comp_gen_info = {}
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            capacity = int(gen_type.split('_')[1])
            for i in range(count):
                gen_id = f"{node_str}_{gen_type}_{i+1}"
                non_comp_gen_info[gen_id] = {
                    'node': node_id,
                    'capacity': capacity,
                    'cost': non_comp_costs[gen_type]
                }
    NON_COMP_GENS = list(non_comp_gen_info.keys())

    # --- 整合所有机组信息 ---
    all_gen_info = {**own_gen_info, **comp_gen_info, **non_comp_gen_info}
    ALL_GENS = list(all_gen_info.keys())

    # --- 处理负荷数据 ---
    # 将时间字符串映射到 0-95 的索引
    time_map = {pd.to_datetime(f"2023-01-01 {k}").strftime('%H:%M'): v for k, v in load_data_raw.items()}
    sorted_times = sorted(time_map.keys())
    # 竞赛负荷基数1000MW，非竞赛2000MW，总基数3000MW
    base_load_profile = np.array([time_map[t] for t in sorted_times])
    total_load_factor = 3.0 # (1000 + 2000) / 1000
    D = {
        (i, t): base_load_profile[t] * total_load_factor / len(NODES)
        for i in NODES for t in TIME_PERIODS
    }

    # --- 补充缺失的参数 (根据实际情况设定) ---
    # 假设中长期和实时市场合约量为0，价格为日前市场价的某个比例
    Q_LT = {g: 0 for g in OWN_GENS}
    P_LT = {g: 0 for g in OWN_GENS} # 价格差额结算，设为0不影响决策
    Q_RT = {g: 0 for g in OWN_GENS}
    P_RT_factor = 1.1 # 假设实时价格是日前价格的1.1倍
    
    # 初始开机状态 (假设全部停机)
    U_g0 = {g: 0 for g in OWN_GENS}

    # --- 创建PTDF矩阵 ---
    ptdf = pd.DataFrame(ptdf_data, index=NODES).T

    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("--- 2. 定义变量 ---")
    
    model = gp.Model("BiddingStrategyOptimization")

    # --- 我方机组决策变量 ---
    # 申报价格和电量
    P_bid = model.addVars(OWN_GENS, TIME_PERIODS, range(N_SEGMENTS), lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(OWN_GENS, TIME_PERIODS, range(N_SEGMENTS), lb=0, name="Q_bid")
    # 开停机状态
    u = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="u")
    y = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="y")

    # --- 市场出清模拟变量 ---
    # 我方机组出力
    q_own = model.addVars(OWN_GENS, TIME_PERIODS, lb=0, name="q_own")
    q_own_seg = model.addVars(OWN_GENS, TIME_PERIODS, range(N_SEGMENTS), lb=0, name="q_own_seg")
    # 对手机组出力
    q_comp = model.addVars(COMP_GENS, TIME_PERIODS, lb=0, name="q_comp")
    # 非竞赛机组出力
    q_non_comp = model.addVars(NON_COMP_GENS, TIME_PERIODS, lb=0, name="q_non_comp")
    
    # 市场价格
    lmp = model.addVars(NODES, TIME_PERIODS, lb=-GRB.INFINITY, name="lmp")
    lambda_ = model.addVars(TIME_PERIODS, lb=-GRB.INFINITY, name="lambda")
    mu = model.addVars(LINES, TIME_PERIODS, lb=-GRB.INFINITY, name="mu") # 阻塞价格，可以是负数

    # KKT条件线性化所需的辅助二进制变量
    b_own = model.addVars(OWN_GENS, TIME_PERIODS, range(N_SEGMENTS), vtype=GRB.BINARY, name="b_own")
    b_non_comp = model.addVars(NON_COMP_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="b_non_comp")

    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("--- 3. 定义约束 ---")

    for t in TIME_PERIODS:
        # --- A. 我方机组的运行与申报约束 ---
        for g in OWN_GENS:
            g_cap = own_gen_info[g]['capacity']
            g_cost_info = gen_costs[g_cap]
            eco_min = g_cap * g_cost_info['eco_min_pct']

            # 1. 启停状态关系
            u_prev = U_g0[g] if t == 0 else u[g, t-1]
            model.addConstr(y[g, t] >= u[g, t] - u_prev, name=f"startup_{g}_{t}")

            # 2. 出力上下限约束
            model.addConstr(q_own[g, t] >= eco_min * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q_own[g, t] <= g_cap * u[g, t], name=f"eco_max_{g}_{t}")

            # 3. 总出力与分段出力关系
            model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in range(N_SEGMENTS)), name=f"total_q_{g}_{t}")

            # 4. 分段出力上限约束 (关联到申报电量)
            for n in range(N_SEGMENTS):
                model.addConstr(q_own_seg[g, t, n] <= Q_bid[g, t, n], name=f"q_seg_cap_{g}_{t}_{n}")

            # 5. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(N_SEGMENTS)) == g_cap * u[g, t], name=f"bid_consistency_{g}_{t}")

            # 6. 申报价格限制 (已在变量定义中设置)

            # 7. 申报价格单调非递减
            for n in range(N_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"price_monotonic_{g}_{t}_{n}")

        # --- B. 市场出清模拟约束 ---
        # 8. 系统功率平衡约束
        net_injection = gp.quicksum(q_own[g, t] for g in OWN_GENS) + \
                        gp.quicksum(q_comp[c, t] for c in COMP_GENS) + \
                        gp.quicksum(q_non_comp[j, t] for j in NON_COMP_GENS)
        total_demand = gp.quicksum(D[i, t] for i in NODES)
        model.addConstr(net_injection == total_demand, name=f"power_balance_{t}")

        # 9. 断面潮流约束
        for l in LINES:
            line_flow = gp.quicksum(ptdf.loc[l, i-1] * (
                gp.quicksum(q_own[g, t] for g in OWN_GENS if own_gen_info[g]['node'] == i) +
                gp.quicksum(q_comp[c, t] for c in COMP_GENS if comp_gen_info[c]['node'] == i) +
                gp.quicksum(q_non_comp[j, t] for j in NON_COMP_GENS if non_comp_gen_info[j]['node'] == i) -
                D[i, t]
            ) for i in NODES)
            model.addConstr(line_flow <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(line_flow >= -line_limits[l], name=f"line_limit_neg_{l}_{t}")

        # 10. 节点边际电价(LMP)形成约束
        for i in NODES:
            congestion_component = gp.quicksum(mu[l, t] * ptdf.loc[l, i-1] for l in LINES)
            model.addConstr(lmp[i, t] == lambda_[t] - congestion_component, name=f"lmp_formation_{i}_{t}")

        # 11. KKT最优性条件关联约束 (线性化)
        # 11a. 对我方机组
        for g in OWN_GENS:
            g_node = own_gen_info[g]['node']
            model.addConstr(gp.quicksum(b_own[g, t, n] for n in range(N_SEGMENTS)) == u[g, t], name=f"b_own_sum_{g}_{t}")
            for n in range(N_SEGMENTS):
                # LMP falls in segment n
                model.addConstr(lmp[g_node, t] <= P_bid[g, t, n] + M * (1 - b_own[g, t, n]), name=f"kkt_lmp_upper_{g}_{t}_{n}")
                if n > 0:
                    model.addConstr(lmp[g_node, t] >= P_bid[g, t, n-1] - M * (1 - b_own[g, t, n]), name=f"kkt_lmp_lower_{g}_{t}_{n}")
                
                # Dispatch logic based on b
                model.addConstr(q_own_seg[g, t, n] <= M * b_own[g, t, n], name=f"kkt_q_upper_{g}_{t}_{n}")
                model.addConstr(q_own_seg[g, t, n] >= Q_bid[g, t, n] - M * (1 - b_own[g, t, n]), name=f"kkt_q_lower_{g}_{t}_{n}")


        # 11b. 对竞赛对手机组 (对称性假设)
        for g in OWN_GENS:
            g_type = own_gen_info[g]['type']
            g_cap = own_gen_info[g]['capacity']
            # 找到所有与g同类型的对手机组
            relevant_comp_gens = [c for c in COMP_GENS if comp_gen_info[c]['type'] == g_type and comp_gen_info[c]['capacity'] == g_cap]
            for c in relevant_comp_gens:
                model.addConstr(q_comp[c, t] == q_own[g, t], name=f"symmetric_dispatch_{c}_{g}_{t}")

        # 11c. 对非竞赛机组 (按成本报价)
        for j in NON_COMP_GENS:
            j_node = non_comp_gen_info[j]['node']
            j_cap = non_comp_gen_info[j]['capacity']
            j_cost = non_comp_gen_info[j]['cost']
            
            # if cost <= lmp, then q = capacity
            model.addConstr(j_cost - lmp[j_node, t] <= M * b_non_comp[j, t], name=f"kkt_noncomp_on_{j}_{t}")
            model.addConstr(q_non_comp[j, t] >= j_cap - M * b_non_comp[j, t], name=f"dispatch_noncomp_on_{j}_{t}")
            
            # if cost > lmp, then q = 0
            model.addConstr(lmp[j_node, t] - j_cost <= M * (1 - b_non_comp[j, t]), name=f"kkt_noncomp_off_{j}_{t}")
            model.addConstr(q_non_comp[j, t] <= M * (1 - b_non_comp[j, t]), name=f"dispatch_noncomp_off_{j}_{t}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("--- 4. 定义目标函数 ---")

    total_profit = gp.LinExpr()
    for t in TIME_PERIODS:
        for g in OWN_GENS:
            g_cap = own_gen_info[g]['capacity']
            g_node = own_gen_info[g]['node']
            g_cost_info = gen_costs[g_cap]

            # 收入部分
            # 1. 中长期合约收入 (差价合约)
            revenue_lt = (P_LT[g] - lmp[g_node, t]) * Q_LT[g]
            # 2. 日前市场现货收入
            revenue_da = lmp[g_node, t] * q_own[g, t] * dt
            # 3. 实时市场收入 (假设)
            # 简化：实时市场价格与日前相关，结算量为日前出力与合约之差
            revenue_rt = P_RT_factor * lmp[g_node, t] * (q_own[g, t] * dt - Q_RT[g])
            
            total_revenue = revenue_lt + revenue_da # 暂时忽略实时市场部分以简化
            
            # 成本部分
            # 1. 可变成本 (分段)
            var_cost = gp.quicksum(g_cost_info['seg_costs'][n] * q_own_seg[g, t, n] for n in range(N_SEGMENTS)) * dt
            # 2. 空载成本
            nl_cost = g_cost_info['nl_cost'] * u[g, t] * dt
            # 3. 启动成本
            su_cost = g_cost_info['su_cost'] * y[g, t]
            
            total_cost = var_cost + nl_cost + su_cost
            
            # 累加该机组该时段的利润
            total_profit += (total_revenue - total_cost)

    model.setObjective(total_profit, GRB.MAXIMIZE)
    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("--- 5. 开始求解 ---")
    
    # 设置求解器参数
    model.setParam('MIPGap', 0.01) # 设置1%的MIP Gap
    model.setParam('TimeLimit', 3600) # 设置1小时求解时间限制
    model.setParam('Threads', 0) # 使用所有可用线程
    
    model.optimize()
    
    print("求解完成。")

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("--- 6. 结果输出 ---")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        print(f"求解成功！目标函数值 (总利润): {model.ObjVal:.2f}")
        results['status'] = 'Success'
        results['total_profit'] = model.ObjVal
        
        # 提取关键结果
        bids = {}
        dispatch = {}
        unit_status = {}
        market_prices = {}
        
        for t in TIME_PERIODS:
            market_prices[t] = {i: lmp[i, t].X for i in NODES}
            for g in OWN_GENS:
                bids[(g, t)] = {n: {'price': P_bid[g, t, n].X, 'quantity': Q_bid[g, t, n].X} for n in range(N_SEGMENTS)}
                dispatch[(g, t)] = q_own[g, t].X
                unit_status[(g, t)] = {'u': u[g, t].X, 'y': y[g, t].X}

        results['bids'] = bids
        results['dispatch_own'] = dispatch
        results['unit_status'] = unit_status
        results['lmp'] = market_prices
        
        # 示例：打印第一个时段的结果
        print("\n--- 示例结果 (t=0) ---")
        print("节点电价 (LMP):")
        for i in NODES:
            print(f"  Node {i}: {results['lmp'][0][i]:.2f} 元/MWh")
        
        print("\n我方机组报价与出力:")
        for g in OWN_GENS:
            print(f"  机组 {g}:")
            print(f"    状态: {'开机' if results['unit_status'][(g, 0)]['u'] > 0.5 else '停机'}")
            print(f"    出力: {results['dispatch_own'][(g, 0)]:.2f} MW")
            print(f"    报价 (段1): Price={results['bids'][(g, 0)][0]['price']:.2f}, Quantity={results['bids'][(g, 0)][0]['quantity']:.2f}")
            print(f"    报价 (段2): Price={results['bids'][(g, 0)][1]['price']:.2f}, Quantity={results['bids'][(g, 0)][1]['quantity']:.2f}")

    else:
        print("求解失败或未找到最优解。")
        results['status'] = 'Failed'
        results['gurobi_status'] = model.status
    
    return results


if __name__ == '__main__':
    # 使用问题描述中提供的示例边界条件数据
    boundary_condition_example = {
        # 基本参数
        'T': 96,
        'dt': 0.25,
        'NODES': [1, 2, 3, 4, 5],
        'M': 1e5,
        # 我方机组
        'own_gen_info': {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 机组成本
        'gen_costs': {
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
        # 非竞赛机组
        'non_comp_gens_info': {
            'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
            'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node5': {'coal_1000': 2}
        },
        'non_comp_costs': {
            'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
            'gas_60': 600, 'gas_150': 580
        },
        # 负荷数据
        'load_data': {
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
        'LINES': ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5'],
        'line_limits': {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        'ptdf_data': {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }
    }
    
    # 调用函数求解
    final_results = solve_bidding_strategy(boundary_condition_example)

```

好的，作为电力市场和数学优化专家，我将基于您提供的数学优化模型和详细的边界条件，对模型进行对齐与简化。

核心思路是将边界条件中的具体数值和简化假设直接代入到通用模型中，从而得到一个针对您当前竞赛场景的、更具体、更清晰的定制化数学优化模型。

---

### **对齐与简化后的数学优化模型**

该模型旨在为您（拥有节点4的两台燃煤机组和节点5的一台燃气机组的参与者）制定最优的日前市场报价和运行策略，以最大化总利润。

### **1. 符号定义 (已对齐和简化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您的机组集合, $g \in \mathcal{G}^{own} = \{G_{C1}, G_{C2}, G_{G1}\}$。
    *   $G_{C1}$: 您的300MW燃煤机组 (位于节点4)。
    *   $G_{C2}$: 您的600MW燃煤机组 (位于节点4)。
    *   $G_{G1}$: 您的100MW燃气机组 (位于节点5)。
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合 (其余47台机组)。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统中所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{'1-2', '3-1', '4-1', '4-2', '4-3', '4-5'\}$。

#### **已知参数 (已代入具体数值)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 第 $n$ 段的边际成本与容量上限 (根据边界条件中的成本表确定)。
*   $C_g^{nl}, C_g^{su}$: 您公司机组 $g$ 的空载成本与启动成本 (根据边界条件中的成本表确定)。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的经济出力下限与最大技术出力。
    *   $Q_{G_{C1}}^{max}=300, Q_{G_{C2}}^{max}=600, Q_{G_{G1}}^{max}=100$。
*   $U_{g,0}=1, y_{g,1}=0, z_{g,1}=0$: 所有机组初始状态为开机，且在第一时刻不发生启停动作。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。$D_{i,t} = D_{i,t}^{comp} + D_{i,t}^{non-comp}$。
    *   $D_{i,t}^{comp}$: 节点 $i$ 的竞赛负荷 (根据负荷信息表)。
    *   $D_{i,t}^{non-comp} = 2 \times D_{i,t}^{comp}$ (非竞赛负荷为竞赛负荷的2倍)。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限。
    *   $F_{4-5}^{max} = 600$ MW。
    *   $F_l^{max} = 2000$ MW for $l \in \mathcal{L} \setminus \{'4-5'\}$。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子 (根据灵敏度信息表确定)。
*   $Map(g)$: 机组 $g$ 所在的节点编号。
    *   $Map(G_{C1})=4, Map(G_{C2})=4, Map(G_{G1})=5$。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。

#### **优化变量 (决策变量)**

*   $Q_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量 (MW)。
*   $P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机G组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格 (元/MWh)。
*   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机、启动、停机状态 (二进制)。

#### **中间变量 (辅助表达)**

*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。
*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP) (元/MWh)。
*   $Q_{g,t}^{DA,clear}$: 您公司机组 $g$ 在时段 $t$ 的日前市场出清电量 (MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (元/MWh)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (元/MWh)。

### **2. 约束条件 (已简化)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
5.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量与机组容量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} $
9.  **初始状态约束**: $u_{g,0}=1, y_{g,1}=0, z_{g,1}=0$

*注：根据边界条件，爬坡、滑坡、最小开停机时间约束已被移除。*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

10. **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i=1}^{5} D_{i,t} $$
11. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
12. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i=1}^{5} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}^{own}, Map(g)=i} q_{g,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=i} q_{j,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于关键断面4-5 ($l='4-5'$)，该约束简化为：*
    $$ -600 \le -0.99645 \times \left( q_{G_{G1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
13. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
14. **KKT最优性条件关联约束 (线性化后)**:
    *   **对您公司机组**: 您的中标量 $q_{g,t}$ 由您的报价和对应的节点电价决定。这部分需要通过引入辅助二进制变量和“大M”法进行线性化，以模拟市场出清逻辑。
    *   **对其他机组**: 假设其他机组按其边际成本报价，其出力由其成本与所在节点的LMP决定。这同样需要线性化处理。

### **3. 目标函数**

最大化公司总利润 $\Pi_{total}$：
$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}, q_{g,t}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
\Pi_{g,t}^{LT} + \Pi_{g,t}^{DA} + \Pi_{g,t}^{RT} - C_{g,t}^{total}
\right]
$$

其中，各部分利润和成本的表达式为：

1.  **中长期合约差价结算收益 ($\Pi_{g,t}^{LT}$)**:
    $$ \Pi_{g,t}^{LT} = (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) \cdot Q_{g,t}^{LT} $$

2.  **日前全量结算收益 ($\Pi_{g,t}^{DA}$)**:
    $$ \Pi_{g,t}^{DA} = P_{Map(g),t}^{DA,clear} \cdot (q_{g,t} \cdot \Delta t) $$

3.  **实时差量结算 ($\Pi_{g,t}^{RT}$)**:
    $$ \Pi_{g,t}^{RT} = P_{g,t}^{RT} \cdot (q_{g,t} \cdot \Delta t - Q_{g,t}^{RT}) $$

4.  **总发电成本 ($C_{g,t}^{total}$)**:
    $$ C_{g,t}^{total} = \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} $$

**Subject to:**

*   **约束 1-14**: 如上定义的机组运行、申报及市场出清模拟约束。
*   所有变量的类型和取值范围约束。

---

### **总结**

这个对齐和简化后的模型有以下特点：

1.  **具体化**: 所有的集合（如您的机组$\mathcal{G}^{own}$）、参数（如断面限值$F_{4-5}^{max}$、灵敏度$PTDF_{l,i}$）都已替换为竞赛场景中的具体数值。
2.  **精简化**: 根据“补充信息”，模型移除了不必要的复杂约束，如爬坡、滑坡和最小开停机时间，使得模型更简洁，求解效率更高。
3.  **聚焦关键点**: 模型明确指出了您拥有的三台机组及其所在节点，并特别高亮了关键的断面4-5的潮流约束，这正是策略制定的核心。
4.  **结构清晰**: 保持了原模型的逻辑结构，但内容更贴合您的实际情况，便于您理解和实现。

这个模型为您提供了一个强大的决策支持工具，能够通过求解该优化问题，直接得到您三台机组在未来96个时段的最优分段报价策略和启停计划。
好的，作为电力市场和数学优化专家，我将根据您提供的数学优化模型和边界条件，为您编写一个模块化的Python函数来求解最优报价策略。

该代码将严格遵循您的要求，包含数据预处理、变量定义、约束定义、目标函数定义、求解和结果输出六个部分，并使用Gurobi作为求解器。

---

### **策略数学优化模型的Python代码**

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np

def solve_bidding_strategy(params: dict):
    """
    求解日前市场最优报价策略的数学优化模型。

    该函数基于一个双层优化模型，上层为策略参与者（“我方”）的利润最大化问题，
    下层为市场出清的社会福利最大化问题。通过KKT条件和“大M”法将双层问题
    转化为单层的混合整数线性规划（MILP）问题进行求解。

    Args:
        params (dict): 包含所有边界条件和参数的字典。

    Returns:
        dict: 包含求解结果的字典，如最优报价、计划出力、节点电价和总利润等。
              如果模型无解或求解失败，则返回 None。
    """
    
    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("1. Starting data preprocessing...")

    # 从参数字典中提取数据
    T = params['T']
    dt = params['dt']
    NODES = params['NODES']
    M = params['M']
    own_gen_info = params['own_gen_info']
    gen_costs = params['gen_costs']
    load_data = params['load_data']
    LINES = params['LINES']
    line_limits = params['line_limits']
    ptdf_data = params['ptdf_data']
    
    # 补充未在边界条件中明确的参数
    # 假设中长期和实时市场合约量为0，价格为日前市场预测价格的95%和105%
    # 在实际应用中，这些应为已知输入
    Q_lt = {g: [0] * T for g in own_gen_info}
    P_lt = {g: [400] * T for g in own_gen_info} # 假设一个固定的中长期价格
    Q_rt = {g: [0] * T for g in own_gen_info}
    P_rt = {g: [420] * T for g in own_gen_info} # 假设一个固定的实时价格

    # 处理机组信息
    own_gen_ids = list(own_gen_info.keys())
    num_own_gens = len(own_gen_ids)
    num_segments = 10 # 所有机组统一为10个分段

    # 将分段百分比容量转换为绝对容量 (MW)
    processed_gen_costs = {}
    for cap, costs in gen_costs.items():
        processed_gen_costs[cap] = costs.copy()
        seg_caps_abs = [pct * cap for pct in costs['seg_caps_pct']]
        processed_gen_costs[cap]['seg_caps_abs'] = seg_caps_abs
        processed_gen_costs[cap]['eco_min'] = costs['eco_min_pct'] * cap

    # 构建所有机组的信息 (包括我方、竞争对手、非竞争机组)
    all_gens_info = {}
    # a. 我方机组
    for g_id, info in own_gen_info.items():
        all_gens_info[g_id] = {
            'type': 'own',
            'node': info['node'],
            'capacity': info['capacity'],
            'costs': processed_gen_costs[info['capacity']]
        }
    # b. 竞争对手机组 (假设与我方报价相同，此处建模为按成本报价)
    comp_nodes = [1, 2, 2, 3]
    for i, node in enumerate(comp_nodes):
        for g_id_template, info in own_gen_info.items():
            g_id = f"comp{i+1}_{g_id_template}"
            all_gens_info[g_id] = {
                'type': 'competitor',
                'node': node,
                'capacity': info['capacity'],
                'costs': processed_gen_costs[info['capacity']]
            }
    # c. 非竞争机组
    non_comp_gens_info = params['non_comp_gens_info']
    non_comp_costs = params['non_comp_costs']
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            cap = int(gen_type.split('_')[1])
            for i in range(count):
                g_id = f"nc_{node_id}_{gen_type}_{i+1}"
                all_gens_info[g_id] = {
                    'type': 'non_competitor',
                    'node': node_id,
                    'capacity': cap,
                    'costs': {'seg_costs': [non_comp_costs[gen_type]]} # 简化为单段成本
                }
    
    other_gen_ids = [g_id for g_id, info in all_gens_info.items() if info['type'] != 'own']

    # 处理负荷数据
    # 将时间字符串key排序，确保负荷曲线顺序正确
    sorted_load_times = sorted(load_data.keys(), key=lambda x: (int(x.split(':')[0]), int(x.split(':')[1])) if x != "0:00" else (24,0))
    # 竞赛负荷
    comp_load_curve = [load_data[t] for t in sorted_load_times]
    # 总负荷 = 竞赛负荷 + 非竞赛负荷 (非竞赛=2*竞赛)
    total_load_curve = [3 * l for l in comp_load_curve]
    # 分配到每个节点 (假设5个节点负荷均分)
    D = {(i, t): total_load_curve[t] / len(NODES) for i in NODES for t in range(T)}

    # PTDF矩阵转换
    ptdf_matrix = pd.DataFrame(ptdf_data, index=NODES).reindex(columns=LINES)

    print("1. Data preprocessing finished.")

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("2. Defining optimization model and variables...")
    
    model = gp.Model("BiddingStrategy")

    # --- 我方机组决策变量 ---
    # 报价决策
    P_bid = model.addVars(own_gen_ids, range(T), range(num_segments), lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(own_gen_ids, range(T), range(num_segments), lb=0, name="Q_bid")
    
    # 运行状态
    u = model.addVars(own_gen_ids, range(T), vtype=GRB.BINARY, name="u") # on/off status
    y = model.addVars(own_gen_ids, range(T), vtype=GRB.BINARY, name="y") # startup status
    z = model.addVars(own_gen_ids, range(T), vtype=GRB.BINARY, name="z") # shutdown status

    # 计划出力
    q_own = model.addVars(own_gen_ids, range(T), lb=0, name="q_own")
    q_own_seg = model.addVars(own_gen_ids, range(T), range(num_segments), lb=0, name="q_own_seg")

    # --- 市场出清模拟变量 ---
    # 其他机组出力 (视为中间变量)
    q_other = model.addVars(other_gen_ids, range(T), lb=0, name="q_other")

    # 对偶变量 (市场价格)
    lambda_ = model.addVars(range(T), lb=-GRB.INFINITY, name="lambda") # 系统能量价格
    mu_pos = model.addVars(LINES, range(T), lb=0, name="mu_pos") # 断面正向阻塞价格
    mu_neg = model.addVars(LINES, range(T), lb=0, name="mu_neg") # 断面负向阻塞价格
    
    # 用于KKT条件线性化的辅助二进制变量
    kkt_own_on = model.addVars(own_gen_ids, range(T), range(num_segments), vtype=GRB.BINARY, name="kkt_own_on")
    kkt_other_on = model.addVars(other_gen_ids, range(T), vtype=GRB.BINARY, name="kkt_other_on")

    print("2. Variables defined.")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("3. Defining constraints...")

    # --- A. 我方机组的运行与申报约束 ---
    for t in range(T):
        for g in own_gen_ids:
            g_info = all_gens_info[g]
            g_cap = g_info['capacity']
            g_costs = g_info['costs']
            
            # 1. 启停状态关系
            u_prev = 1 if t == 0 else u[g, t-1] # 初始状态为开机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            if t == 0: # 第一时刻不发生启停
                model.addConstr(y[g, t] == 0, name=f"no_startup_initial_{g}")
                model.addConstr(z[g, t] == 0, name=f"no_shutdown_initial_{g}")

            # 2. 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"su_sd_mutex_{g}_{t}")

            # 3. 出力上下限约束
            model.addConstr(q_own[g, t] >= g_costs['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q_own[g, t] <= g_cap * u[g, t], name=f"capacity_{g}_{t}")

            # 4. 总出力与分段出力关系
            model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")

            # 5. 分段出力上限约束
            for n in range(num_segments):
                model.addConstr(q_own_seg[g, t, n] <= g_costs['seg_caps_abs'][n], name=f"seg_cap_{g}_{t}_{n}")

            # 6. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(num_segments)) == g_cap * u[g, t], name=f"bid_qty_consistency_{g}_{t}")
            # 申报电量与分段容量一致
            for n in range(num_segments):
                 model.addConstr(Q_bid[g, t, n] == g_costs['seg_caps_abs'][n] * u[g, t], name=f"bid_seg_qty_{g}_{t}_{n}")

            # 7. 申报价格限制 (已在变量定义中设置)

            # 8. 申报价格单调非递减
            for n in range(num_segments - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_price_monotonic_{g}_{t}_{n}")

    # --- B. 市场出清模拟约束 ---
    for t in range(T):
        # 节点注入功率
        node_injection = {}
        for i in NODES:
            own_gens_at_node = [g for g in own_gen_ids if all_gens_info[g]['node'] == i]
            other_gens_at_node = [g for g in other_gen_ids if all_gens_info[g]['node'] == i]
            
            node_injection[i] = (gp.quicksum(q_own[g, t] for g in own_gens_at_node) +
                                 gp.quicksum(q_other[g, t] for g in other_gens_at_node) -
                                 D[i, t])

        # 10. 系统功率平衡约束
        model.addConstr(gp.quicksum(node_injection[i] for i in NODES) == 0, name=f"power_balance_{t}")

        # 11. 其他机组出力约束
        for g in other_gen_ids:
            model.addConstr(q_other[g, t] <= all_gens_info[g]['capacity'], name=f"other_cap_{g}_{t}")

        # 12. 断面潮流约束
        for l in LINES:
            flow = gp.quicksum(ptdf_matrix.loc[i, l] * node_injection[i] for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"line_limit_neg_{l}_{t}")

        # 13. 节点边际电价(LMP)形成 (隐式定义，通过KKT条件体现)
        def get_lmp(node_id, t):
            congestion_component = gp.quicksum((mu_pos[l, t] - mu_neg[l, t]) * ptdf_matrix.loc[node_id, l] for l in LINES)
            return lambda_[t] + congestion_component

        # 14. KKT最优性条件关联约束 (线性化)
        # a. 对我方机组
        for g in own_gen_ids:
            g_node = all_gens_info[g]['node']
            lmp_g = get_lmp(g_node, t)
            for n in range(num_segments):
                # KKT: P_bid[g,t,n] - LMP >= 0  (if q_own_seg > 0)
                #      P_bid[g,t,n] - LMP <= 0  (if q_own_seg < Q_bid)
                # Linearization:
                # P_bid - LMP <= M * kkt_own_on
                # P_bid - LMP >= -M * (1 - kkt_own_on)
                # q_own_seg <= M * kkt_own_on
                # q_own_seg >= Q_bid[g,t,n] - M * (1-kkt_own_on)
                model.addConstr(P_bid[g, t, n] - lmp_g <= M * kkt_own_on[g, t, n], name=f"kkt_own_upper_{g}_{t}_{n}")
                model.addConstr(P_bid[g, t, n] - lmp_g >= -M * (1 - kkt_own_on[g, t, n]), name=f"kkt_own_lower_{g}_{t}_{n}")
                model.addConstr(q_own_seg[g, t, n] <= M * kkt_own_on[g, t, n], name=f"kkt_own_q_upper_{g}_{t}_{n}")
                model.addConstr(q_own_seg[g, t, n] >= Q_bid[g, t, n] - M * (1 - kkt_own_on[g, t, n]), name=f"kkt_own_q_lower_{g}_{t}_{n}")

        # b. 对其他机组 (假设按成本报价)
        for g in other_gen_ids:
            g_node = all_gens_info[g]['node']
            g_cost = all_gens_info[g]['costs']['seg_costs'][0] # 单段成本
            g_cap = all_gens_info[g]['capacity']
            lmp_g = get_lmp(g_node, t)
            # KKT: g_cost - LMP >= 0 (if q_other > 0)
            #      g_cost - LMP <= 0 (if q_other < g_cap)
            # Linearization:
            model.addConstr(g_cost - lmp_g <= M * kkt_other_on[g, t], name=f"kkt_other_upper_{g}_{t}")
            model.addConstr(g_cost - lmp_g >= -M * (1 - kkt_other_on[g, t]), name=f"kkt_other_lower_{g}_{t}")
            model.addConstr(q_other[g, t] <= M * kkt_other_on[g, t], name=f"kkt_other_q_upper_{g}_{t}")
            model.addConstr(q_other[g, t] >= g_cap - M * (1 - kkt_other_on[g, t]), name=f"kkt_other_q_lower_{g}_{t}")

    print("3. Constraints defined.")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("4. Defining objective function...")

    total_profit = gp.LinExpr()
    for t in range(T):
        for g in own_gen_ids:
            g_info = all_gens_info[g]
            g_costs = g_info['costs']
            g_node = g_info['node']
            
            # 计算节点电价 LMP
            lmp_g = get_lmp(g_node, t)

            # 1. 中长期合约差价结算收益
            profit_lt = (P_lt[g][t] - lmp_g) * Q_lt[g][t]
            
            # 2. 日前全量结算收益
            profit_da = lmp_g * q_own[g, t] * dt
            
            # 3. 实时差量结算 (假设)
            profit_rt = P_rt[g][t] * (q_own[g, t] * dt - Q_rt[g][t])

            # 4. 总发电成本
            var_cost = gp.quicksum(g_costs['seg_costs'][n] * q_own_seg[g, t, n] for n in range(num_segments)) * dt
            nl_cost = g_costs['nl_cost'] * u[g, t] * dt
            su_cost = g_costs['su_cost'] * y[g, t]
            total_cost = var_cost + nl_cost + su_cost
            
            # 累加到总利润
            total_profit += (profit_lt + profit_da + profit_rt - total_cost)

    model.setObjective(total_profit, GRB.MAXIMIZE)
    print("4. Objective function defined.")

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("5. Starting solver...")
    
    # 设置Gurobi参数 (可选)
    # model.setParam('MIPGap', 0.01)
    # model.setParam('TimeLimit', 3600) # 1 hour time limit
    
    model.optimize()
    
    print("5. Solver finished.")

    # =============================================================================
    # 6. 结果输出 (Result Output)
    # =============================================================================
    print("6. Processing and returning results...")

    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        # 提取结果
        results = {
            'status': 'Optimal' if model.status == GRB.OPTIMAL else 'Suboptimal',
            'total_profit': model.ObjVal,
            'bidding_prices': {},
            'bidding_quantities': {},
            'dispatch_own': {},
            'unit_status': {},
            'lmp': {},
        }
        
        time_index = pd.to_datetime("2024-01-01") + pd.to_timedelta(np.arange(T) * 15, 'm')

        # 我方机组报价和出力
        for g in own_gen_ids:
            results['bidding_prices'][g] = [P_bid[g, t, n].X for t in range(T) for n in range(num_segments)]
            results['bidding_quantities'][g] = [Q_bid[g, t, n].X for t in range(T) for n in range(num_segments)]
            results['dispatch_own'][g] = [q_own[g, t].X for t in range(T)]
            results['unit_status'][g] = [u[g, t].X for t in range(T)]

        # 节点电价
        for i in NODES:
            lmp_i = []
            for t in range(T):
                congestion = sum((mu_pos[l, t].X - mu_neg[l, t].X) * ptdf_matrix.loc[i, l] for l in LINES)
                lmp_i.append(lambda_[t].X + congestion)
            results['lmp'][f'node_{i}'] = lmp_i
            
        # 转换为DataFrame方便查看
        results_df = {}
        for g in own_gen_ids:
            results_df[f'Dispatch_{g}'] = results['dispatch_own'][g]
            results_df[f'Status_{g}'] = results['unit_status'][g]
        for i in NODES:
            results_df[f'LMP_Node_{i}'] = results['lmp'][f'node_{i}']
        
        results['results_dataframe'] = pd.DataFrame(results_df, index=time_index)
        
        # 打印简要总结
        print("\n--- Optimization Summary ---")
        print(f"Solver Status: {results['status']}")
        print(f"Total Profit: {results['total_profit']:.2f}")
        print("\nDispatch and LMP DataFrame:")
        print(results['results_dataframe'].head())
        
        return results
    else:
        print("\n--- Optimization Failed ---")
        print(f"Model status: {model.status}")
        print("No optimal solution found.")
        # 如果模型不可行，有助于调试
        if model.status == GRB.INFEASIBLE:
            print("Computing IIS to find infeasible constraints...")
            model.computeIIS()
            model.write("model_iis.ilp")
            print("IIS written to model_iis.ilp")
        return None


if __name__ == '__main__':
    # 使用示例边界条件数据来运行模型
    boundary_conditions = {
        # 基本参数
        'T': 96,
        'dt': 0.25,
        'NODES': [1, 2, 3, 4, 5],
        'M': 1e5,
        # 我方机组
        'own_gen_info': {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 机组成本参数
        'gen_costs': {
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
        # 非竞赛机组
        'non_comp_gens_info': {
            'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
            'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node5': {'coal_1000': 2}
        },
        'non_comp_costs': {
            'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
            'gas_60': 600, 'gas_150': 580
        },
        # 负荷数据
        'load_data': {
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
        'LINES': ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5'],
        'line_limits': {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        'ptdf_data': {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }
    }
    
    # 调用函数求解
    final_results = solve_bidding_strategy(boundary_conditions)

    # 可以进一步处理 final_results
    if final_results:
        print("\n--- Final Results Received ---")
        # 例如，查看特定机组在第一个小时的报价
        g_id = 'g_c1'
        print(f"\nBidding prices for {g_id} at T=0:")
        prices_t0 = [final_results['bidding_prices'][g_id][n] for n in range(10)]
        print(prices_t0)
```
好的，作为电力市场和数学优化专家，我将为您对所提供的数学优化模型进行对齐与简化。

核心思路是：将边界条件中的具体数值和简化假设，直接代入并重构原始的通用数学模型。这将使得模型更具体、更贴近问题本身，并移除不必要的复杂性，从而提高求解效率和可读性。

---

### **对齐与简化后的数学优化模型**

基于您提供的边界条件，我们对原模型进行以下关键的对齐与简化：

1.  **具体化集合**：将通用的机组、节点集合替换为本次竞赛的具体设置。
2.  **参数实例化**：将机组容量、成本、断面限值、灵敏度等参数直接写入模型。
3.  **简化运行约束**：根据“补充信息”，移除了爬坡、最小开/停机时间等相关约束，并固定了初始状态。
4.  **简化目标函数**：由于所有机组初始状态为长时间开机，启动成本$C_g^{su}$在决策周期内不会产生，可以从目标函数中移除。
5.  **明确化市场环境**：将其他机组（竞赛与非竞赛）的行为假设具体化，嵌入到市场出清模拟约束中。

以下是为您量身定制的、对齐且简化后的交易策略数学优化模型：

### **1. 符号定义 (简化与具体化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: **您的机组集合**, $g \in \mathcal{G}^{own} = \{g_{c1}, g_{c2}, g_{g1}\}$。
    *   $g_{c1}$: 您的300MW燃煤机组 (节点4)
    *   $g_{c2}$: 您的600MW燃煤机组 (节点4)
    *   $g_{g1}$: 您的100MW燃气机组 (节点5)
*   $\mathcal{G}^{comp}$: **其他4组竞赛对手的机组集合**, $j \in \mathcal{G}^{comp}$。
*   $\mathcal{G}^{npc}$: **非竞赛机组集合**, $k \in \mathcal{G}^{npc}$。
*   $\mathcal{G}^{other} = \mathcal{G}^{comp} \cup \mathcal{G}^{npc}$: 市场中其他所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: **系统节点集合**, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: **系统输电断面集合**, $l \in \mathcal{L} = \{'1-2', '3-1', '4-1', '4-2', '4-3', '4-5'\}$。

#### **已知参数 (已代入具体值)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 的分段成本与容量，**已根据边界条件中的成本表确定**。
*   $C_g^{nl}$: 您公司机组 $g$ 的空载成本 ($C_{g_{c1}}^{nl}=80, C_{g_{c2}}^{nl}=100, C_{g_{g1}}^{nl}=50$)。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的出力范围。
    *   $g_{c1}$: [150, 300] MW
    *   $g_{c2}$: [300, 600] MW
    *   $g_{g1}$: [50, 100] MW
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。$D_{i,t} = D_t^{comp} + D_t^{npc}$，其中$D_t^{comp}$为竞赛负荷（查表），$D_t^{npc} = 2 \times D_t^{comp}$。
*   $F_l^{max}$: 断面 $l$ 的输电极限。$F_{4-5}^{max} = 600$ MW, 其他断面为 $2000$ MW。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子，**已根据边界条件中的灵敏度表确定**。
*   $Map(g)$: 机组 $g$ 所在的节点编号。$Map(g_{c1})=4, Map(g_{c2})=4, Map(g_{g1})=5$。
*   $\Delta t$: 时段时长, 0.25小时。

#### **优化变量**

*   $Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量与价格。
*   $u_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机状态 (二进制)。

#### **中间变量**

*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。
*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格。

### **2. 约束条件 (简化与对齐后)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **出力上下限约束**:
    *   $150 \cdot u_{g_{c1},t} \le q_{g_{c1},t} \le 300 \cdot u_{g_{c1},t}$
    *   $300 \cdot u_{g_{c2},t} \le q_{g_{c2},t} \le 600 \cdot u_{g_{c2},t}$
    *   $50 \cdot u_{g_{g1},t} \le q_{g_{g1},t} \le 100 \cdot u_{g_{g1},t}$
2.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
3.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
4.  **申报电量与机组容量一致性**:
    *   $\sum_{n=1}^{10} Q_{g_{c1},t,n}^{DA,bid} = 300 \cdot u_{g_{c1},t}$
    *   $\sum_{n=1}^{10} Q_{g_{c2},t,n}^{DA,bid} = 600 \cdot u_{g_{c2},t}$
    *   $\sum_{n=1}^{10} Q_{g_{g1},t,n}^{DA,bid} = 100 \cdot u_{g_{g1},t}$
5.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
6.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall n \in \{1, ..., 9\} $
7.  **初始状态约束**: $u_{g,0} = 1$ (所有机组初始开机)。

*(注：原模型中的启停状态关系、启停互斥、爬坡滑坡、最小开停机时间约束均已根据边界条件移除。)*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

8.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
9.  **其他机组出力约束**: $ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $
10. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}, Map(g)=i} q_{g,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于关键断面4-5 ($l='4-5'$):*
    $$ -600 \le -0.99645 \times \left( q_{g_{g1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
11. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
12. **KKT最优性条件关联约束 (线性化后)**:
    *   **对您公司机组**: 您的中标量由您的报价和LMP决定。这部分需要通过引入二进制变量和“大M”法进行线性化，以表达分段报价出清的逻辑。
    *   **对其他竞赛机组 (均衡博弈假设)**: 假设其他竞赛对手采取与您相同的报价策略。即，他们的报价 $P_{j,t,n}^{DA,bid}$ 与您的同类型机组报价 $P_{g,t,n}^{DA,bid}$ 相同。他们的中标量同样由其报价和对应节点的LMP决定。
    *   **对非竞赛机组 (成本报价假设)**: 假设非竞赛机组按其真实边际成本 $C_{k,n}^{seg}$ 报价。他们的中标量由其成本和对应节点的LMP决定。

### **3. 目标函数 (简化后)**

最大化公司总利润 $\Pi_{total}$。由于启动成本不会发生，模型的目标函数简化为：

$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, q_{g,t}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
\underbrace{(P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) Q_{g,t}^{LT}}_{\text{中长期差价收益}} + \underbrace{P_{Map(g),t}^{DA,clear} (q_{g,t} \Delta t)}_{\text{日前市场收益}} + \underbrace{P_{g,t}^{RT} (q_{g,t} \Delta t - Q_{g,t}^{RT})}_{\text{实时差量结算}}
- \underbrace{\left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} q_{g,t,n} \right) + C_g^{nl} u_{g,t} \right) \Delta t}_{\text{发电成本(变动+空载)}}
\right]
$$

**Subject to:**

*   **约束 1-7**: 您公司机组的简化运行与申报约束。
*   **约束 8-12**: 市场出清模拟约束 (需进行线性化处理)。
*   所有变量的类型和取值范围约束。

---

此简化和对齐后的模型，将通用框架转化为一个针对本次竞赛场景的具体优化问题，更具指导性和可操作性。模型的求解将为您提供在当前市场环境下最优的、考虑了关键断面阻塞影响的日前市场分段报量报价策略。
好的，作为专注于电力市场和数学优化的专家，我将根据您提供的数学模型和边界条件，为您编写一个模块化的Python函数来求解该策略优化问题。

该代码将严格遵循您要求的六个部分结构：数据预处理、定义变量、定义约束、定义目标函数、求解和结果输出，并使用Gurobi作为求解器。

---

### **策略数学优化模型的Python代码**

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np

def solve_bidding_strategy(boundary_conditions):
    """
    求解考虑市场出清的机组日前市场最优报价策略模型。

    Args:
        boundary_conditions (dict): 包含所有模型所需参数的字典。

    Returns:
        tuple: 包含求解结果的元组 (model, results_df)
               - model: Gurobi模型对象
               - results_df: 包含最优报价和预期收益的Pandas DataFrame
    """

    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("1. 开始数据预处理...")

    # 从边界条件字典中解包参数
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

    # 创建时间、节点、机组等集合
    TIME_PERIODS = range(T)
    OWN_GENS = list(own_gen_info.keys())
    NUM_SEGMENTS = 10 # 所有分段报价机组均为10段

    # 处理负荷数据
    # 将 "H:MM" 格式的时间转换为 0-95 的索引
    sorted_times = sorted(load_data.keys(), key=lambda x: int(x.split(':')[0]) * 60 + int(x.split(':')[1]) if x != "0:00" else 24*60)
    # 将 "0:00" 移动到最后，代表第96个时段的结束，但数据上对应第95个索引
    if "0:00" in sorted_times:
        sorted_times.append(sorted_times.pop(sorted_times.index("0:00")))
        
    # 竞赛负荷
    D_comp = {t: load_data[sorted_times[t]] for t in TIME_PERIODS}
    # 非竞赛负荷
    D_npc = {t: 2 * D_comp[t] for t in TIME_PERIODS}
    # 每个节点的总负荷 (假设负荷均匀分布在所有节点)
    D_total = {
        (i, t): (D_comp[t] + D_npc[t]) / len(NODES)
        for i in NODES for t in TIME_PERIODS
    }

    # 整合所有机组信息
    # 我方机组
    all_gens = {}
    for g, info in own_gen_info.items():
        cap = info['capacity']
        all_gens[g] = {
            'type': 'own', 'node': info['node'], 'capacity': cap,
            'eco_min': cap * gen_costs[cap]['eco_min_pct'],
            'nl_cost': gen_costs[cap]['nl_cost'],
            'seg_costs': gen_costs[cap]['seg_costs'],
            'seg_caps': [cap * pct for pct in gen_costs[cap]['seg_caps_pct']]
        }

    # 竞赛对手机组 (假设4个对手，机组与我方相同)
    comp_gens = {}
    competitor_nodes = [node_map[i] for i in range(1, 5)] # [1, 2, 2, 3]
    for i, node in enumerate(competitor_nodes):
        for g_name, g_info in own_gen_info.items():
            comp_g_name = f"comp{i+1}_{g_name}"
            cap = g_info['capacity']
            comp_gens[comp_g_name] = {
                'type': 'comp', 'node': node, 'capacity': cap,
                'eco_min': cap * gen_costs[cap]['eco_min_pct'],
                'seg_costs': gen_costs[cap]['seg_costs'], # 假设按成本报价
                'seg_caps': [cap * pct for pct in gen_costs[cap]['seg_caps_pct']]
            }
    all_gens.update(comp_gens)
    COMP_GENS = list(comp_gens.keys())

    # 非竞赛机组 (简化为单段报价)
    npc_gens = {}
    for node_str, gen_counts in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gen_counts.items():
            for i in range(count):
                npc_g_name = f"npc_{node_id}_{gen_type}_{i+1}"
                cap_str = gen_type.split('_')[1]
                cap = int(cap_str)
                npc_gens[npc_g_name] = {
                    'type': 'npc', 'node': node_id, 'capacity': cap,
                    'cost': non_comp_costs[gen_type]
                }
    all_gens.update(npc_gens)
    NPC_GENS = list(npc_gens.keys())

    # PTDF矩阵 (node-major)
    ptdf = pd.DataFrame(ptdf_data, index=NODES).T

    # 补充未提供的参数 (用合理值代替)
    # 中长期和实时市场合约及价格，此处简化为0
    P_LT = {(g, t): 0 for g in OWN_GENS for t in TIME_PERIODS}
    Q_LT = {(g, t): 0 for g in OWN_GENS for t in TIME_PERIODS}
    P_RT = {(g, t): 0 for g in OWN_GENS for t in TIME_PERIODS}
    Q_RT = {(g, t): 0 for g in OWN_GENS for t in TIME_PERIODS}

    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("2. 开始定义优化变量...")
    
    model = gp.Model("BiddingStrategy")

    # --- 我方决策变量 ---
    # 申报价格与电量
    P_bid = model.addVars(OWN_GENS, TIME_PERIODS, range(NUM_SEGMENTS), lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(OWN_GENS, TIME_PERIODS, range(NUM_SEGMENTS), lb=0, name="Q_bid")
    # 开机状态
    u = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="u")

    # --- 我方运行中间变量 ---
    # 总出力与分段出力
    q_own = model.addVars(OWN_GENS, TIME_PERIODS, lb=0, name="q_own")
    q_own_seg = model.addVars(OWN_GENS, TIME_PERIODS, range(NUM_SEGMENTS), lb=0, name="q_own_seg")

    # --- 市场出清模拟变量 ---
    # 其他机组出力
    q_comp = model.addVars(COMP_GENS, TIME_PERIODS, lb=0, name="q_comp")
    q_npc = model.addVars(NPC_GENS, TIME_PERIODS, lb=0, name="q_npc")
    
    # 市场价格 (对偶变量)
    lmp = model.addVars(NODES, TIME_PERIODS, lb=-GRB.INFINITY, name="LMP")
    lambda_price = model.addVars(TIME_PERIODS, lb=-GRB.INFINITY, name="lambda")
    mu_price_pos = model.addVars(LINES, TIME_PERIODS, lb=0, name="mu_pos") # 阻塞价格 mu+
    mu_price_neg = model.addVars(LINES, TIME_PERIODS, lb=0, name="mu_neg") # 阻塞价格 mu-

    # KKT条件线性化所需的辅助二进制变量
    # 用于我方机组和竞赛对手机组的分段报价出清逻辑
    b_own = model.addVars(OWN_GENS, TIME_PERIODS, range(NUM_SEGMENTS), vtype=GRB.BINARY, name="b_own")
    b_comp = model.addVars(COMP_GENS, TIME_PERIODS, range(NUM_SEGMENTS), vtype=GRB.BINARY, name="b_comp")
    # 用于非竞赛机组的单段报价出清逻辑
    b_npc = model.addVars(NPC_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="b_npc")
    
    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("3. 开始定义约束...")

    for t in TIME_PERIODS:
        # --- A. 我方机组运行与申报约束 ---
        for g in OWN_GENS:
            g_info = all_gens[g]
            # 出力上下限
            model.addConstr(q_own[g, t] >= g_info['eco_min'] * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q_own[g, t] <= g_info['capacity'] * u[g, t], name=f"capacity_{g}_{t}")
            # 总出力与分段出力关系
            model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in range(NUM_SEGMENTS)), name=f"q_sum_{g}_{t}")
            # 分段出力上限
            for n in range(NUM_SEGMENTS):
                model.addConstr(q_own_seg[g, t, n] <= Q_bid[g, t, n], name=f"q_seg_cap_{g}_{t}_{n}")
            # 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(NUM_SEGMENTS)) == g_info['capacity'] * u[g, t], name=f"Q_bid_sum_{g}_{t}")
            # 申报价格单调非递减
            for n in range(NUM_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"P_bid_mono_{g}_{t}_{n}")
            # 初始状态约束 (简化为全时段开机，符合题目描述)
            model.addConstr(u[g, t] == 1, name=f"initial_state_{g}_{t}")

        # --- B. 市场出清模拟约束 ---
        # 8. 系统功率平衡
        power_balance = (gp.quicksum(q_own[g, t] for g in OWN_GENS) +
                         gp.quicksum(q_comp[j, t] for j in COMP_GENS) +
                         gp.quicksum(q_npc[k, t] for k in NPC_GENS) -
                         gp.quicksum(D_total[i, t] for i in NODES))
        model.addConstr(power_balance == 0, name=f"power_balance_{t}")

        # 9. 其他机组出力约束
        for j in COMP_GENS:
            model.addConstr(q_comp[j, t] <= all_gens[j]['capacity'], name=f"q_comp_cap_{j}_{t}")
        for k in NPC_GENS:
            model.addConstr(q_npc[k, t] <= all_gens[k]['capacity'], name=f"q_npc_cap_{k}_{t}")

        # 10. 断面潮流约束 (KKT互补松弛条件)
        for l in LINES:
            net_injection = gp.quicksum(ptdf.loc[l, i] * (
                gp.quicksum(q_own[g, t] for g in OWN_GENS if all_gens[g]['node'] == i) +
                gp.quicksum(q_comp[j, t] for j in COMP_GENS if all_gens[j]['node'] == i) +
                gp.quicksum(q_npc[k, t] for k in NPC_GENS if all_gens[k]['node'] == i) -
                D_total[i, t]
            ) for i in NODES)
            
            # F_l <= F_l_max  => mu_pos >= 0
            model.addConstr(net_injection <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            # -F_l <= F_l_max => mu_neg >= 0
            model.addConstr(-net_injection <= line_limits[l], name=f"line_limit_neg_{l}_{t}")

        # 11. 节点边际电价(LMP)形成
        for i in NODES:
            congestion_component = gp.quicksum(ptdf.loc[l, i] * (mu_price_pos[l, t] - mu_price_neg[l, t]) for l in LINES)
            model.addConstr(lmp[i, t] == lambda_price[t] - congestion_component, name=f"lmp_def_{i}_{t}")

        # 12. KKT最优性条件关联约束 (线性化)
        # 对我方机组
        for g in OWN_GENS:
            g_node = all_gens[g]['node']
            for n in range(NUM_SEGMENTS):
                # KKT: lmp <= P_bid  OR  q_seg = Q_bid
                model.addConstr(lmp[g_node, t] - P_bid[g, t, n] <= M * b_own[g, t, n], name=f"kkt_own_price_{g}_{t}_{n}")
                model.addConstr(Q_bid[g, t, n] - q_own_seg[g, t, n] <= M * (1 - b_own[g, t, n]), name=f"kkt_own_quant_{g}_{t}_{n}")

        # 对竞赛对手机组 (假设其报价与我方同类型机组一致)
        for j in COMP_GENS:
            j_node = all_gens[j]['node']
            # 找到对应的我方机组类型
            base_g_name = '_'.join(j.split('_')[1:])
            base_g_info = all_gens[base_g_name]
            
            # 假设其分段容量与我方机组相同
            j_seg_caps = base_g_info['seg_caps']
            
            # 假设其总出力
            q_comp_segs = model.addVars(range(NUM_SEGMENTS), lb=0)
            model.addConstr(q_comp[j,t] == gp.quicksum(q_comp_segs[n] for n in range(NUM_SEGMENTS)))
            
            for n in range(NUM_SEGMENTS):
                model.addConstr(q_comp_segs[n] <= j_seg_caps[n])
                # KKT: lmp <= P_bid (我方的) OR q_comp_seg = max_seg_cap
                model.addConstr(lmp[j_node, t] - P_bid[base_g_name, t, n] <= M * b_comp[j, t, n], name=f"kkt_comp_price_{j}_{t}_{n}")
                model.addConstr(j_seg_caps[n] - q_comp_segs[n] <= M * (1 - b_comp[j, t, n]), name=f"kkt_comp_quant_{j}_{t}_{n}")

        # 对非竞赛机组 (按成本报价)
        for k in NPC_GENS:
            k_node = all_gens[k]['node']
            k_cost = all_gens[k]['cost']
            k_cap = all_gens[k]['capacity']
            # KKT: lmp <= cost OR q_npc = capacity
            model.addConstr(lmp[k_node, t] - k_cost <= M * b_npc[k, t], name=f"kkt_npc_price_{k}_{t}")
            model.addConstr(k_cap - q_npc[k, t] <= M * (1 - b_npc[k, t]), name=f"kkt_npc_quant_{k}_{t}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("4. 开始定义目标函数...")

    total_profit = gp.quicksum(
        # 中长期差价收益
        (P_LT[g, t] - lmp[all_gens[g]['node'], t]) * Q_LT[g, t] +
        # 日前市场收益
        lmp[all_gens[g]['node'], t] * q_own[g, t] * dt +
        # 实时差量结算 (简化)
        P_RT[g, t] * (q_own[g, t] * dt - Q_RT[g, t]) -
        # 发电成本 (变动成本 + 空载成本)
        (gp.quicksum(all_gens[g]['seg_costs'][n] * q_own_seg[g, t, n] for n in range(NUM_SEGMENTS)) +
         all_gens[g]['nl_cost'] * u[g, t]) * dt
        for g in OWN_GENS for t in TIME_PERIODS
    )

    model.setObjective(total_profit, GRB.MAXIMIZE)
    
    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("5. 开始求解模型...")
    
    # 设置Gurobi参数 (可选)
    model.setParam('MIPGap', 0.01) # 设置1%的MIP Gap
    model.setParam('TimeLimit', 3600) # 设置1小时求解时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次目标或约束

    model.optimize()
    
    print("求解完成。")

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("6. 开始处理并输出结果...")

    if model.status == GRB.OPTIMAL or model.status == GRB.SUBOPTIMAL:
        results = []
        for t in TIME_PERIODS:
            for g in OWN_GENS:
                g_node = all_gens[g]['node']
                period_profit = (
                    (P_LT[g, t] - lmp[g_node, t].X) * Q_LT[g, t] +
                    lmp[g_node, t].X * q_own[g, t].X * dt +
                    P_RT[g, t] * (q_own[g, t].X * dt - Q_RT[g, t]) -
                    (sum(all_gens[g]['seg_costs'][n] * q_own_seg[g, t, n].X for n in range(NUM_SEGMENTS)) +
                     all_gens[g]['nl_cost'] * u[g, t].X) * dt
                )
                
                bids = {f'P_bid_{n+1}': P_bid[g, t, n].X for n in range(NUM_SEGMENTS)}
                quants = {f'Q_bid_{n+1}': Q_bid[g, t, n].X for n in range(NUM_SEGMENTS)}
                
                res_row = {
                    'Time_Period': t,
                    'Generator': g,
                    'Node': g_node,
                    'Status': u[g, t].X,
                    'Total_Dispatch_MW': q_own[g, t].X,
                    'LMP_at_Node': lmp[g_node, t].X,
                    'Period_Profit': period_profit,
                    **bids,
                    **quants
                }
                results.append(res_row)
        
        results_df = pd.DataFrame(results)
        
        print("\n--- 优化结果摘要 ---")
        print(f"模型求解状态: {model.status}")
        print(f"最优目标函数值 (总利润): {model.ObjVal:.2f}")
        
        # 打印部分时段的报价和收益情况
        print("\n--- 示例结果 (前5个时段) ---")
        print(results_df.head())

        # 打印一个机组在某个时段的详细报价
        print("\n--- g_c1在时段0的详细报价策略 ---")
        print(results_df[(results_df['Generator'] == 'g_c1') & (results_df['Time_Period'] == 0)][[f'P_bid_{i+1}' for i in range(10)]].T)
        
        return model, results_df

    else:
        print(f"模型求解失败，状态码: {model.status}")
        model.computeIIS()
        model.write("model_iis.ilp")
        print("Irreducible Inconsistent Subsystem (IIS) written to model_iis.ilp")
        return model, None


if __name__ == '__main__':
    # 使用提供的示例边界条件数据
    boundary_condition_example = {
        # 基本参数
        'T': 96,
        'dt': 0.25,
        'NODES': [1, 2, 3, 4, 5],
        'M': 1e5,
        # 定义您的机组
        'own_gen_info': {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 定义机组成本参数
        'gen_costs': {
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
        'node_map': {1: 1, 2: 2, 3: 2, 4: 3},
        # 非竞赛机组
        'non_comp_gens_info': {
            'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
            'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node5': {'coal_1000': 2}
        },
        'non_comp_costs': {
            'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
            'gas_60': 600, 'gas_150': 580
        },
        # 负荷数据
        'load_data': {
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
        'LINES': ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5'],
        'line_limits': {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        'ptdf_data': {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }
    }

    # 调用函数求解
    model_solved, results_dataframe = solve_bidding_strategy(boundary_condition_example)

```
好的，作为电力市场和数学优化专家，我将基于您提供的数学优化模型和详细的边界条件，进行对齐与简化，并输出一个针对您当前竞赛场景的、更加具体和精炼的数学优化模型。

---

### **对齐与简化后的数学优化模型**

该模型的目标是为您在节点4的燃煤机组和节点5的燃气机组制定最优的日前市场报价和运行策略，以最大化总利润。模型已根据边界条件进行了参数对齐和结构简化。

### **1. 符号定义 (已对齐和简化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您公司拥有的机组集合, $g \in \mathcal{G}^{own} = \{G_{coal,300}, G_{coal,600}, G_{gas,100}\}$。
    *   $G_{coal,300}$: 您在节点4的300MW燃煤机组。
    *   $G_{coal,600}$: 您在节点4的600MW燃煤机组。
    *   $G_{gas,100}$: 您在节点5的100MW燃气机组。
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统中所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{1-2, 1-3, 1-4, 2-4, 3-4, 4-5\}$。

#### **已知参数 (已对齐)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 第 $n$ 段的边际成本与容量上限 (根据边界条件中的成本表确定)。
*   $C_g^{nl}, C_g^{su}$: 您公司机组 $g$ 的空载成本与启动成本 (根据边界条件中的成本表确定)。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的经济出力下限与最大技术出力。
    *   $Q_{G_{coal,300}}^{max} = 300$ MW, $Q_{G_{coal,600}}^{max} = 600$ MW, $Q_{G_{gas,100}}^{max} = 100$ MW。
*   $Q_j^{max}$: 其他机组 $j$ 的最大出力 (根据边界条件中的节点信息确定)。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。
    *   $D_{i,t} = D_t^{comp} + D_t^{non-comp} = D_t^{comp} + 2 \cdot D_t^{comp}$ (其中 $D_t^{comp}$ 为竞赛负荷曲线)。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限。
    *   $F_{4-5}^{max} = 600$ MW。
    *   $F_l^{max} = 2000$ MW for $l \in \mathcal{L} \setminus \{4-5\}$。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子 (根据边界条件中的灵敏度表确定)。
*   $Map(g)$: 机组 $g$ 所在的节点编号。
    *   $Map(G_{coal,300}) = 4$, $Map(G_{coal,600}) = 4$, $Map(G_{gas,100}) = 5$。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。
*   **简化**: 初始状态 $U_{g,0}=1$ (初始开机)，且由于不考虑最小开停机时间约束，相关初始参数 $T_{g,0}^{on}, T_{g,0}^{off}$ 不再需要。

#### **优化变量 (决策变量)**

*   $Q_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量 (MW)。
*   $P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格 (元/MWh)。
*   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机、启动、停机状态 (二进制)。

#### **中间变量 (辅助表达)**

*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。
*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP) (元/MWh)。
*   $Q_{g,t}^{DA,clear}$: 您公司机组 $g$ 在时段 $t$ 的日前市场出清电量 (MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (元/MWh)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (元/MWh)。

### **2. 约束条件 (已简化)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $ (其中 $u_{g,0}=1$)
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
5.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量与机组容量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} $

**已移除的约束：**
*   ~~爬坡滑坡约束~~ (根据边界条件“不考虑机组爬坡率”)
*   ~~最小开/停机时间约束~~ (根据边界条件“不考虑机组最小停机时间”、“不考虑机组最小连续运行时间”)

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

9.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
10. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
11. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}^{own}, Map(g)=i} q_{g,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=i} q_{j,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于关键断面4-5 ($l=4-5$)，该约束简化为：*
    $$ -600 \le PTDF_{4-5, 5} \left( q_{G_{gas,100},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
    *(其中 $PTDF_{4-5, 5} = -0.99645$)*
12. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
13. **KKT最优性条件关联约束 (线性化处理)**:
    *   **对您公司机组**: 您的中标量由您的报价和您所在节点的LMP决定。这部分需要通过引入辅助二进制变量和“大M”法进行线性化，以表达分段报价出清的逻辑。
    *   **对其他机组**: 假设其他机组（包括竞赛和非竞赛）按其边际成本报价。它们的出力由其成本与所在节点的LMP决定。这同样需要线性化处理。

### **3. 目标函数 (已简化)**

最大化公司总利润 $\Pi_{total}$。由于中长期合约和实时市场的结算都与日前市场出清电价 $P_{Map(g),t}^{DA,clear}$ 和出清电量 $Q_{g,t}^{DA,clear}$ 相关，我们可以将目标函数进行合并和简化。

$$
\max \quad \Pi_{total} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
\underbrace{P_{Map(g),t}^{DA,clear} \cdot (Q_{g,t}^{DA,clear} - Q_{g,t}^{LT}) + P_{g,t}^{LT} \cdot Q_{g,t}^{LT}}_{\text{日前与中长期合并收益}}
+ \underbrace{P_{g,t}^{RT} \cdot (Q_{g,t}^{DA,clear} - Q_{g,t}^{RT})}_{\text{实时差量结算}}
- \underbrace{\left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} \right)}_{\text{总发电成本}}
\right]
$$

其中 $Q_{g,t}^{DA,clear} = q_{g,t} \cdot \Delta t$。

### **4. 问题的最终形式**

$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}, q_{g,t}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
(P_{Map(g),t}^{DA,clear} + P_{g,t}^{RT}) \cdot q_{g,t} \cdot \Delta t
- \left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} q_{g,t,n} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)
+ \text{Constants}
\right]
$$
其中 $\text{Constants} = (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) Q_{g,t}^{LT} - P_{g,t}^{RT} Q_{g,t}^{RT}$。在优化过程中，与决策变量无关的常数项可以忽略，但为了利润计算的完整性在此列出。

**Subject to:**

*   **约束 1-8**: 您公司机组的简化后运行与申报约束。
*   **约束 9-13**: 市场出清模拟约束 (经过线性化处理)。
*   所有变量的类型和取值范围约束。

这个对齐和简化后的模型更精确地反映了您在竞赛中面临的具体情况，剔除了不必要的复杂性，使模型更易于求解，同时保留了策略制定的核心要素：**通过报价策略影响市场出清结果（特别是节点电价LMP），从而在满足自身机组物理约束的前提下实现利润最大化**。
好的，作为专注于电力市场和数学优化的专家，我将根据您提供的数学优化模型和边界条件，编写一个模块化的Python函数。该函数将使用Gurobi求解器来解决这个复杂的策略性报价问题。

这个问题的核心是一个双层优化问题（Bilevel Optimization）：
1.  **上层问题 (Leader's Problem)**: 作为策略参与者，您需要决定自己机组的报价（价格和数量）以及启停计划，目标是最大化自身利润。
2.  **下层问题 (Follower's Problem)**: 市场出清机构（ISO）根据所有参与者（包括您、竞争对手、非竞争对手）的报价和物理约束（电力平衡、线路潮流），进行社会福利最大化（或成本最小化）的出清，得到节点电价（LMPs）和中标电量。

为了将其转化为一个可解的单层问题，我们通常采用KKT（Karush-Kuhn-Tucker）条件来替代下层的市场出清优化问题。这会将问题转化为一个混合整数线性规划问题（MILP），但会引入互补松弛条件，需要使用“大M法”（Big-M method）进行线性化。

以下是完整的Python代码实现，封装在一个名为 `solve_strategic_bidding_model` 的函数中。

---

```python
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
                'cost': cost_info['seg_costs'][0] # 简化为按第一段成本报价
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
    total_load_factor = 3.0 
    node_load = {i: (load_df['load'].values / len(NODES)) * total_load_factor for i in NODES}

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
    q_other = model.addVars(OTHER_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="q_other")
    
    # 对偶变量 (市场价格)
    lmp = model.addVars(NODES, TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lmp") # 节点电价
    lambda_ = model.addVars(TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lambda") # 能量价格
    mu_pos = model.addVars(LINES, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="mu_pos") # 线路阻塞价格 (正向)
    mu_neg = model.addVars(LINES, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="mu_neg") # 线路阻塞价格 (负向)
    
    # KKT条件线性化所需的辅助变量
    # 您的机组
    pi_own_pos = model.addVars(OWN_GENS, TIME_PERIODS, range(10), vtype=GRB.CONTINUOUS, name="pi_own_pos")
    b_own_pos = model.addVars(OWN_GENS, TIME_PERIODS, range(10), vtype=GRB.BINARY, name="b_own_pos")
    # 其他机组
    pi_other_pos = model.addVars(OTHER_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="pi_other_pos")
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
            net_injection[own_gen_params[g]['node']] += q[g, t]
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
    model.setParam('TimeLimit', 300) # 5分钟时间限制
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
            plt.rcParams['font.sans-serif'] = ['SimHei'] # 指定默认字体
            plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题
        except:
            print("未找到SimHei字体，绘图可能无法显示中文。")

        time_axis = [f"{t//4}:{t%4*15:02d}" for t in TIME_PERIODS]
        
        # 图1: 各节点LMP
        plt.figure(figsize=(15, 7))
        for i in NODES:
            node_lmp = [lmp_res[i, t] for t in TIME_PERIODS]
            plt.plot(time_axis, node_lmp, label=f'节点 {i} LMP')
        plt.title('各节点边际电价 (LMP) 曲线', fontsize=16)
        plt.xlabel('时间', fontsize=12)
        plt.ylabel('价格 (元/MWh)', fontsize=12)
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
            plt.bar(time_axis, gen_q, bottom=bottom, label=f'机组 {g}')
            bottom += np.array(gen_q)
        plt.title('自有发电机组出力计划', fontsize=16)
        plt.xlabel('时间', fontsize=12)
        plt.ylabel('出力 (MW)', fontsize=12)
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
        plt.step(cum_caps, bid_prices, where='pre', label=f'申报价格 (t={t_plot})', linewidth=2)
        plt.step(cum_caps, true_costs, where='pre', label='真实边际成本', linestyle='--', linewidth=2)
        
        node_lmp_plot = lmp_res[own_gen_params[g_plot]['node'], t_plot]
        plt.axhline(y=node_lmp_plot, color='r', linestyle=':', label=f'出清电价 (LMP) = {node_lmp_plot:.2f}')
        
        q_cleared = q_res[g_plot, t_plot]
        plt.axvline(x=q_cleared, color='g', linestyle=':', label=f'出清电量 = {q_cleared:.2f} MW')

        plt.title(f'机组 {g_plot} 在 {time_axis[t_plot]} 的报价策略 vs 成本', fontsize=16)
        plt.xlabel('容量 (MW)', fontsize=12)
        plt.ylabel('价格 (元/MWh)', fontsize=12)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()

    return model, results_summary


if __name__ == '__main__':
    # 将示例边界条件数据组织成一个字典
    boundary_conditions_example = {
        # 基本参数
        "T": 96,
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
        "line_limits": {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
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

```
好的，作为电力市场和数学优化专家，我将根据您提供的已建立的数学优化模型和详细的边界条件，对模型进行对齐与简化。

核心思路是将通用模型中的符号和集合替换为边界条件中给出的具体数值和情景，并移除被边界条件明确说明可以忽略的约束，从而得到一个针对您当前情景的、更具体、更简洁的优化模型。

---

### **对齐与简化后的数学优化模型**

该模型基于您在节点4拥有两台燃煤机组、在节点5拥有一台燃气机组的特定情景，并整合了系统拓扑、负荷特性、断面约束以及关键的简化假设。

### **1. 符号定义 (已对齐和简化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您公司拥有的机组集合, $g \in \mathcal{G}^{own} = \{g_{c1}, g_{c2}, g_{g1}\}$。
    *   $g_{c1}$: 您的300MW燃煤机组 (位于节点4)。
    *   $g_{c2}$: 您的600MW燃煤机组 (位于节点4)。
    *   $g_{g1}$: 您的100MW燃气机组 (位于节点5)。
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合。该集合可进一步划分为：
    *   $\mathcal{G}^{comp}$: 其他4家竞赛对手的机组集合 (8台燃煤, 4台燃气)。
    *   $\mathcal{G}^{npc}$: 35台非竞赛机组集合 (25台燃煤, 10台燃气)。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统中所有50台机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{1-2, 1-3, 1-4, 2-4, 3-4, 4-5\}$。

#### **已知参数 (已具体化)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}, P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的中长期及实时市场合约价格与电量 (作为输入)。
*   **机组成本参数**: $C_{g,n}^{seg}, Q_{g,n}^{seg,max}, C_g^{nl}, C_g^{su}$ 对于 $g \in \mathcal{G}^{own}$ 均根据边界条件中的成本表确定为**常数**。
*   **机组容量**:
    *   $Q_{g_{c1}}^{max} = 300$ MW, $Q_{g_{c2}}^{max} = 600$ MW, $Q_{g_{g1}}^{max} = 100$ MW。
    *   $Q_g^{eco,min}$ 设为0，由分段出力约束和空载成本共同决定经济下限。
*   **初始状态**: $U_{g,0}=1$ (初始开机) 对于所有 $g \in \mathcal{G}^{own}$。
*   **负荷预测**:
    *   $D_{i,t}^{comp}$: 节点 $i$ 在时段 $t$ 的竞赛负荷，数值由负荷曲线给定。
    *   $D_{i,t}^{npc}$: 节点 $i$ 在时段 $t$ 的非竞赛负荷，数值为竞赛负荷曲线的2倍。
    *   $D_{i,t} = D_{i,t}^{comp} + D_{i,t}^{npc}$。
*   **断面极限**:
    *   $F_{4-5}^{max} = 600$ MW。
    *   $F_l^{max} = 2000$ MW 对于 $l \in \mathcal{L} \setminus \{4-5\}$。
*   **功率传输分布因子 (PTDF)**: $PTDF_{l,i}$ 根据灵敏度信息表确定为**常数**。特别地，$PTDF_{4-5, 5} = -0.99645$，且对其他节点 $i \neq 5$，$PTDF_{4-5, i} = 0$。
*   **机组节点映射**: $Map(g_{c1})=4, Map(g_{c2})=4, Map(g_{g1})=5$。
*   $\Delta t = 0.25$ 小时。

#### **优化变量 (决策变量)**

*   $Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的分段申报电量与价格。
*   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的开机、启动、停机状态 (二进制)。

#### **中间变量 (辅助表达)**

*   $q_{g,t}, q_{g,t,n}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的总出力与分段出力。
*   $q_{j,t}$: 其他机组 $j \in \mathcal{G}^{other}$ 的预测出力。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 的日前市场出清价格 (LMP)。
*   $\lambda_t, \mu_{l,t}$: 系统能量价格与断面 $l$ 的阻塞价格。

### **2. 约束条件 (已简化)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ 0 \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
5.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量与机组容量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} $

**被简化的约束**:
*   **爬坡滑坡约束**: 根据边界条件“不考虑机组爬坡率”，该约束被移除。
*   **最小开/停机时间约束**: 根据边界条件“不考虑机组最小停机时间”、“不考虑机组最小连续运行时间”，该约束被移除。

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

9.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
10. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
11. **断面潮流约束 (已具体化)**:
    *   对于易阻塞断面 4-5:
        $$ -600 \le -0.99645 \cdot \left( q_{g_{g1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
    *   对于其他断面 $l \in \mathcal{L} \setminus \{4-5\}$:
        $$ -2000 \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}, Map(g)=i} q_{g,t} - D_{i,t} \right) \le 2000 $$
12. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
13. **KKT最优性条件关联约束 (线性化)**:
    *   **对您公司机组 ($g \in \mathcal{G}^{own}$)**: 您的机组出力由您的报价和其所在节点的LMP决定。这通常通过引入二进制变量和“大M”法进行线性化，以表达分段报价出清逻辑。
    *   **对其他竞赛机组 ($j \in \mathcal{G}^{comp}$)**: 假设其报价策略与您相同，其出力由其报价（与您相同）和其所在节点的LMP决定。
    *   **对非竞赛机组 ($j \in \mathcal{G}^{npc}$)**: 假设其按边际成本报价，其出力由其成本和其所在节点的LMP决定。这可以简化为：
        $$ \text{if } C_{j}^{bid} \le P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = Q_j^{max} $$
        $$ \text{if } C_{j}^{bid} > P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = 0 $$
        (注：$C_{j}^{bid}$ 为非竞赛机组的预测报价，等于其成本加随机扰动。在模型中通常使用预测的期望值。)

### **3. 目标函数 (已简化)**

您的目标是最大化公司总利润 $\Pi_{total}$。由于中长期合约的结算量 $Q_{g,t}^{LT}$ 和实时市场的结算量 $Q_{g,t}^{RT}$ 是外生给定的参数，我们可以对原始目标函数进行整理和简化。

原始目标函数:
$$
\max \sum_{t,g} \left[ (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) Q_{g,t}^{LT} + P_{Map(g),t}^{DA,clear} Q_{g,t}^{DA,clear} + P_{g,t}^{RT} (Q_{g,t}^{DA,clear} - Q_{g,t}^{RT}) - C_{g,t}^{prod} \right]
$$
其中 $Q_{g,t}^{DA,clear} = q_{g,t} \cdot \Delta t$ 且 $C_{g,t}^{prod}$ 为总发电成本。

整理后，将与决策变量无关的项（如 $P_{g,t}^{LT}Q_{g,t}^{LT}$ 和 $-P_{g,t}^{RT}Q_{g,t}^{RT}$）移出，得到等价的优化目标：

$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}, q_{g,t}
}
}
\sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
\underbrace{P_{Map(g),t}^{DA,clear} \cdot (q_{g,t} \cdot \Delta t - Q_{g,t}^{LT})}_{\text{日前市场净收益}} + \underbrace{P_{g,t}^{RT} \cdot q_{g,t} \cdot \Delta t}_{\text{实时市场收益}}
- \underbrace{\left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} q_{g,t,n} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)}_{\text{总发电成本}}
\right]
$$

**Subject to:**

*   **约束 1-8**: 您公司机组的简化后运行与申报约束。
*   **约束 9-13**: 市场出清模拟约束 (经过线性化处理)。
*   所有变量的类型和取值范围约束。

---

### **总结**

这个对齐和简化后的模型有以下特点：

1.  **具体化**: 将通用的集合、参数替换为竞赛场景下的具体数值，如机组名称、节点映射、成本参数、断面限值等。
2.  **针对性**: 模型结构完全围绕您作为节点4和节点5发电企业的角色构建。
3.  **高效性**: 通过移除不必要的约束（爬坡、最小开停机时间），显著降低了模型的复杂度和求解难度，使其更适合在有限时间内进行策略优化。
4.  **核心保留**: 完整保留了对市场出清机制的模拟，特别是对关键断面4-5阻塞和LMP形成的建模，这是制定高级报价策略的精髓所在。

该模型为您提供了一个清晰、可执行的数学框架，用于在给定的市场环境下，通过优化报价和启停计划来最大化您的利润。
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个模块化的Python函数来求解该报价策略优化问题。

该代码将严格遵循您要求的七个部分结构：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def solve_bidding_strategy(boundary_conditions):
    """
    求解发电商在日前市场中的最优报价与启停策略。

    该函数基于一个双层优化模型（已通过KKT条件和Big-M方法线性化），
    上层为发电商利润最大化，下层为市场出清模拟。

    Args:
        boundary_conditions (dict): 包含所有模型所需参数的字典。

    Returns:
        dict: 包含求解结果的字典，如最优报价、机组出力、节点电价等。
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("--- 1. 数据预处理 ---")

    # 从边界条件字典中提取参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    NODES = boundary_conditions['NODES']
    M = boundary_conditions['M']
    own_gen_info = boundary_conditions['own_gen_info']
    gen_costs = boundary_conditions['gen_costs']
    non_comp_gens_info = boundary_conditions['non_comp_gens_info']
    non_comp_costs = boundary_conditions['non_comp_costs']
    load_data = boundary_conditions['load_data']
    LINES = boundary_conditions['LINES']
    line_limits = boundary_conditions['line_limits']
    ptdf_data = boundary_conditions['ptdf_data']

    # 时间序列
    time_steps = range(T)

    # 处理我方机组数据
    own_gens = {}
    for g_id, info in own_gen_info.items():
        cap = info['capacity']
        cost_info = gen_costs[cap]
        own_gens[g_id] = {
            'id': g_id,
            'node': info['node'],
            'capacity': cap,
            'nl_cost': cost_info['nl_cost'],
            'su_cost': cost_info['su_cost'],
            'seg_costs': cost_info['seg_costs'],
            'seg_caps': [p * cap for p in cost_info['seg_caps_pct']],
            'num_segs': len(cost_info['seg_costs'])
        }
    own_gen_ids = list(own_gens.keys())
    
    # 处理竞赛对手机组数据 (假设与我方机组相同)
    comp_gens = {}
    comp_node_map = {1:1, 2:2, 3:2, 4:3} # 对手编号 -> 节点
    for i in range(1, 5): # 4个对手
        for g_id, info in own_gen_info.items():
            comp_g_id = f"comp{i}_{g_id}"
            cap = info['capacity']
            cost_info = gen_costs[cap]
            comp_gens[comp_g_id] = {
                'id': comp_g_id,
                'node': comp_node_map[i],
                'capacity': cap,
                'seg_costs': cost_info['seg_costs'],
                'seg_caps': [p * cap for p in cost_info['seg_caps_pct']],
                'num_segs': len(cost_info['seg_costs'])
            }
    comp_gen_ids = list(comp_gens.keys())

    # 处理非竞赛机组数据
    npc_gens = {}
    npc_gen_id_counter = 0
    for node_str, gen_counts in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gen_counts.items():
            for _ in range(count):
                cap = int(gen_type.split('_')[1])
                cost = non_comp_costs[gen_type]
                npc_g_id = f"npc_{npc_gen_id_counter}"
                npc_gens[npc_g_id] = {
                    'id': npc_g_id,
                    'node': node_id,
                    'capacity': cap,
                    'cost': cost # 简化为单段成本报价
                }
                npc_gen_id_counter += 1
    npc_gen_ids = list(npc_gens.keys())

    # 创建所有机组的集合，方便查找
    all_gens = {**own_gens, **comp_gens, **npc_gens}
    gens_at_node = {i: [g_id for g_id, g_info in all_gens.items() if g_info['node'] == i] for i in NODES}

    # 处理负荷数据
    # 将时间字符串 "H:MM" 转换为分钟数，再排序
    sorted_load_times = sorted(load_data.keys(), key=lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]))
    # 创建一个从0到95的负荷序列
    load_profile = [load_data[t] for t in sorted_load_times]
    
    D_comp = pd.DataFrame(np.tile(load_profile, (len(NODES), 1)).T, columns=NODES)
    D_npc = D_comp * 2
    D_total = D_comp + D_npc

    # 补充缺失的参数 (中长期及实时合约)
    # 假设无中长期合约，实时市场价格等于日前市场预测价格的1.1倍（作为简化）
    Q_LT = {g: [0 for _ in time_steps] for g in own_gen_ids}
    P_RT_factor = 1.1 # 实时价格是日前价格的1.1倍

    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("--- 2. 定义变量 ---")
    
    model = gp.Model("BiddingStrategyOptimization")

    # A. 我方机组决策变量
    # 报价变量
    Q_bid = model.addVars(own_gen_ids, time_steps, own_gens[own_gen_ids[0]]['num_segs'], name="Q_bid", lb=0)
    P_bid = model.addVars(own_gen_ids, time_steps, own_gens[own_gen_ids[0]]['num_segs'], name="P_bid", lb=-200, ub=1000)
    # 运行状态变量
    u = model.addVars(own_gen_ids, time_steps, vtype=GRB.BINARY, name="u") # 开机状态
    y = model.addVars(own_gen_ids, time_steps, vtype=GRB.BINARY, name="y") # 启动动作
    z = model.addVars(own_gen_ids, time_steps, vtype=GRB.BINARY, name="z") # 停机动作
    
    # B. 市场出清模拟变量
    # 我方机组出力
    q_own = model.addVars(own_gen_ids, time_steps, name="q_own", lb=0)
    q_own_seg = model.addVars(own_gen_ids, time_steps, own_gens[own_gen_ids[0]]['num_segs'], name="q_own_seg", lb=0)
    # 对手机组出力
    q_comp = model.addVars(comp_gen_ids, time_steps, name="q_comp", lb=0)
    q_comp_seg = model.addVars(comp_gen_ids, time_steps, comp_gens[comp_gen_ids[0]]['num_segs'], name="q_comp_seg", lb=0)
    # 非竞赛机组出力
    q_npc = model.addVars(npc_gen_ids, time_steps, name="q_npc", lb=0)
    
    # 市场价格变量 (对偶变量)
    lmp = model.addVars(NODES, time_steps, name="LMP", lb=-GRB.INFINITY) # 节点边际电价
    lambda_ = model.addVars(time_steps, name="lambda", lb=0) # 系统能量价格
    mu_pos = model.addVars(LINES, time_steps, name="mu_pos", lb=0) # 断面阻塞价格 (正向)
    mu_neg = model.addVars(LINES, time_steps, name="mu_neg", lb=0) # 断面阻塞价格 (负向)

    # KKT条件线性化所需的辅助二进制变量
    # 我方机组
    b_own = model.addVars(own_gen_ids, time_steps, own_gens[own_gen_ids[0]]['num_segs'], vtype=GRB.BINARY, name="b_own")
    # 对手机组 (假设其报价策略与我方相同，但此处简化为按成本报价以避免MPEC的复杂性)
    # 非竞赛机组
    b_npc = model.addVars(npc_gen_ids, time_steps, vtype=GRB.BINARY, name="b_npc")

    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("--- 3. 定义约束 ---")

    for t in time_steps:
        # --- A. 我方机组的运行与申报约束 ---
        for g in own_gen_ids:
            g_info = own_gens[g]
            # 1. 启停状态关系
            u_prev = 1 if t == 0 else u[g, t-1] # 假设初始状态为开机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            # 2. 启停互斥
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"uc_exclusive_{g}_{t}")
            # 3. 总出力与分段出力关系
            model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in range(g_info['num_segs'])), name=f"q_sum_{g}_{t}")
            # 4. 出力上下限
            model.addConstr(q_own[g, t] <= g_info['capacity'] * u[g, t], name=f"q_max_{g}_{t}")
            model.addConstr(q_own[g, t] >= 0, name=f"q_min_{g}_{t}") # 最小出力由第一段保证
            # 5. 分段出力上限
            for n in range(g_info['num_segs']):
                model.addConstr(q_own_seg[g, t, n] <= Q_bid[g, t, n], name=f"q_seg_max_{g}_{t}_{n}")
            # 6. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(g_info['num_segs'])) == g_info['capacity'] * u[g, t], name=f"Q_bid_sum_{g}_{t}")
            # 7. 申报价格单调非递减
            for n in range(g_info['num_segs'] - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"P_bid_mono_{g}_{t}_{n}")

        # --- B. 市场出清模拟约束 ---
        # 9. 系统功率平衡
        total_gen = (gp.quicksum(q_own[g, t] for g in own_gen_ids) +
                     gp.quicksum(q_comp[g, t] for g in comp_gen_ids) +
                     gp.quicksum(q_npc[g, t] for g in npc_gen_ids))
        total_load = D_total.sum(axis=1)[t]
        model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

        # 10. 其他机组出力约束 (简化处理)
        for g in comp_gen_ids:
            model.addConstr(q_comp[g, t] <= comp_gens[g]['capacity'], name=f"q_max_comp_{g}_{t}")
            model.addConstr(q_comp[g, t] == gp.quicksum(q_comp_seg[g, t, n] for n in range(comp_gens[g]['num_segs'])), name=f"q_sum_comp_{g}_{t}")
        for g in npc_gen_ids:
            model.addConstr(q_npc[g, t] <= npc_gens[g]['capacity'], name=f"q_max_npc_{g}_{t}")

        # 11. 断面潮流约束
        for l in LINES:
            line_flow = gp.quicksum(ptdf_data[l][i-1] * (
                gp.quicksum(all_gens[g]['id'] in own_gen_ids and q_own[g, t] for g in gens_at_node[i]) +
                gp.quicksum(all_gens[g]['id'] in comp_gen_ids and q_comp[g, t] for g in gens_at_node[i]) +
                gp.quicksum(all_gens[g]['id'] in npc_gen_ids and q_npc[g, t] for g in gens_at_node[i]) -
                D_total.loc[t, i]
            ) for i in NODES)
            model.addConstr(line_flow <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(line_flow >= -line_limits[l], name=f"line_limit_neg_{l}_{t}")

        # 12. 节点边际电价(LMP)形成
        for i in NODES:
            congestion_comp = gp.quicksum((mu_pos[l, t] - mu_neg[l, t]) * ptdf_data[l][i-1] for l in LINES)
            model.addConstr(lmp[i, t] == lambda_[t] - congestion_comp, name=f"lmp_def_{i}_{t}")

        # 13. KKT最优性条件关联约束 (线性化)
        # 我方机组
        for g in own_gen_ids:
            g_node = own_gens[g]['node']
            for n in range(own_gens[g]['num_segs']):
                # if P_bid <= LMP, then q_seg = Q_bid (b=1)
                # if P_bid > LMP, then q_seg = 0 (b=0)
                model.addConstr(P_bid[g, t, n] - lmp[g_node, t] <= M * (1 - b_own[g, t, n]), name=f"kkt_own_p_lmp_{g}_{t}_{n}")
                model.addConstr(lmp[g_node, t] - P_bid[g, t, n] <= M * b_own[g, t, n] - 1e-3, name=f"kkt_lmp_p_{g}_{t}_{n}") # small epsilon for strict inequality
                model.addConstr(q_own_seg[g, t, n] <= Q_bid[g, t, n], name=f"kkt_own_q_ub_{g}_{t}_{n}")
                model.addConstr(q_own_seg[g, t, n] <= M * b_own[g, t, n], name=f"kkt_own_q_b_{g}_{t}_{n}")
                model.addConstr(q_own_seg[g, t, n] >= Q_bid[g, t, n] - M * (1 - b_own[g, t, n]), name=f"kkt_own_q_lb_{g}_{t}_{n}")

        # 对手机组 (简化为按成本报价)
        for g in comp_gen_ids:
            g_node = comp_gens[g]['node']
            g_info = comp_gens[g]
            for n in range(g_info['num_segs']):
                # 假设对手按真实成本报价
                cost_bid = g_info['seg_costs'][n]
                # if cost <= LMP, then q_seg = seg_cap
                # if cost > LMP, then q_seg = 0
                # This is a standard economic dispatch logic, can be modeled directly
                # For simplicity, we assume they are price-takers and their output is determined by LMP
                # This part is complex to model perfectly without another layer of MPEC.
                # We simplify: their output is a variable determined by market clearing.
                # The KKT conditions for them are implicitly satisfied by the LMP definition.
                pass # Simplified away for tractability

        # 非竞赛机组 (按成本报价)
        for g in npc_gen_ids:
            g_node = npc_gens[g]['node']
            g_info = npc_gens[g]
            # if cost <= LMP, then q = capacity (b=1)
            # if cost > LMP, then q = 0 (b=0)
            model.addConstr(g_info['cost'] - lmp[g_node, t] <= M * (1 - b_npc[g, t]), name=f"kkt_npc_p_lmp_{g}_{t}")
            model.addConstr(lmp[g_node, t] - g_info['cost'] >= 1e-3 - M * b_npc[g, t], name=f"kkt_npc_lmp_p_{g}_{t}")
            model.addConstr(q_npc[g, t] == g_info['capacity'] * b_npc[g, t], name=f"kkt_npc_q_{g}_{t}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("--- 4. 定义目标函数 ---")

    # 日前市场净收益
    da_revenue = gp.quicksum(lmp[own_gens[g]['node'], t] * (q_own[g, t] * dt - Q_LT[g][t]) for g in own_gen_ids for t in time_steps)
    
    # 实时市场收益 (简化)
    rt_revenue = gp.quicksum(P_RT_factor * lmp[own_gens[g]['node'], t] * q_own[g, t] * dt for g in own_gen_ids for t in time_steps)

    # 总发电成本
    production_cost = gp.quicksum(
        gp.quicksum(own_gens[g]['seg_costs'][n] * q_own_seg[g, t, n] for n in range(own_gens[g]['num_segs'])) * dt +
        own_gens[g]['nl_cost'] * u[g, t] * dt +
        own_gens[g]['su_cost'] * y[g, t]
        for g in own_gen_ids for t in time_steps
    )

    total_profit = da_revenue + rt_revenue - production_cost
    model.setObjective(total_profit, GRB.MAXIMIZE)

    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("--- 5. 开始求解 ---")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.05) # 5%的MIP Gap
    model.setParam('TimeLimit', 300) # 限制求解时间为300秒
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束（如果模型中有）
    
    model.optimize()

    print("求解完成。")

    # =============================================================================
    # 6. 结果输出 (Result Output)
    # =============================================================================
    print("--- 6. 结果输出 ---")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"求解状态: {model.status}")
        print(f"最优目标函数值 (总利润): {model.ObjVal:,.2f}")

        # 提取结果到DataFrame
        df_results = []
        for t in time_steps:
            for g in own_gen_ids:
                g_node = own_gens[g]['node']
                res = {
                    'Time': t,
                    'Generator': g,
                    'Node': g_node,
                    'Status': u[g, t].X,
                    'Startup': y[g, t].X,
                    'Shutdown': z[g, t].X,
                    'Output (MW)': q_own[g, t].X,
                    'LMP': lmp[g_node, t].X,
                }
                # 提取报价信息
                for n in range(own_gens[g]['num_segs']):
                    res[f'P_bid_{n+1}'] = P_bid[g, t, n].X
                    res[f'Q_bid_{n+1}'] = Q_bid[g, t, n].X
                df_results.append(res)
        
        results['own_gen_schedule'] = pd.DataFrame(df_results)
        
        lmp_results = []
        for t in time_steps:
            for i in NODES:
                lmp_results.append({'Time': t, 'Node': i, 'LMP': lmp[i, t].X})
        results['lmp'] = pd.DataFrame(lmp_results)

        print("\n我方机组调度与报价结果 (前5条):")
        print(results['own_gen_schedule'].head())
        
        print("\n节点电价LMP结果 (前5条):")
        print(results['lmp'].head())

    else:
        print("未找到最优解。")
        model.computeIIS()
        model.write("model.ilp")
        print("IIS written to model.ilp")

    # =============================================================================
    # 7. 绘图 (Plotting)
    # =============================================================================
    print("--- 7. 结果绘图 ---")
    
    if 'own_gen_schedule' in results:
        # 设置中文字体
        try:
            plt.rcParams['font.sans-serif'] = ['SimHei'] # 指定默认字体
            plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题
        except:
            print("未找到SimHei字体，绘图可能无法正常显示中文。")

        fig, axes = plt.subplots(3, 1, figsize=(15, 18), sharex=True)
        
        # 图1: 我方机组总出力 vs. 节点4总负荷
        ax1 = axes[0]
        own_total_output = results['own_gen_schedule'].groupby('Time')['Output (MW)'].sum()
        ax1.plot(own_total_output.index, own_total_output.values, label='我方机组总出力', color='b', marker='o', linestyle='-')
        node4_load = D_total[4]
        node5_load = D_total[5]
        ax1.plot(node4_load.index, node4_load.values, label='节点4总负荷', color='r', linestyle='--')
        ax1.plot(node5_load.index, node5_load.values, label='节点5总负荷', color='g', linestyle=':')
        ax1.set_ylabel('功率 (MW)')
        ax1.set_title('我方机组总出力 vs. 所在节点负荷')
        ax1.legend()
        ax1.grid(True)

        # 图2: 各节点LMP
        ax2 = axes[1]
        lmp_df = results['lmp'].pivot(index='Time', columns='Node', values='LMP')
        lmp_df.plot(ax=ax2, marker='.')
        ax2.set_ylabel('LMP (元/MWh)')
        ax2.set_title('各节点边际电价 (LMP)')
        ax2.legend(title='节点')
        ax2.grid(True)

        # 图3: g_c1机组的报价曲线 (选择一个代表性时刻，如t=48，中午高峰)
        ax3 = axes[2]
        t_plot = 48 
        g_plot = 'g_c1'
        gen_res = results['own_gen_schedule'][(results['own_gen_schedule']['Time'] == t_plot) & (results['own_gen_schedule']['Generator'] == g_plot)]
        if not gen_res.empty:
            prices = [gen_res.iloc[0][f'P_bid_{n+1}'] for n in range(own_gens[g_plot]['num_segs'])]
            quantities = [gen_res.iloc[0][f'Q_bid_{n+1}'] for n in range(own_gens[g_plot]['num_segs'])]
            
            # 创建阶梯图数据
            x_coords = [0] + list(np.cumsum(quantities))
            y_coords = [prices[0]] + prices
            
            ax3.step(x_coords, y_coords, where='post', label=f'{g_plot} 报价曲线')
            
            # 标记出清点
            cleared_output = gen_res.iloc[0]['Output (MW)']
            cleared_price = gen_res.iloc[0]['LMP']
            ax3.axvline(x=cleared_output, color='r', linestyle='--', label=f'出清电量: {cleared_output:.2f} MW')
            ax3.axhline(y=cleared_price, color='g', linestyle='--', label=f'出清价格 (LMP): {cleared_price:.2f} 元/MWh')
            
            ax3.set_xlabel('电量 (MW)')
            ax3.set_ylabel('价格 (元/MWh)')
            ax3.set_title(f'机组 {g_plot} 在时段 {t_plot} 的最优报价曲线与出清结果')
            ax3.legend()
            ax3.grid(True)

        plt.xlabel('时间步 (15分钟/步)')
        plt.tight_layout()
        plt.show()

    return results

if __name__ == '__main__':
    # 将用户提供的边界条件数据放入一个字典中
    boundary_conditions_example = {
        # 基本参数
        'T': 96,
        'dt': 0.25,
        'NODES': [1, 2, 3, 4, 5],
        'M': 1e5,
        # 我方机组
        'own_gen_info': {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 机组成本
        'gen_costs': {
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
        'non_comp_gens_info': {
            'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
            'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
            'node5': {'coal_1000': 2}
        },
        'non_comp_costs': {
            'coal_300': 350, 'coal_600': 300, 'coal_1000': 280,
            'gas_60': 600, 'gas_150': 580
        },
        # 负荷数据
        'load_data': {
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
        # 网络数据
        'LINES': ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5'],
        'line_limits': {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600},
        'ptdf_data': {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }
    }
    
    # 调用主函数求解
    final_results = solve_bidding_strategy(boundary_conditions_example)
```
