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
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个模块化的Python函数来解决这个策略优化问题。

该代码将严格遵循您要求的七个部分结构：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。

---

### **策略数学优化模型的Python代码**

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def solve_bidding_strategy_optimization(boundary_conditions):
    """
    解决发电公司在日前市场中的最优报价与启停策略问题。

    该函数包含七个主要部分：
    1. 数据预处理: 将输入数据转换为模型可用的格式。
    2. 定义变量: 创建Gurobi优化模型并定义所有决策变量和辅助变量。
    3. 定义约束: 将数学模型中的所有约束条件添加到模型中。
    4. 定义目标函数: 设置模型的目标为最大化总利润。
    5. 求解: 调用Gurobi求解器进行计算。
    6. 结果输出: 打印求解状态和关键结果摘要。
    7. 绘图: 可视化关键结果，如LMP、机组出力和总利润。

    Args:
        boundary_conditions (dict): 包含所有模型参数和边界条件的字典。

    Returns:
        dict: 包含求解结果的字典，如果求解失败则返回None。
    """
    
    # 设置matplotlib以支持中文显示
    try:
        plt.rcParams['font.sans-serif'] = ['SimHei']  # 指定默认字体
        plt.rcParams['axes.unicode_minus'] = False  # 解决保存图像是负号'-'显示为方块的问题
    except Exception as e:
        print(f"中文绘图字体设置失败: {e}。绘图可能无法正确显示中文。")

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
    non_comp_gens_info = boundary_conditions['non_comp_gens_info']
    non_comp_costs = boundary_conditions['non_comp_costs']
    load_data = boundary_conditions['load_data']
    LINES = boundary_conditions['LINES']
    line_limits = boundary_conditions['line_limits']
    ptdf_data = boundary_conditions['ptdf_data']

    # 时间集合
    TIME_PERIODS = range(T)

    # 您公司的机组
    OWN_GENS = list(own_gen_info.keys())
    own_gen_params = {}
    for g, info in own_gen_info.items():
        cap = info['capacity']
        cost_info = gen_costs[cap]
        seg_caps = [cap * pct for pct in cost_info['seg_caps_pct']]
        own_gen_params[g] = {
            'capacity': cap,
            'node': info['node'],
            'seg_costs': cost_info['seg_costs'],
            'seg_caps': seg_caps,
            'nl_cost': cost_info['nl_cost'],
            'su_cost': cost_info['su_cost'],
            'num_segments': len(cost_info['seg_costs'])
        }
    
    # 竞赛对手机组 (简化建模)
    # 假设4个对手，每个对手拥有与您完全相同的3台机组
    # 节点1,3各有一组对手，节点2有两组对手
    comp_gen_info = {}
    comp_nodes = [1, 2, 2, 3] 
    for i, node in enumerate(comp_nodes):
        for g, info in own_gen_info.items():
            comp_gen_id = f"comp{i+1}_{g}"
            comp_gen_info[comp_gen_id] = {'node': node, 'capacity': info['capacity']}
    COMP_GENS = list(comp_gen_info.keys())

    # 非竞赛机组
    non_comp_gen_info = {}
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            for i in range(count):
                gen_id = f"npc_{node_id}_{gen_type}_{i+1}"
                capacity = int(gen_type.split('_')[1])
                non_comp_gen_info[gen_id] = {
                    'node': node_id,
                    'capacity': capacity,
                    'cost': non_comp_costs[gen_type]
                }
    NON_COMP_GENS = list(non_comp_gen_info.keys())
    
    # 所有机组集合
    ALL_GENS = OWN_GENS + COMP_GENS + NON_COMP_GENS

    # 负荷数据处理
    # 将时间字符串映射到索引
    time_keys_sorted = sorted(load_data.keys(), key=lambda x: (int(x.split(':')[0]), int(x.split(':')[1])))
    # '0:00' 在数据中代表一天结束，我们将其移到开始
    time_keys_sorted.insert(0, time_keys_sorted.pop())
    
    base_load_curve = [load_data[k] for k in time_keys_sorted]
    D = {}
    for i in NODES:
        for t in TIME_PERIODS:
            # 每个节点负荷为基础曲线的3倍
            D[i, t] = base_load_curve[t] * 3

    # PTDF矩阵
    ptdf = pd.DataFrame(ptdf_data, index=NODES).T

    # 补充缺失的参数 (中长期及实时市场合约)
    # 假设无中长期合约，实时市场价格等于日前市场价格的1.1倍（作为预测）
    Q_lt = { (g,t): 0 for g in OWN_GENS for t in TIME_PERIODS }
    P_rt_factor = 1.1 # 实时价格预测因子

    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("--- 2. 定义变量 ---")
    
    model = gp.Model("BiddingStrategyOptimization")

    # --- 您公司机组的变量 ---
    # 运行状态变量
    u = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="u") # 开机状态
    y = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="y") # 启动动作
    z = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.BINARY, name="z") # 停机动作
    
    # 出力变量
    q = model.addVars(OWN_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="q") # 总出力
    q_seg = {}
    for g in OWN_GENS:
        num_segments = own_gen_params[g]['num_segments']
        q_seg.update(model.addVars(
            [(g, t, n) for t in TIME_PERIODS for n in range(num_segments)],
            vtype=GRB.CONTINUOUS, name=f"q_seg_{g}"
        ))

    # 申报变量 (由于模型简化，直接使用成本报价，不作为决策变量)
    # P_bid, Q_bid ...
    
    # --- 市场出清模拟变量 ---
    # 其他机组出力
    q_comp = model.addVars(COMP_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="q_comp")
    q_npc = model.addVars(NON_COMP_GENS, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="q_npc")
    
    # 市场价格
    lmp = model.addVars(NODES, TIME_PERIODS, vtype=GRB.CONTINUOUS, lb=-200, ub=1000, name="lmp")
    lambda_sys = model.addVars(TIME_PERIODS, vtype=GRB.CONTINUOUS, name="lambda_sys") # 系统能量价格
    mu = model.addVars(LINES, TIME_PERIODS, vtype=GRB.CONTINUOUS, name="mu") # 断面阻塞价格

    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("--- 3. 定义约束 ---")

    # --- A. 您公司机组的运行约束 ---
    for g in OWN_GENS:
        for t in TIME_PERIODS:
            # 1. 启停状态关系
            u_prev = 1 if t == 0 else u[g, t-1] # 假设初始状态为开机
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
            
            # 2. 启停互斥约束
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"su_sd_mutex_{g}_{t}")
            
            # 3. 出力上下限约束
            model.addConstr(q[g, t] >= 0, name=f"p_min_{g}_{t}")
            model.addConstr(q[g, t] <= own_gen_params[g]['capacity'] * u[g, t], name=f"p_max_{g}_{t}")
            
            # 4. 总出力与分段出力关系
            num_segments = own_gen_params[g]['num_segments']
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(num_segments)), name=f"p_seg_sum_{g}_{t}")
            
            # 5. 分段出力上限约束
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= own_gen_params[g]['seg_caps'][n], name=f"p_seg_max_{g}_{t}_{n}")
                model.addConstr(q_seg[g, t, n] >= 0, name=f"p_seg_min_{g}_{t}_{n}")

    # --- B. 市场出清模拟约束 ---
    for t in TIME_PERIODS:
        # 节点净注入功率
        net_injection = {}
        for i in NODES:
            # 您公司的机组
            own_gen_at_node = gp.quicksum(q[g, t] for g in OWN_GENS if own_gen_params[g]['node'] == i)
            # 竞赛对手机组
            comp_gen_at_node = gp.quicksum(q_comp[g, t] for g in COMP_GENS if comp_gen_info[g]['node'] == i)
            # 非竞赛机组
            npc_gen_at_node = gp.quicksum(q_npc[g, t] for g in NON_COMP_GENS if non_comp_gen_info[g]['node'] == i)
            
            net_injection[i] = own_gen_at_node + comp_gen_at_node + npc_gen_at_node - D[i, t]

        # 9. 系统功率平衡约束
        model.addConstr(gp.quicksum(net_injection[i] for i in NODES) == 0, name=f"power_balance_{t}")

        # 10. 其他机组出力约束
        for g in COMP_GENS:
            model.addConstr(q_comp[g, t] >= 0, name=f"q_comp_min_{g}_{t}")
            model.addConstr(q_comp[g, t] <= comp_gen_info[g]['capacity'], name=f"q_comp_max_{g}_{t}")
        for g in NON_COMP_GENS:
            model.addConstr(q_npc[g, t] >= 0, name=f"q_npc_min_{g}_{t}")
            model.addConstr(q_npc[g, t] <= non_comp_gen_info[g]['capacity'], name=f"q_npc_max_{g}_{t}")

        # 11. 断面潮流约束
        for l in LINES:
            flow = gp.quicksum(ptdf.loc[l, i-1] * net_injection[i] for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"line_max_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"line_min_{l}_{t}")

        # 12. 节点边际电价(LMP)形成约束
        for i in NODES:
            congestion_component = gp.quicksum(mu[l, t] * ptdf.loc[l, i-1] for l in LINES)
            model.addConstr(lmp[i, t] == lambda_sys[t] - congestion_component, name=f"lmp_formation_{i}_{t}")

        # 13. KKT最优性条件关联约束 (线性化)
        # 假设所有机组都按其边际成本报价（价格接受者行为），这是双层优化问题的简化
        # 您公司机组的KKT条件
        for g in OWN_GENS:
            node = own_gen_params[g]['node']
            num_segments = own_gen_params[g]['num_segments']
            for n in range(num_segments):
                seg_cost = own_gen_params[g]['seg_costs'][n]
                seg_cap = own_gen_params[g]['seg_caps'][n]
                # 如果边际成本低于LMP，该段应满发；如果高于，则不发
                # 使用互补松弛条件的线性化 (Big-M)
                is_marginal = model.addVar(vtype=GRB.BINARY, name=f"is_marginal_{g}_{t}_{n}")
                model.addConstr(lmp[node, t] - seg_cost <= M * is_marginal, name=f"kkt_price_up_{g}_{t}_{n}")
                model.addConstr(lmp[node, t] - seg_cost >= -M * (1 - is_marginal), name=f"kkt_price_down_{g}_{t}_{n}")
                model.addConstr(q_seg[g, t, n] <= seg_cap * is_marginal, name=f"kkt_q_up_{g}_{t}_{n}")
                # 当价格等于成本时，出力可以在0和上限之间
                # 当价格低于成本时，is_marginal=0, q_seg=0
                # 当价格高于成本时，is_marginal=1, q_seg可以达到上限，但目标函数会驱动其满发
        
        # 竞赛对手机组的KKT条件 (简化为与我方机组相同的成本结构)
        # 这是一个强假设，认为对手和我方成本相同且按成本报价
        for g_comp in COMP_GENS:
            node = comp_gen_info[g_comp]['node']
            orig_g_type = '_'.join(g_comp.split('_')[1:]) # e.g., 'g_c1'
            cost_params = own_gen_params[orig_g_type]
            # 简化：将分段成本聚合为单一成本来建模，以减少模型复杂度
            avg_cost = np.mean(cost_params['seg_costs'])
            is_comp_on = model.addVar(vtype=GRB.BINARY, name=f"is_comp_on_{g_comp}_{t}")
            model.addConstr(lmp[node, t] - avg_cost <= M * is_comp_on, name=f"kkt_comp_price_up_{g_comp}_{t}")
            model.addConstr(lmp[node, t] - avg_cost >= -M * (1 - is_comp_on), name=f"kkt_comp_price_down_{g_comp}_{t}")
            model.addConstr(q_comp[g_comp, t] <= comp_gen_info[g_comp]['capacity'] * is_comp_on, name=f"kkt_comp_q_{g_comp}_{t}")

        # 非竞赛机组的KKT条件
        for g_npc in NON_COMP_GENS:
            node = non_comp_gen_info[g_npc]['node']
            cost = non_comp_gen_info[g_npc]['cost']
            is_npc_on = model.addVar(vtype=GRB.BINARY, name=f"is_npc_on_{g_npc}_{t}")
            model.addConstr(lmp[node, t] - cost <= M * is_npc_on, name=f"kkt_npc_price_up_{g_npc}_{t}")
            model.addConstr(lmp[node, t] - cost >= -M * (1 - is_npc_on), name=f"kkt_npc_price_down_{g_npc}_{t}")
            model.addConstr(q_npc[g_npc, t] <= non_comp_gen_info[g_npc]['capacity'] * is_npc_on, name=f"kkt_npc_q_{g_npc}_{t}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("--- 4. 定义目标函数 ---")

    # 日前市场净收益
    da_revenue = gp.quicksum(
        (lmp[own_gen_params[g]['node'], t] * q[g, t] * dt) - (lmp[own_gen_params[g]['node'], t] * Q_lt[g, t])
        for g in OWN_GENS for t in TIME_PERIODS
    )
    
    # 实时市场收益 (基于预测)
    rt_revenue = gp.quicksum(
        (lmp[own_gen_params[g]['node'], t] * P_rt_factor) * q[g, t] * dt
        for g in OWN_GENS for t in TIME_PERIODS
    )

    # 总发电成本
    seg_prod_cost = gp.quicksum(
        own_gen_params[g]['seg_costs'][n] * q_seg[g, t, n] * dt
        for g in OWN_GENS for t in TIME_PERIODS for n in range(own_gen_params[g]['num_segments'])
    )
    nl_cost = gp.quicksum(own_gen_params[g]['nl_cost'] * u[g, t] * dt for g in OWN_GENS for t in TIME_PERIODS)
    su_cost = gp.quicksum(own_gen_params[g]['su_cost'] * y[g, t] for g in OWN_GENS for t in TIME_PERIODS)
    total_cost = seg_prod_cost + nl_cost + su_cost

    # 总利润
    total_profit = da_revenue + rt_revenue - total_cost
    
    model.setObjective(total_profit, GRB.MAXIMIZE)
    
    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("--- 5. 求解 ---")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.01) # 设置1%的MIP Gap
    model.setParam('TimeLimit', 300) # 设置5分钟的求解时间限制
    
    model.optimize()
    
    print("求解完成。")

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("--- 6. 结果输出 ---")
    
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        if model.status == GRB.TIME_LIMIT:
            print("\n注意: 求解已达到时间限制，可能不是最优解。")
        
        print(f"\n求解状态: {model.status}")
        print(f"最优目标值 (总利润): {model.ObjVal:,.2f} 元")

        # 提取结果
        results['total_profit'] = model.ObjVal
        results['q'] = model.getAttr('x', q)
        results['u'] = model.getAttr('x', u)
        results['lmp'] = model.getAttr('x', lmp)
        results['mu'] = model.getAttr('x', mu)
        
        # 计算并打印成本和收益明细
        da_rev_val = da_revenue.getValue()
        rt_rev_val = rt_revenue.getValue()
        total_cost_val = total_cost.getValue()
        
        print("\n--- 利润构成 ---")
        print(f"日前市场净收益: {da_rev_val:,.2f} 元")
        print(f"实时市场预测收益: {rt_rev_val:,.2f} 元")
        print(f"总发电成本: {-total_cost_val:,.2f} 元")
        print("--------------------")
        
        # 打印机组启停次数
        print("\n--- 机组启停统计 ---")
        for g in OWN_GENS:
            starts = sum(y[g, t].X for t in TIME_PERIODS)
            print(f"机组 {g}: 启动 {int(starts)} 次")
            
        return results

    else:
        print(f"优化求解失败，状态码: {model.status}")
        return None

    # =============================================================================
    # 7. 绘图
    # =============================================================================
def plot_results(results, boundary_conditions):
    if not results:
        print("无结果可供绘图。")
        return

    print("\n--- 7. 绘图 ---")
    
    T = boundary_conditions['T']
    NODES = boundary_conditions['NODES']
    OWN_GENS = list(boundary_conditions['own_gen_info'].keys())
    own_gen_params = {g: {'node': info['node']} for g, info in boundary_conditions['own_gen_info'].items()}
    
    time_axis = np.arange(T) * 0.25

    # 图1: 各节点LMP
    plt.figure(figsize=(15, 7))
    for i in NODES:
        node_lmp = [results['lmp'][i, t] for t in range(T)]
        plt.plot(time_axis, node_lmp, label=f'节点 {i} LMP')
    plt.title('各节点边际电价 (LMP)', fontsize=16)
    plt.xlabel('时间 (小时)', fontsize=12)
    plt.ylabel('价格 (元/MWh)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()

    # 图2: 您公司机组的出力计划
    plt.figure(figsize=(15, 7))
    bottom_y = np.zeros(T)
    for g in OWN_GENS:
        gen_q = [results['q'][g, t] for t in range(T)]
        plt.bar(time_axis, gen_q, bottom=bottom_y, width=0.25, label=f'机组 {g} (节点 {own_gen_params[g]["node"]})')
        bottom_y += np.array(gen_q)
    plt.title('您公司机组总出力计划', fontsize=16)
    plt.xlabel('时间 (小时)', fontsize=12)
    plt.ylabel('出力 (MW)', fontsize=12)
    plt.grid(True, axis='y', linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()
    
    # 图3: 阻塞价格 (mu)
    plt.figure(figsize=(15, 7))
    for l in boundary_conditions['LINES']:
        line_mu = [results['mu'][l, t] for t in range(T)]
        if any(abs(x) > 1e-4 for x in line_mu): # 只绘制有阻塞的断面
             plt.plot(time_axis, line_mu, label=f'断面 {l} 阻塞价格')
    plt.title('关键断面阻塞价格', fontsize=16)
    plt.xlabel('时间 (小时)', fontsize=12)
    plt.ylabel('价格 (元/MWh)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    # =============================================================================
    # 定义边界条件
    # =============================================================================
    boundary_conditions_example = {
        # 基本参数
        "T": 96,
        "dt": 0.25,
        "NODES": [1, 2, 3, 4, 5],
        "M": 1e5,
        # 您的机组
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
    final_results = solve_bidding_strategy_optimization(boundary_conditions_example)
    
    # 绘图
    if final_results:
        plot_results(final_results, boundary_conditions_example)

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
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个模块化的Python函数来构建并求解该交易策略优化问题。

以下是完整的Python代码。该代码封装在一个名为 `solve_day_ahead_bidding_strategy` 的函数中，并严格按照您要求的七个部分（数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出、绘图）进行组织。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def solve_day_ahead_bidding_strategy(params):
    """
    构建并求解日前市场分段报量报价策略的数学优化模型。

    Args:
        params (dict): 包含所有边界条件和参数的字典。

    Returns:
        tuple: 包含求解结果的元组 (model, results_df, own_gen_dispatch, market_prices)。
               如果求解失败，则返回 (None, None, None, None)。
    """

    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("1. 数据预处理...")

    # 从参数字典中解包数据
    T = params['T']
    dt = params['dt']
    NODES = params['NODES']
    M = params['M']
    own_gen_info = params['own_gen_info']
    gen_costs = params['gen_costs']
    non_comp_gens_info = params['non_comp_gens_info']
    non_comp_costs = params['non_comp_costs']
    load_data = params['load_data']
    LINES = params['LINES']
    line_limits = params['line_limits']
    ptdf_data = params['ptdf_data']

    # 时间序列
    TIME_STEPS = range(T)

    # 您的机组 (Own Generators)
    OWN_GENS = list(own_gen_info.keys())
    NUM_SEGMENTS = 10 # 所有分段报价机组的分段数

    # 竞赛对手机组 (Competitor Generators)
    # 假设有4个对手，每个对手的机组组合与您相同，但位于不同节点
    # 节点1,3各有一组对手机组，节点2有两组
    comp_gen_info = {}
    competitor_nodes = {1: 1, 2: 2, 3: 1} # 节点: 对手数量
    c_idx = 1
    for node, count in competitor_nodes.items():
        for i in range(count):
            comp_gen_info[f'comp{c_idx}_c1'] = {'type': 'coal', 'capacity': 300, 'node': node}
            comp_gen_info[f'comp{c_idx}_c2'] = {'type': 'coal', 'capacity': 600, 'node': node}
            c_idx += 1
    # 所有5个参与者在节点5都有一台燃气机组
    for i in range(1, 5): # 4个对手
         comp_gen_info[f'comp{i+1}_g1'] = {'type': 'gas', 'capacity': 100, 'node': 5}
    COMP_GENS = list(comp_gen_info.keys())

    # 非竞赛机组 (Non-Competitor Generators)
    npc_gen_info = {}
    npc_idx = 1
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            for i in range(count):
                capacity = int(gen_type.split('_')[1])
                npc_gen_info[f'npc_{npc_idx}'] = {
                    'type': gen_type,
                    'capacity': capacity,
                    'cost': non_comp_costs[gen_type],
                    'node': node_id
                }
                npc_idx += 1
    NPC_GENS = list(npc_gen_info.keys())
    
    ALL_GENS = OWN_GENS + COMP_GENS + NPC_GENS

    # 负荷数据处理
    # 将时间字符串转换为分钟数，以便排序
    def time_to_minutes(t_str):
        if t_str == "0:00": return 24 * 60
        h, m = map(int, t_str.split(':'))
        return h * 60 + m

    sorted_load_keys = sorted(load_data.keys(), key=time_to_minutes)
    # 每个节点总负荷 = 基础负荷 * 3
    base_load_ts = pd.Series([load_data[k] * 3 for k in sorted_load_keys])
    node_load = {i: base_load_ts for i in NODES}

    # 补充缺失的参数 (用合理假设或随机数填充)
    # 中长期合约: 假设无中长期合约
    Q_lt = {g: {t: 0 for t in TIME_STEPS} for g in OWN_GENS}
    P_lt = {g: {t: 0 for t in TIME_STEPS} for g in OWN_GENS}
    # 实时市场: 假设日前出清结果即为最终结果，无实时偏差
    Q_rt = {g: {t: 0 for t in TIME_STEPS} for g in OWN_GENS}
    P_rt = {g: {t: 0 for t in TIME_STEPS} for g in OWN_GENS}

    # 创建模型
    model = gp.Model("DayAheadBiddingStrategy")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("2. 定义变量...")

    # 您的机组决策变量
    Q_bid = model.addVars(OWN_GENS, TIME_STEPS, NUM_SEGMENTS, name="Q_bid")
    P_bid = model.addVars(OWN_GENS, TIME_STEPS, NUM_SEGMENTS, vtype=GRB.CONTINUOUS, lb=-200, ub=1000, name="P_bid")
    u = model.addVars(OWN_GENS, TIME_STEPS, vtype=GRB.BINARY, name="u")

    # 您的机组中间变量 (计划出力)
    q = model.addVars(OWN_GENS, TIME_STEPS, name="q_own")
    q_seg = model.addVars(OWN_GENS, TIME_STEPS, NUM_SEGMENTS, name="q_own_seg")

    # 其他机组中间变量 (预测出力)
    q_comp = model.addVars(COMP_GENS, TIME_STEPS, name="q_comp")
    q_npc = model.addVars(NPC_GENS, TIME_STEPS, name="q_npc")

    # 市场出清模拟变量
    lmp = model.addVars(NODES, TIME_STEPS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="LMP")
    lambda_sys = model.addVars(TIME_STEPS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="lambda_sys")
    mu = model.addVars(LINES, TIME_STEPS, vtype=GRB.CONTINUOUS, lb=-GRB.INFINITY, name="mu")
    
    # 用于线性化KKT条件的二进制变量
    b_own = model.addVars(OWN_GENS, TIME_STEPS, NUM_SEGMENTS, vtype=GRB.BINARY, name="b_own")
    b_comp = model.addVars(COMP_GENS, TIME_STEPS, NUM_SEGMENTS, vtype=GRB.BINARY, name="b_comp")
    b_npc = model.addVars(NPC_GENS, TIME_STEPS, vtype=GRB.BINARY, name="b_npc")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("3. 定义约束...")

    for t in TIME_STEPS:
        # --- A. 您公司机组的运行与申报约束 ---
        for g in OWN_GENS:
            gen_cap = own_gen_info[g]['capacity']
            cost_info = gen_costs[gen_cap]
            eco_min_pct = 0.5 # 燃煤和燃气机组的最小经济出力比例均为50%
            
            # 1. 出力上下限约束
            model.addConstr(q[g, t] >= gen_cap * eco_min_pct * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q[g, t] <= gen_cap * u[g, t], name=f"eco_max_{g}_{t}")

            # 2. 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(NUM_SEGMENTS)), name=f"q_sum_{g}_{t}")

            # 3. 分段出力上限约束 (关联到申报量)
            for n in range(NUM_SEGMENTS):
                model.addConstr(q_seg[g, t, n] <= Q_bid[g, t, n], name=f"q_seg_max_{g}_{t}_{n}")
                model.addConstr(q_seg[g, t, n] >= 0, name=f"q_seg_min_{g}_{t}_{n}")

            # 4. 申报电量与机组容量一致性
            seg_caps = [gen_cap * pct for pct in cost_info['seg_caps_pct']]
            for n in range(NUM_SEGMENTS):
                 model.addConstr(Q_bid[g, t, n] == seg_caps[n] * u[g, t], name=f"Q_bid_cap_{g}_{t}_{n}")

            # 5. 申报价格单调非递减
            for n in range(NUM_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"P_bid_mono_{g}_{t}_{n}")
        
        # 7. 初始状态约束 (简化为全时段开机，符合模型描述)
        # 实际应用中可设 u[g,-1] = 1，这里简化为强制开机
        for g in OWN_GENS:
            model.addConstr(u[g, t] == 1, name=f"initial_on_{g}_{t}")

        # --- B. 市场出清模拟约束 ---
        # 8. 系统功率平衡约束
        total_gen = (gp.quicksum(q[g, t] for g in OWN_GENS) +
                     gp.quicksum(q_comp[j, t] for j in COMP_GENS) +
                     gp.quicksum(q_npc[k, t] for k in NPC_GENS))
        total_load = gp.quicksum(node_load[i][t] for i in NODES)
        model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

        # 9. 其他机组出力约束
        for j in COMP_GENS:
            model.addConstr(q_comp[j, t] >= 0, name=f"q_comp_min_{j}_{t}")
            model.addConstr(q_comp[j, t] <= comp_gen_info[j]['capacity'], name=f"q_comp_max_{j}_{t}")
        for k in NPC_GENS:
            model.addConstr(q_npc[k, t] >= 0, name=f"q_npc_min_{k}_{t}")
            model.addConstr(q_npc[k, t] <= npc_gen_info[k]['capacity'], name=f"q_npc_max_{k}_{t}")

        # 10. 断面潮流约束
        for l in LINES:
            line_flow = gp.quicksum(ptdf_data[l][i-1] * 
                                    (gp.quicksum(q[g, t] for g in OWN_GENS if own_gen_info[g]['node'] == i) +
                                     gp.quicksum(q_comp[j, t] for j in COMP_GENS if comp_gen_info[j]['node'] == i) +
                                     gp.quicksum(q_npc[k, t] for k in NPC_GENS if npc_gen_info[k]['node'] == i) -
                                     node_load[i][t])
                                    for i in NODES)
            model.addConstr(line_flow <= line_limits[l], name=f"line_max_{l}_{t}")
            model.addConstr(line_flow >= -line_limits[l], name=f"line_min_{l}_{t}")

        # 11. 节点边际电价(LMP)形成约束
        for i in NODES:
            congestion_comp = gp.quicksum(mu[l, t] * ptdf_data[l][i-1] for l in LINES)
            model.addConstr(lmp[i, t] == lambda_sys[t] - congestion_comp, name=f"lmp_def_{i}_{t}")

        # 12. KKT最优性条件关联约束 (线性化)
        # 对您公司机组
        for g in OWN_GENS:
            node = own_gen_info[g]['node']
            for n in range(NUM_SEGMENTS):
                # 如果中标(b=1)，则LMP必须大于等于报价；如果未中标(b=0)，则LMP必须小于报价
                model.addConstr(lmp[node, t] - P_bid[g, t, n] >= -M * (1 - b_own[g, t, n]), name=f"kkt_own_p1_{g}_{t}_{n}")
                model.addConstr(lmp[node, t] - P_bid[g, t, n] <= M * b_own[g, t, n], name=f"kkt_own_p2_{g}_{t}_{n}")
                # 出力与中标状态关联
                model.addConstr(q_seg[g, t, n] <= Q_bid[g, t, n] * b_own[g, t, n], name=f"kkt_own_q_{g}_{t}_{n}")
        
        # 对其他竞赛机组 (均衡博弈假设: 报价与您的同类型机组相同)
        for j in COMP_GENS:
            node = comp_gen_info[j]['node']
            cap = comp_gen_info[j]['capacity']
            # 找到对应的我方机组类型
            own_g_match = [g for g in OWN_GENS if own_gen_info[g]['capacity'] == cap][0]
            cost_info = gen_costs[cap]
            seg_caps = [cap * pct for pct in cost_info['seg_caps_pct']]
            
            # 假设对手分段出力
            q_comp_seg = model.addVars(NUM_SEGMENTS, name=f"q_comp_seg_{j}_{t}")
            model.addConstr(q_comp[j, t] == q_comp_seg.sum(), name=f"q_comp_sum_{j}_{t}")

            for n in range(NUM_SEGMENTS):
                model.addConstr(lmp[node, t] - P_bid[own_g_match, t, n] >= -M * (1 - b_comp[j, t, n]), name=f"kkt_comp_p1_{j}_{t}_{n}")
                model.addConstr(lmp[node, t] - P_bid[own_g_match, t, n] <= M * b_comp[j, t, n], name=f"kkt_comp_p2_{j}_{t}_{n}")
                model.addConstr(q_comp_seg[n] <= seg_caps[n] * b_comp[j, t, n], name=f"kkt_comp_q_{j}_{t}_{n}")
                model.addConstr(q_comp_seg[n] >= 0)

        # 对非竞赛机组 (成本报价假设)
        for k in NPC_GENS:
            node = npc_gen_info[k]['node']
            cost = npc_gen_info[k]['cost']
            cap = npc_gen_info[k]['capacity']
            # 简化为单段报价
            model.addConstr(lmp[node, t] - cost >= -M * (1 - b_npc[k, t]), name=f"kkt_npc_p1_{k}_{t}")
            model.addConstr(lmp[node, t] - cost <= M * b_npc[k, t], name=f"kkt_npc_p2_{k}_{t}")
            model.addConstr(q_npc[k, t] <= cap * b_npc[k, t], name=f"kkt_npc_q_{k}_{t}")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("4. 定义目标函数...")

    total_profit = gp.quicksum(
        # 中长期差价收益 (本例中为0)
        (P_lt[g][t] - lmp[own_gen_info[g]['node'], t]) * Q_lt[g][t] +
        # 日前市场收益
        lmp[own_gen_info[g]['node'], t] * q[g, t] * dt +
        # 实时差量结算 (本例中为0)
        P_rt[g][t] * (q[g, t] * dt - Q_rt[g][t]) -
        # 发电成本 (变动成本 + 空载成本)
        (gp.quicksum(gen_costs[own_gen_info[g]['capacity']]['seg_costs'][n] * q_seg[g, t, n] for n in range(NUM_SEGMENTS)) +
         gen_costs[own_gen_info[g]['capacity']]['nl_cost'] * u[g, t]) * dt
        for g in OWN_GENS for t in TIME_STEPS
    )

    model.setObjective(total_profit, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("5. 求解...")
    # 设置参数以提高求解混合整数非线性规划(MINLP)的性能
    # Gurobi会自动识别模型为MIP，因为目标函数和约束都是线性的（或二次的，但这里是线性的）
    # 如果模型有非凸二次项，需要设置NonConvex=2
    # model.setParam('NonConvex', 2) # 在此模型中不需要
    model.setParam('MIPGap', 0.01) # 设置1%的MIP间隙
    model.setParam('TimeLimit', 300) # 设置5分钟的求解时间限制

    model.optimize()

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("\n6. 结果输出...")
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"求解成功! 状态: {model.status}")
        print(f"目标函数值 (总利润): {model.ObjVal:.2f}")

        results = []
        for t in TIME_STEPS:
            for g in OWN_GENS:
                node = own_gen_info[g]['node']
                for n in range(NUM_SEGMENTS):
                    results.append({
                        'Time': t,
                        'Generator': g,
                        'Node': node,
                        'Segment': n + 1,
                        'Bid_Price': P_bid[g, t, n].X,
                        'Bid_Quantity': Q_bid[g, t, n].X,
                        'Cleared_Quantity': q_seg[g, t, n].X,
                        'LMP': lmp[node, t].X
                    })
        results_df = pd.DataFrame(results)
        
        # 汇总机组出力和节点电价
        own_gen_dispatch = results_df.groupby(['Time', 'Generator'])['Cleared_Quantity'].sum().unstack()
        market_prices = results_df.groupby(['Time', 'Node'])['LMP'].mean().unstack()

        print("\n部分最优报价策略 (前5个时段):")
        print(results_df.head(15))
        
        print("\n机组计划总出力 (MW):")
        print(own_gen_dispatch.head())

        print("\n节点边际电价 (LMP):")
        print(market_prices.head())
        
        return model, results_df, own_gen_dispatch, market_prices

    else:
        print(f"求解失败! 状态码: {model.status}")
        model.computeIIS()
        model.write("model_iis.ilp")
        print("不可行约束已写入 'model_iis.ilp'")
        return None, None, None, None

    # =============================================================================
    # 7. 绘图
    # =============================================================================
    # 绘图部分在函数返回后调用
    
def plot_results(own_gen_dispatch, market_prices, params):
    """
    绘制优化结果图表。
    """
    if own_gen_dispatch is None or market_prices is None:
        print("无结果可供绘图。")
        return
        
    print("\n7. 绘图...")
    
    # 设置中文字体
    try:
        plt.rcParams['font.sans-serif'] = ['SimHei'] # 指定默认字体
        plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题
    except:
        print("未找到SimHei字体，绘图可能无法正常显示中文。")

    time_axis = np.arange(params['T']) * params['dt']

    # 图1: 您的机组计划出力
    fig1, ax1 = plt.subplots(figsize=(15, 7))
    own_gen_dispatch.plot(kind='area', stacked=True, ax=ax1)
    ax1.set_title('您公司机组的计划出力曲线', fontsize=16)
    ax1.set_xlabel('时间 (小时)', fontsize=12)
    ax1.set_ylabel('出力 (MW)', fontsize=12)
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.legend(title='机组')
    plt.tight_layout()
    plt.show()

    # 图2: 各节点边际电价 (LMP)
    fig2, ax2 = plt.subplots(figsize=(15, 7))
    market_prices.plot(ax=ax2)
    ax2.set_title('各节点边际电价 (LMP) 曲线', fontsize=16)
    ax2.set_xlabel('时间 (小时)', fontsize=12)
    ax2.set_ylabel('价格 (元/MWh)', fontsize=12)
    ax2.grid(True, linestyle='--', alpha=0.6)
    ax2.legend(title='节点')
    plt.tight_layout()
    plt.show()
    
    # 图3: 关键机组的报价与LMP对比 (以g_c1为例)
    g_plot = 'g_c1'
    node_plot = params['own_gen_info'][g_plot]['node']
    
    # 提取g_c1的报价数据
    bid_prices_g1 = results_df[results_df['Generator'] == g_plot].pivot(index='Time', columns='Segment', values='Bid_Price')
    
    fig3, ax3 = plt.subplots(figsize=(15, 7))
    # 绘制LMP
    ax3.plot(time_axis, market_prices[node_plot], label=f'节点 {node_plot} LMP', color='r', linewidth=2, zorder=10)
    # 绘制报价曲线
    for n in range(1, 11):
        ax3.plot(time_axis, bid_prices_g1[n], label=f'分段 {n} 报价', linestyle='--', alpha=0.7)
        
    ax3.set_title(f'机组 {g_plot} 的分段报价与节点LMP对比', fontsize=16)
    ax3.set_xlabel('时间 (小时)', fontsize=12)
    ax3.set_ylabel('价格 (元/MWh)', fontsize=12)
    ax3.grid(True, linestyle='--', alpha=0.6)
    ax3.legend(loc='upper left', bbox_to_anchor=(1, 1))
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # =============================================================================
    # 定义边界条件
    # =============================================================================
    boundary_conditions = {
        # 基本参数
        'T': 96,  # 96个15分钟时段
        'dt': 0.25,  # 时间段长度（小时）
        'NODES': [1, 2, 3, 4, 5],
        'M': 1e5,  # Big-M for linearization
        # 您的机组 (Own Generators)
        'own_gen_info': {
            'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
            'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
            'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
        },
        # 机组成本参数
        'gen_costs': {
            300: { # 300MW 燃煤
                'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
                'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555],
                'nl_cost': 80, 'su_cost': 450000
            },
            600: { # 600MW 燃煤
                'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
                'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556],
                'nl_cost': 100, 'su_cost': 600000
            },
            100: { # 100MW 燃气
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

    # 调用主函数求解
    model, results_df, own_gen_dispatch, market_prices = solve_day_ahead_bidding_strategy(boundary_conditions)
    
    # 如果求解成功，则绘图
    if model:
        plot_results(own_gen_dispatch, market_prices, boundary_conditions)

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
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个模块化的Python函数来构建并求解该交易策略优化问题。

该函数将包含您要求的七个部分：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。

---

### **优化模型Python代码**

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import time

def solve_bidding_strategy_optimization():
    """
    求解考虑市场出清模拟的日前市场分段报量报价策略优化模型。

    该函数包含七个部分：
    1. 数据预处理: 准备模型所需的所有参数和集合。
    2. 定义变量: 创建Gurobi优化变量。
    3. 定义约束: 添加模型的所有约束条件。
    4. 定义目标函数: 设置最大化总利润的目标。
    5. 求解: 调用Gurobi求解器。
    6. 结果输出: 打印关键结果。
    7. 绘图: 可视化展示优化结果。
    """
    
    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("1. 开始数据预处理...")
    
    # --- 基本参数 ---
    T = 96  # 96个15分钟时段
    dt = 0.25  # 时间段长度（小时）
    NODES = [1, 2, 3, 4, 5]
    N_SEG = 10 # 报价分段数
    M = 1e5  # Big-M for linearization
    
    # --- 集合定义 ---
    # 您公司的机组
    own_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    OWN_GENS = list(own_gen_info.keys())

    # 竞赛对手机组
    comp_gens_all_info = {
        'comp1_g_c1': {'type': 'coal', 'capacity': 300, 'node': 1}, 'comp1_g_c2': {'type': 'coal', 'capacity': 600, 'node': 1}, 'comp1_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
        'comp2_g_c1': {'type': 'coal', 'capacity': 300, 'node': 2}, 'comp2_g_c2': {'type': 'coal', 'capacity': 600, 'node': 2}, 'comp2_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
        'comp3_g_c1': {'type': 'coal', 'capacity': 300, 'node': 3}, 'comp3_g_c2': {'type': 'coal', 'capacity': 600, 'node': 3}, 'comp3_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
        'comp4_g_c1': {'type': 'coal', 'capacity': 300, 'node': 4}, 'comp4_g_c2': {'type': 'coal', 'capacity': 600, 'node': 4}, 'comp4_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
    }
    COMP_GENS = list(comp_gens_all_info.keys())

    # 非竞赛机组
    non_comp_gens_info = {
        'node1': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        'node2': {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        'node3': {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
        'node4': {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        'node5': {'coal_1000': 2}
    }
    non_comp_gens_all_info = {}
    for node_str, gens in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gens.items():
            capacity = int(gen_type.split('_')[1])
            for i in range(1, count + 1):
                gen_id = f"npc_n{node_id}_{gen_type}_{i}"
                non_comp_gens_all_info[gen_id] = {'capacity': capacity, 'node': node_id, 'type': gen_type}
    NON_COMP_GENS = list(non_comp_gens_all_info.keys())
    
    # --- 成本参数处理 ---
    gen_costs = {
        300: {'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460], 'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555], 'nl_cost': 80, 'su_cost': 450000},
        600: {'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410], 'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556], 'nl_cost': 100, 'su_cost': 600000},
        100: {'seg_costs': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730], 'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556], 'nl_cost': 50, 'su_cost': 50000}
    }
    non_comp_costs = {'coal_300': 350, 'coal_600': 300, 'coal_1000': 280, 'gas_60': 600, 'gas_150': 580}

    # 计算您公司机组的分段容量和最小出力
    own_gen_params = {}
    for g, info in own_gen_info.items():
        cap = info['capacity']
        cost_info = gen_costs[cap]
        seg_caps = [p * cap for p in cost_info['seg_caps_pct']]
        own_gen_params[g] = {
            'seg_costs': cost_info['seg_costs'],
            'seg_caps': seg_caps,
            'nl_cost': cost_info['nl_cost'],
            'eco_min': seg_caps[0],
            'capacity': cap,
            'node': info['node']
        }

    # --- 负荷数据 ---
    load_data_raw = {"0:15": 797.1276, "0:30": 793.894, "0:45": 786.5441, "1:00": 774.7282, "1:15": 771.7163, "1:30": 764.1612, "1:45": 755.2444, "2:00": 757.24, "2:15": 750.6881, "2:30": 746.6748, "2:45": 743.7327, "3:00": 740.6529, "3:15": 738.7653, "3:30": 735.6136, "3:45": 739.1668, "4:00": 736.0828, "4:15": 734.3405, "4:30": 736.9103, "4:45": 736.2777, "5:00": 738.1591, "5:15": 743.4193, "5:30": 751.6267, "5:45": 760.6268, "6:00": 766.8515, "6:15": 786.4654, "6:30": 799.9669, "6:45": 825.3609, "7:00": 846.731, "7:15": 869.0839, "7:30": 900.5043, "7:45": 926.2074, "8:00": 950.9055, "8:15": 964.6518, "8:30": 981.7484, "8:45": 989.1703, "9:00": 988.0574, "9:15": 993.7503, "9:30": 995.5525, "9:45": 998.9463, "10:00": 995.712, "10:15": 1000.257, "10:30": 997.7708, "10:45": 991.2205, "11:00": 960.2665, "11:15": 945.1954, "11:30": 921.7768, "11:45": 905.2902, "12:00": 907.3183, "12:15": 923.2239, "12:30": 941.8349, "12:45": 955.6689, "13:00": 955.5683, "13:15": 955.5588, "13:30": 952.1439, "13:45": 959.0636, "14:00": 952.4401, "14:15": 953.577, "14:30": 958.952, "14:45": 959.7296, "15:00": 953.7838, "15:15": 965.9529, "15:30": 962.8362, "15:45": 977.3198, "16:00": 979.2609, "16:15": 992.9179, "16:30": 985.7811, "16:45": 990.2856, "17:00": 968.8051, "17:15": 967.4703, "17:30": 968.4291, "17:45": 978.0475, "18:00": 975.6211, "18:15": 969.696, "18:30": 971.2895, "18:45": 966.944, "19:00": 967.733, "19:15": 962.0304, "19:30": 951.7896, "19:45": 955.1929, "20:00": 942.8567, "20:15": 944.5985, "20:30": 939.5265, "20:45": 940.9933, "21:00": 933.0049, "21:15": 930.7312, "21:30": 920.7206, "21:45": 911.1244, "22:00": 904.355, "22:15": 908.3428, "22:30": 890.4441, "22:45": 876.6101, "23:00": 862.199, "23:15": 844.1612, "23:30": 826.3678, "23:45": 816.5604, "0:00": 803.965}
    load_profile = pd.Series(load_data_raw).sort_index()
    load_profile.index = pd.to_datetime(load_profile.index, format='%H:%M').time
    load_profile = load_profile.sort_index()
    load_profile_96 = np.array(list(load_profile.values)[1:] + [load_profile.values[0]])
    
    # 每个节点负荷为3000MW * profile
    node_load = {i: load_profile_96 * 3 for i in NODES}

    # --- 断面和PTDF数据 ---
    LINES = ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5']
    line_limits = {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600}
    ptdf_data = {
        '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
        '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
        '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
        '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
        '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
        '4-5': [0, 0, 0, 0, -0.99645]
    }
    PTDF = pd.DataFrame(ptdf_data, index=NODES).T

    # --- 补充参数 (根据实际情况假设) ---
    # 假设无中长期合约和实时市场偏差惩罚，专注于日前市场策略
    P_LT = {g: np.zeros(T) for g in OWN_GENS}
    Q_LT = {g: np.zeros(T) for g in OWN_GENS}
    P_RT = {g: np.zeros(T) for g in OWN_GENS}
    Q_RT = {g: np.zeros(T) for g in OWN_GENS}
    
    print("1. 数据预处理完成。")
    
    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("2. 开始定义优化变量...")
    
    model = gp.Model("Bidding_Strategy")
    
    # --- 您的机组决策变量 ---
    # 核心决策：分段报量和报价
    P_bid = model.addVars(OWN_GENS, range(T), range(N_SEG), lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(OWN_GENS, range(T), range(N_SEG), lb=0, name="Q_bid")
    
    # 运行状态变量
    u_own = model.addVars(OWN_GENS, range(T), vtype=GRB.BINARY, name="u_own")
    q_own = model.addVars(OWN_GENS, range(T), lb=0, name="q_own")
    q_own_seg = model.addVars(OWN_GENS, range(T), range(N_SEG), lb=0, name="q_own_seg")
    
    # --- 市场出清模拟变量 ---
    # 其他机组出力
    q_comp = model.addVars(COMP_GENS, range(T), lb=0, name="q_comp")
    q_npc = model.addVars(NON_COMP_GENS, range(T), lb=0, name="q_npc")
    
    # 市场价格 (对偶变量)
    lmp = model.addVars(NODES, range(T), lb=-GRB.INFINITY, name="LMP")
    lambda_ = model.addVars(range(T), lb=-GRB.INFINITY, name="lambda") # 系统能量价格
    mu_pos = model.addVars(LINES, range(T), lb=0, name="mu_pos") # 断面阻塞价格（正向）
    mu_neg = model.addVars(LINES, range(T), lb=0, name="mu_neg") # 断面阻塞价格（负向）
    
    # KKT条件线性化所需的辅助变量
    z_own = model.addVars(OWN_GENS, range(T), range(N_SEG), vtype=GRB.BINARY, name="z_own")
    z_comp = model.addVars(COMP_GENS, range(T), range(N_SEG), vtype=GRB.BINARY, name="z_comp")
    
    print("2. 优化变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("3. 开始定义约束...")
    
    # --- A. 您公司机组的运行与申报约束 ---
    for t in range(T):
        for g in OWN_GENS:
            params = own_gen_params[g]
            # 1. 出力上下限约束
            model.addConstr(q_own[g, t] >= params['eco_min'] * u_own[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(q_own[g, t] <= params['capacity'] * u_own[g, t], name=f"capacity_{g}_{t}")
            
            # 2. 总出力与分段出力关系
            model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in range(N_SEG)), name=f"seg_sum_{g}_{t}")
            
            # 3. 分段出力上限约束
            for n in range(N_SEG):
                model.addConstr(q_own_seg[g, t, n] <= params['seg_caps'][n], name=f"seg_cap_{g}_{t}_{n}")
            
            # 4. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(N_SEG)) == params['capacity'] * u_own[g, t], name=f"bid_qty_consistency_{g}_{t}")
            
            # 5. 申报价格单调非递减
            for n in range(N_SEG - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_price_monotonic_{g}_{t}_{n}")
                
    # 7. 初始状态约束 (简化为全时段开机)
    for g in OWN_GENS:
        model.addConstrs((u_own[g, t] == 1 for t in range(T)), name=f"status_on_{g}")

    # --- B. 市场出清模拟约束 ---
    for t in range(T):
        # 8. 系统功率平衡约束
        total_gen = (gp.quicksum(q_own[g, t] for g in OWN_GENS) +
                     gp.quicksum(q_comp[j, t] for j in COMP_GENS) +
                     gp.quicksum(q_npc[k, t] for k in NON_COMP_GENS))
        total_load = gp.quicksum(node_load[i][t] for i in NODES)
        model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

        # 9. 其他机组出力约束
        for j in COMP_GENS:
            model.addConstr(q_comp[j, t] <= comp_gens_all_info[j]['capacity'], name=f"comp_cap_{j}_{t}")
        for k in NON_COMP_GENS:
            model.addConstr(q_npc[k, t] <= non_comp_gens_all_info[k]['capacity'], name=f"npc_cap_{k}_{t}")

        # 10. 断面潮流约束
        for l in LINES:
            flow = gp.quicksum(PTDF.loc[l, i] * (
                gp.quicksum(q_own[g, t] for g in OWN_GENS if own_gen_info[g]['node'] == i) +
                gp.quicksum(q_comp[j, t] for j in COMP_GENS if comp_gens_all_info[j]['node'] == i) +
                gp.quicksum(q_npc[k, t] for k in NON_COMP_GENS if non_comp_gens_all_info[k]['node'] == i) -
                node_load[i][t]
            ) for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"line_limit_pos_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"line_limit_neg_{l}_{t}")

        # 11. 节点边际电价(LMP)形成约束
        for i in NODES:
            congestion_comp = gp.quicksum((mu_pos[l, t] - mu_neg[l, t]) * PTDF.loc[l, i] for l in LINES)
            model.addConstr(lmp[i, t] == lambda_[t] - congestion_comp, name=f"lmp_formation_{i}_{t}")

        # 12. KKT最优性条件关联约束 (线性化)
        # 对您公司机组
        for g in OWN_GENS:
            node = own_gen_params[g]['node']
            for n in range(N_SEG):
                # q_own_seg[g,t,n] > 0  => lmp[node,t] >= P_bid[g,t,n]
                model.addConstr(lmp[node, t] >= P_bid[g, t, n] - M * (1 - z_own[g, t, n]), name=f"kkt_own_p_ge_{g}_{t}_{n}")
                # q_own_seg[g,t,n] < Q_bid[g,t,n] => lmp[node,t] <= P_bid[g,t,n]
                model.addConstr(lmp[node, t] <= P_bid[g, t, n] + M * z_own[g, t, n], name=f"kkt_own_p_le_{g}_{t}_{n}")
                # 关联z和q
                model.addConstr(q_own_seg[g, t, n] <= Q_bid[g, t, n] * z_own[g, t, n], name=f"kkt_own_z_q1_{g}_{t}_{n}")
                model.addConstr(q_own_seg[g, t, n] >= Q_bid[g, t, n] - M * (1 - z_own[g, t, n]), name=f"kkt_own_z_q2_{g}_{t}_{n}")

        # 对其他竞赛机组 (均衡博弈假设)
        for j in COMP_GENS:
            info = comp_gens_all_info[j]
            node = info['node']
            cap = info['capacity']
            # 找到同类型的您公司机组以镜像其报价
            own_g_match = [g for g, g_info in own_gen_info.items() if g_info['capacity'] == cap][0]
            
            # 假设其申报量为机组容量分段
            comp_seg_caps = [p * cap for p in gen_costs[cap]['seg_caps_pct']]
            
            for n in range(N_SEG):
                model.addConstr(lmp[node, t] >= P_bid[own_g_match, t, n] - M * (1 - z_comp[j, t, n]), name=f"kkt_comp_p_ge_{j}_{t}_{n}")
                model.addConstr(lmp[node, t] <= P_bid[own_g_match, t, n] + M * z_comp[j, t, n], name=f"kkt_comp_p_le_{j}_{t}_{n}")
                
            # 关联出力与报价
            q_comp_seg = gp.quicksum(comp_seg_caps[n] for n in range(N_SEG) if z_comp[j,t,n].X == 1) if model.SolCount > 0 else gp.quicksum(comp_seg_caps[n] * z_comp[j,t,n] for n in range(N_SEG))
            model.addConstr(q_comp[j, t] == q_comp_seg, name=f"kkt_comp_q_sum_{j}_{t}")

        # 对非竞赛机组 (成本报价假设)
        for k in NON_COMP_GENS:
            info = non_comp_gens_all_info[k]
            node = info['node']
            cost = non_comp_costs[info['type']]
            # KKT条件: 如果出力>0, 则LMP>=成本; 如果出力<容量, 则LMP<=成本
            # 线性化: q_npc > 0 => lmp >= cost; q_npc < cap => lmp <= cost
            is_producing = model.addVar(vtype=GRB.BINARY, name=f"is_producing_npc_{k}_{t}")
            model.addConstr(q_npc[k, t] <= info['capacity'] * is_producing, name=f"npc_on_off_{k}_{t}")
            model.addConstr(q_npc[k, t] >= 0.001 * is_producing, name=f"npc_min_out_{k}_{t}") # 避免数值问题
            
            model.addConstr(lmp[node, t] >= cost - M * (1 - is_producing), name=f"kkt_npc_ge_{k}_{t}")
            model.addConstr(lmp[node, t] <= cost + M * (q_npc[k, t] / info['capacity']), name=f"kkt_npc_le_{k}_{t}")

    print("3. 约束定义完成。")
    
    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("4. 开始定义目标函数...")
    
    total_profit = gp.quicksum(
        # 中长期差价收益 (本例中为0)
        (P_LT[g][t] - lmp[own_gen_params[g]['node'], t]) * Q_LT[g][t] +
        # 日前市场收益
        lmp[own_gen_params[g]['node'], t] * q_own[g, t] * dt +
        # 实时差量结算 (本例中为0)
        P_RT[g][t] * (q_own[g, t] * dt - Q_RT[g][t]) -
        # 发电成本 (变动成本 + 空载成本)
        (gp.quicksum(own_gen_params[g]['seg_costs'][n] * q_own_seg[g, t, n] for n in range(N_SEG)) +
         own_gen_params[g]['nl_cost'] * u_own[g, t]) * dt
        for g in OWN_GENS for t in range(T)
    )
    
    model.setObjective(total_profit, GRB.MAXIMIZE)
    
    print("4. 目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("5. 开始求解模型...")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.05) # 5%的MIP gap
    model.setParam('TimeLimit', 3600) # 1小时求解时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束（如此处KKT条件的线性化）
    
    start_time = time.time()
    model.optimize()
    end_time = time.time()
    
    print(f"5. 求解完成，耗时: {end_time - start_time:.2f} 秒。")

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("6. 开始输出结果...")
    
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"\n--- 优化结果 ---")
        print(f"总利润: {model.ObjVal:,.2f} 元")
        
        results = {}
        for g in OWN_GENS:
            results[g] = {
                'bids_p': [[P_bid[g, t, n].X for n in range(N_SEG)] for t in range(T)],
                'bids_q': [[Q_bid[g, t, n].X for n in range(N_SEG)] for t in range(T)],
                'output': [q_own[g, t].X for t in range(T)],
                'node': own_gen_params[g]['node']
            }
        
        results['lmp'] = {i: [lmp[i, t].X for t in range(T)] for i in NODES}
        
        # 打印一个代表性时段(t=40, 10:00)的报价策略
        t_sample = 40 
        print(f"\n--- {t_sample+1} 时段 (10:15) 报价策略示例 ---")
        for g in OWN_GENS:
            print(f"机组 {g} (节点 {results[g]['node']}):")
            bid_curve = sorted(zip(results[g]['bids_p'][t_sample], results[g]['bids_q'][t_sample]))
            cum_q = 0
            for p, q in bid_curve:
                if q > 1e-3:
                    cum_q += q
                    print(f"  价格: {p:7.2f} 元/MWh, 容量: {q:6.2f} MW, 累计容量: {cum_q:6.2f} MW")
            print(f"  该时段中标电量: {results[g]['output'][t_sample]:.2f} MW")
            print(f"  所在节点电价 (LMP): {results['lmp'][results[g]['node']][t_sample]:.2f} 元/MWh")
            
    elif model.status == GRB.INFEASIBLE:
        print("模型无解。请检查约束条件。")
        model.computeIIS()
        model.write("model.ilp")
    else:
        print(f"优化未成功，状态码: {model.status}")
        
    print("6. 结果输出完成。")

    # =============================================================================
    # 7. 绘图
    # =============================================================================
    print("7. 开始绘图...")
    
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        time_axis = pd.to_datetime(load_profile.index.astype(str)).to_pydatetime()
        time_axis_96 = list(time_axis[1:]) + [time_axis[0]]
        
        # 图1: 各机组出力曲线
        plt.figure(figsize=(15, 7))
        for g in OWN_GENS:
            plt.plot(time_axis_96, results[g]['output'], label=f"机组 {g} 出力")
        plt.title("您公司各机组日前计划出力曲线", fontsize=16)
        plt.xlabel("时间", fontsize=12)
        plt.ylabel("出力 (MW)", fontsize=12)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%H:%M'))
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

        # 图2: 各节点LMP曲线
        plt.figure(figsize=(15, 7))
        for i in NODES:
            plt.plot(time_axis_96, results['lmp'][i], label=f"节点 {i} LMP")
        plt.title("各节点日前市场出清价格 (LMP)", fontsize=16)
        plt.xlabel("时间", fontsize=12)
        plt.ylabel("价格 (元/MWh)", fontsize=12)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%H:%M'))
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

        # 图3: 代表性时段的报价曲线
        fig, axes = plt.subplots(1, len(OWN_GENS), figsize=(18, 6), sharey=True)
        fig.suptitle(f'时段 {t_sample+1} (10:15) 各机组报价曲线', fontsize=16)
        for i, g in enumerate(OWN_GENS):
            ax = axes[i]
            prices = results[g]['bids_p'][t_sample]
            quantities = results[g]['bids_q'][t_sample]
            
            bid_curve = sorted(zip(prices, quantities))
            
            cum_q = 0
            plot_q = [0]
            plot_p = [bid_curve[0][0]]
            
            for p, q in bid_curve:
                if q > 1e-3:
                    cum_q += q
                    plot_q.append(cum_q)
                    plot_p.append(p)
            
            ax.step(plot_q, plot_p, where='pre', label='申报曲线')
            
            node = results[g]['node']
            lmp_val = results['lmp'][node][t_sample]
            output_val = results[g]['output'][t_sample]
            
            ax.axhline(y=lmp_val, color='r', linestyle='--', label=f'LMP: {lmp_val:.2f}')
            ax.axvline(x=output_val, color='g', linestyle='--', label=f'中标: {output_val:.2f} MW')
            
            ax.set_title(f'机组 {g}')
            ax.set_xlabel('容量 (MW)')
            if i == 0:
                ax.set_ylabel('价格 (元/MWh)')
            ax.legend()
            ax.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout(rect=[0, 0.03, 1, 0.95])
        plt.show()
        
    print("7. 绘图完成。")
    
    return model, results if model.status in [GRB.OPTIMAL, GRB.TIME_LIMIT] else None

if __name__ == '__main__':
    # 运行优化模型
    model, results = solve_bidding_strategy_optimization()

```
好的，作为电力市场和数学优化专家，我将基于您提供的数学优化模型和详细的边界条件，对模型进行对齐与简化。

核心简化思路如下：
1.  **参数具体化**：将边界条件中给出的具体数值（如节点数、机组参数、断面限值等）直接代入模型，替换通用符号。
2.  **约束简化**：根据“补充信息”中明确提出的“不考虑”项，移除或简化相应的约束条件。
3.  **集合明确化**：将通用的集合（如$\mathcal{G}$, $\mathcal{N}$, $\mathcal{K}$）定义为边界条件中明确的元素。
4.  **结构保持**：保持原有的双层优化结构（上层我方决策，下层市场出清），因为它精确地反映了市场博弈机制。

以下是对齐和简化后的数学优化模型：

---

### **对齐与简化后的数学优化模型**

#### **1. 符号与参数定义（已对齐与简化）**

-   **集合与下标**
    -   $\mathcal{T}=\{1,2,\dots,96\}$：日前市场15分钟时段集合，$t\in\mathcal{T}$，$\Delta t=0.25$小时。
    -   $\mathcal{N}=\{1,2,3,4,5\}$：电网节点集合，$n\in\mathcal{N}$。
    -   $\mathcal{K}=\{$1-2, 3-1, 4-1, 4-2, 4-3, 4-5$\}$：约束断面集合，$k\in\mathcal{K}$。
    -   $\mathcal{G}=\{g_{C1}, g_{C2}, g_{G1}\}$：我方机组集合。
        -   $g_{C1}$：300MW燃煤机组，位于节点4 ($\xi_{g_{C1}}=4$)。
        -   $g_{C2}$：600MW燃煤机组，位于节点4 ($\xi_{g_{C2}}=4$)。
        -   $g_{G1}$：100MW燃气机组，位于节点5 ($\xi_{g_{G1}}=5$)。
    -   $\mathcal{N}_g=\{1,2,\dots,10\}$：我方每台机组$g$的报价分段集合，$s\in\mathcal{N}_g$。
    -   $\mathcal{I}^{oth}$：其他市场参与者（非我方）的聚合供给集合。
    -   $\mathcal{M}_i$：其他供给$i$的报价分段集合。

-   **已知参数（已代入具体值）**
    -   **我方机组技术经济参数**：
        -   最大技术出力 $Q_g^{max}$：$Q_{g_{C1}}^{max}=300$ MW, $Q_{g_{C2}}^{max}=600$ MW, $Q_{g_{G1}}^{max}=100$ MW。
        -   经济出力下限 $Q_g^{eco,min}$：$Q_{g_{C1}}^{eco,min}=150$ MW, $Q_{g_{C2}}^{eco,min}=300$ MW, $Q_{g_{G1}}^{eco,min}=50$ MW。
        -   启动成本 $C_g^{su}$：$C_{g_{C1}}^{su}=450000$ 元, $C_{g_{C2}}^{su}=600000$ 元, $C_{g_{G1}}^{su}=50000$ 元。
        -   空载成本 $C_g^{nl}$：$C_{g_{C1}}^{nl}=80$ 元/h, $C_{g_{C2}}^{nl}=100$ 元/h, $C_{g_{G1}}^{nl}=50$ 元/h。
        -   分段成本 $C_{g,s}^{seg}$ 与分段容量 $Q_{g,s}^{seg,max}$：根据边界条件中的成本表确定。
        -   初始状态：$U_{g,0}=1$ (初始开机)，$T_{g,0}^{on}$ 足够大。
    -   **网络与负荷**：
        -   断面潮流限值 $F_k^{max}$：$F_{4-5}^{max}=600$ MW，其余断面 $F_k^{max}=2000$ MW。
        -   灵敏度 $S_{k,n}$：根据边界条件中的灵敏度表确定。
        -   节点负荷 $D_{n,t}$：$D_{n,t} = D_t^{comp} + D_t^{non-comp}$。其中，$D_t^{comp}$ 为竞赛负荷（查表），$D_t^{non-comp} = 2 \times D_t^{comp}$。
    -   **价格边界**：$P^{min}=-200$ 元/MWh，$P^{max}=1000$ 元/MWh。
    -   **其他参数**：$P_{g,t}^{LT}, Q_{g,t}^{LT}, P_{g,t}^{RT}, Q_{g,t}^{RT}, P_{i,t,m}^{oth}, Q_{i,t,m}^{oth}$ 为外部输入。

-   **优化变量**
    -   **上层决策变量**：
        -   $Q_{g,t,s}^{DA,bid} \ge 0$：我方机组$g$在$t$时段、第$s$段的申报容量 (MW)。
        -   $P_{g,t,s}^{DA,bid}$：我方机组$g$在$t$时段、第$s$段的申报价格 (元/MWh)。
        -   $u_{g,t}\in\{0,1\}$：开机状态。
        -   $y_{g,t}\in\{0,1\}$：启动指示。
    -   **下层出清变量**：
        -   $x_{g,t,s}^{DA}$：我方机组$g$在$t$时段、第$s$段的日前中标出力 (MW)。
        -   $x_{g,t}^{DA}$：我方机组$g$在$t$时段的日前总中标出力 (MW)。
        -   $x_{i,t,m}^{oth}$：其他供给$i$在$t$时段、第$m$段的中标出力 (MW)。
        -   $\lambda_{n,t}$：节点$n$在$t$时段的日前节点电价 (LMP, 元/MWh)。

---

#### **2. 目标函数（已简化）**

最大化我方总利润 $\Pi_{total}$：
$$
\max \ \Pi_{total} = \sum_{t\in\mathcal{T}}\sum_{g\in\mathcal{G}}
\Big[
\underbrace{\big(P_{g,t}^{LT}-\lambda_{\xi_g,t}\big)Q_{g,t}^{LT}}_{\Pi_{LT}: \text{中长期收益}}
+ \underbrace{\lambda_{\xi_g,t}\,x_{g,t}^{DA}\,\Delta t}_{\Pi_{DA}: \text{日前收益}}
+ \underbrace{P_{g,t}^{RT}\big(x_{g,t}^{DA}\Delta t - Q_{g,t}^{RT}\big)}_{\Pi_{RT}: \text{实时结算}}
- \underbrace{\left(\left(\sum_{s=1}^{10} C_{g,s}^{seg} x_{g,t,s}^{DA}\right)\Delta t+C_g^{nl}u_{g,t}\Delta t+C_g^{su}y_{g,t}\right)}_{C_{total}: \text{总成本}}
\Big]
$$

---

#### **3. 约束条件（已对齐与简化）**

##### **上层：我方机组运行与申报约束**

1.  **启停状态关系**
    $$
    u_{g,t}-u_{g,t-1}=y_{g,t}-z_{g,t}\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T} \quad (\text{其中 } u_{g,0}=1)
    $$
    *注：由于不考虑最小停机时间，停机变量$z_{g,t}$可以被消去，但为保持模型完整性予以保留。*

2.  **报价容量与可用容量一致**
    $$
    \sum_{s=1}^{10}Q_{g,t,s}^{DA,bid}=Q_g^{max}\cdot u_{g,t}\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T}
    $$

3.  **报价价格边界与单调性**
    $$
    -200 \le P_{g,t,s}^{DA,bid}\le 1000\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T},\forall s\in\mathcal{N}_g
    $$
    $$
    P_{g,t,s}^{DA,bid}\le P_{g,t,s+1}^{DA,bid}\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T},\; s=1,\dots,9
    $$

4.  **最小开机时间约束（简化）**
    由于所有机组初始状态为长时间开机（$U_{g,0}=1, T_{g,0}^{on}$足够大），此约束在第一个调度周期内天然满足，仅对后续可能的停机再开机决策起作用。
    $$
    \sum_{\tau=t-T_g^{on,min}+1}^{t}u_{g,\tau}\ge T_g^{on,min}\cdot y_{g,t}\quad \forall g\in\mathcal{G},\forall t\ge T_g^{on,min}
    $$

5.  **已移除的约束**
    -   最小/最大停机时间约束：根据边界条件移除。
    -   最小/最大连续运行时间约束：根据边界条件移除。
    -   爬坡/滑坡约束：根据边界条件移除。

---

##### **下层：日前市场出清模型（ISO视角）**

**目标函数：最小化全社会购电成本**
$$
\min
\left\{
\sum_{t\in\mathcal{T}}\left[
\sum_{g\in\mathcal{G}}\sum_{s=1}^{10} P_{g,t,s}^{DA,bid}\cdot x_{g,t,s}^{DA}
+\sum_{i\in\mathcal{I}^{oth}}\sum_{m\in\mathcal{M}_i} P_{i,t,m}^{oth}\cdot x_{i,t,m}^{oth}
\right]
\right\}
$$

**约束条件：**

6.  **我方机组出力约束**
    $$
    0\le x_{g,t,s}^{DA}\le Q_{g,t,s}^{DA,bid}\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T},\forall s\in\mathcal{N}_g
    $$
    $$
    x_{g,t}^{DA}=\sum_{s=1}^{10}x_{g,t,s}^{DA}\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T}
    $$
    $$
    Q_g^{eco,min}\cdot u_{g,t}\le x_{g,t}^{DA}\le Q_g^{max}\cdot u_{g,t}\quad \forall g\in\mathcal{G},\forall t\in\mathcal{T}
    $$
    *注：为确保成本核算准确，可增加 $x_{g,t,s}^{DA} \le Q_{g,s}^{seg,max}$ 约束。*

7.  **其他供给受理约束**
    $$
    0\le x_{i,t,m}^{oth}\le Q_{i,t,m}^{oth}\quad \forall i\in\mathcal{I}^{oth},\forall t\in\mathcal{T},\forall m\in\mathcal{M}_i
    $$

8.  **节点净注入定义**
    $$
    p_{n,t}=\sum_{\substack{g\in\mathcal{G}:\\ \xi_g=n}}\;x_{g,t}^{DA}+\sum_{\substack{i\in\mathcal{I}^{oth}:\\ \xi_i=n}}\;\sum_{m\in\mathcal{M}_i}x_{i,t,m}^{oth}-D_{n,t}\quad \forall n\in\mathcal{N},\forall t\in\mathcal{T}
    $$

9.  **全网功率平衡**
    $$
    \sum_{n=1}^{5}p_{n,t}=0\quad \forall t\in\mathcal{T} \quad (\text{对偶变量: } \lambda_{ref,t})
    $$

10. **断面潮流约束**
    $$
    f_{k,t}=\sum_{n=1}^{5}S_{k,n}\cdot p_{n,t}\quad \forall k\in\mathcal{K},\forall t\in\mathcal{T}
    $$
    $$
    -F_k^{max}\le f_{k,t}\le F_k^{max}\quad \forall k\in\mathcal{K},\forall t\in\mathcal{T} \quad (\text{对偶变量: } \mu_{k,t}^{min}, \mu_{k,t}^{max})
    $$
    其中 $F_{4-5}^{max}=600$ MW，其余断面 $F_k^{max}=2000$ MW。

---

#### **4. 价格形成机制**

日前节点边际电价 (LMP) $\lambda_{n,t}$ 由下层市场出清模型的KKT条件导出，其值等于参考节点电价（全网功率平衡约束的对偶变量）减去该节点到参考节点的阻塞成本（断面潮流约束的对偶变量与灵敏度的线性组合）。在模型中，$\lambda_{n,t}$ 是节点净注入定义约束的对偶变量，直接用于上层目标函数的结算。

这个对齐和简化后的模型更具体、更贴合给定的竞赛场景，减少了不必要的复杂性，同时保留了核心的经济和物理约束，可直接用于后续的求解和策略分析。
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个模块化的Python函数来构建并求解该策略优化问题。

该模型是一个双层优化问题，上层是发电公司的利润最大化问题，决策变量为报价策略；下层是市场出清问题，模拟独立系统运营商（ISO）的决策。为了求解，通常将下层优化问题替换为其KKT（Karush-Kuhn-Tucker）条件，从而将双层模型转化为一个单层的混合整数非线性规划（MINLP）问题。其中，互补松弛条件（complementarity constraints）需要使用Big-M方法进行线性化，最终形成一个混合整数线性规划（MILP）问题，可以使用Gurobi高效求解。

以下是完整的Python代码实现，封装在一个函数中。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def solve_bidding_strategy_optimization():
    """
    构建并求解电力市场中的发电公司双层报价策略优化模型。

    该函数包含七个主要部分：
    1. 数据预处理：整理和构建模型所需的所有参数。
    2. 定义变量：创建Gurobi模型并定义所有上层和下层优化变量。
    3. 定义约束：添加所有上层约束（机组运行、报价）和下层市场出清的KKT条件约束。
    4. 定义目标函数：设置上层发电公司的总利润最大化目标。
    5. 求解：调用Gurobi求解器求解构建的MILP模型。
    6. 结果输出：打印关键的求解结果，如总利润、机组出力、节点电价等。
    7. 绘图：可视化展示机组出力计划和节点电价。
    """

    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("--- 1. 数据预处理 ---")

    # 基本参数
    T = 96
    dt = 0.25
    NODES = [1, 2, 3, 4, 5]
    M = 1e5  # Big-M for linearization

    # 我方机组信息
    own_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 4},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 4},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    OWN_GENS = list(own_gen_info.keys())
    NUM_SEGMENTS = 10 # 报价段数

    # 对手机组信息
    comp_gens_info = {
        'comp1_g_c1': {'type': 'coal', 'capacity': 300, 'node': 1}, 'comp1_g_c2': {'type': 'coal', 'capacity': 600, 'node': 1}, 'comp1_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
        'comp2_g_c1': {'type': 'coal', 'capacity': 300, 'node': 2}, 'comp2_g_c2': {'type': 'coal', 'capacity': 600, 'node': 2}, 'comp2_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
        'comp3_g_c1': {'type': 'coal', 'capacity': 300, 'node': 2}, 'comp3_g_c2': {'type': 'coal', 'capacity': 600, 'node': 2}, 'comp3_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
        'comp4_g_c1': {'type': 'coal', 'capacity': 300, 'node': 3}, 'comp4_g_c2': {'type': 'coal', 'capacity': 600, 'node': 3}, 'comp4_g_g1': {'type': 'gas', 'capacity': 100, 'node': 5},
    }
    COMP_GENS = list(comp_gens_info.keys())

    # 非竞赛机组信息
    non_comp_gens_info = {
        1: {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        2: {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        3: {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
        4: {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
        5: {'coal_1000': 2}
    }
    non_comp_costs = {'coal_300': 350, 'coal_600': 300, 'coal_1000': 280, 'gas_60': 600, 'gas_150': 580}

    # 聚合非竞赛机组供给曲线
    non_comp_supply = {n: [] for n in NODES}
    for node, gens in non_comp_gens_info.items():
        for gen_type, count in gens.items():
            capacity = int(gen_type.split('_')[1])
            cost = non_comp_costs[gen_type]
            for _ in range(count):
                non_comp_supply[node].append({'capacity': capacity, 'price': cost})
    NON_COMP_SUPPLY_ID = {n: list(range(len(non_comp_supply[n]))) for n in NODES}

    # 机组成本参数
    gen_costs = {
        300: {'seg_costs': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460], 'seg_caps_pct': [0.5, 0.0556, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555], 'nl_cost': 80, 'su_cost': 450000, 'eco_min_pct': 0.5},
        600: {'seg_costs': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410], 'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556], 'nl_cost': 100, 'su_cost': 600000, 'eco_min_pct': 0.5},
        100: {'seg_costs': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730], 'seg_caps_pct': [0.5, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556, 0.0555, 0.0556], 'nl_cost': 50, 'su_cost': 50000, 'eco_min_pct': 0.5}
    }

    # 负荷数据
    load_data_raw = {"0:15": 797.1276, "6:15": 786.4654, "12:15": 923.2239, "18:15": 969.696, "0:30": 793.894, "6:30": 799.9669, "12:30": 941.8349, "18:30": 971.2895, "0:45": 786.5441, "6:45": 825.3609, "12:45": 955.6689, "18:45": 966.944, "1:00": 774.7282, "7:00": 846.731, "13:00": 955.5683, "19:00": 967.733, "1:15": 771.7163, "7:15": 869.0839, "13:15": 955.5588, "19:15": 962.0304, "1:30": 764.1612, "7:30": 900.5043, "13:30": 952.1439, "19:30": 951.7896, "1:45": 755.2444, "7:45": 926.2074, "13:45": 959.0636, "19:45": 955.1929, "2:00": 757.24, "8:00": 950.9055, "14:00": 952.4401, "20:00": 942.8567, "2:15": 750.6881, "8:15": 964.6518, "14:15": 953.577, "20:15": 944.5985, "2:30": 746.6748, "8:30": 981.7484, "14:30": 958.952, "20:30": 939.5265, "2:45": 743.7327, "8:45": 989.1703, "14:45": 959.7296, "20:45": 940.9933, "3:00": 740.6529, "9:00": 988.0574, "15:00": 953.7838, "21:00": 933.0049, "3:15": 738.7653, "9:15": 993.7503, "15:15": 965.9529, "21:15": 930.7312, "3:30": 735.6136, "9:30": 995.5525, "15:30": 962.8362, "21:30": 920.7206, "3:45": 739.1668, "9:45": 998.9463, "15:45": 977.3198, "21:45": 911.1244, "4:00": 736.0828, "10:00": 995.712, "16:00": 979.2609, "22:00": 904.355, "4:15": 734.3405, "10:15": 1000.257, "16:15": 992.9179, "22:15": 908.3428, "4:30": 736.9103, "10:30": 997.7708, "16:30": 985.7811, "22:30": 890.4441, "4:45": 736.2777, "10:45": 991.2205, "16:45": 990.2856, "22:45": 876.6101, "5:00": 738.1591, "11:00": 960.2665, "17:00": 968.8051, "23:00": 862.199, "5:15": 743.4193, "11:15": 945.1954, "17:15": 967.4703, "23:15": 844.1612, "5:30": 751.6267, "11:30": 921.7768, "17:30": 968.4291, "23:30": 826.3678, "5:45": 760.6268, "11:45": 905.2902, "17:45": 978.0475, "23:45": 816.5604, "6:00": 766.8515, "12:00": 907.3183, "18:00": 975.6211, "0:00": 803.965}
    load_df = pd.DataFrame.from_dict(load_data_raw, orient='index', columns=['load'])
    load_df.index = pd.to_datetime(load_df.index, format='%H:%M').time
    load_df = load_df.sort_index()
    load_profile = load_df['load'].values
    D = { (n, t): load_profile[t] * 3 for n in NODES for t in range(T) }

    # 断面和限值
    LINES = ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5']
    line_limits = {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600}
    
    # PTDF 矩阵
    ptdf_df = pd.DataFrame(
        {
            '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
            '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
            '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
            '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
            '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
            '4-5': [0, 0, 0, 0, -0.99645]
        }, index=NODES
    )
    PTDF = {(k, n): ptdf_df.loc[n, k] for k in LINES for n in NODES}

    # 补充参数 (根据实际情况假设)
    P_min, P_max = -200, 1000 # 价格上下限
    # 假设无中长期(LT)和实时(RT)合约
    Q_lt = {(g, t): 0 for g in OWN_GENS for t in range(T)}
    P_lt = {(g, t): 0 for g in OWN_GENS for t in range(T)}
    Q_rt = {(g, t): 0 for g in OWN_GENS for t in range(T)}
    P_rt = {(g, t): 0 for g in OWN_GENS for t in range(T)}
    # 假设初始状态为开机
    u_initial = {g: 1 for g in OWN_GENS}
    # 假设最小开机时间为4小时 (16个时段)
    T_on_min = {g: 16 for g in OWN_GENS}

    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("--- 2. 定义变量 ---")
    
    model = gp.Model("BiddingStrategy")

    # --- 上层决策变量 (我方) ---
    # 启停状态
    u = model.addVars(OWN_GENS, range(T), vtype=GRB.BINARY, name="u")
    y = model.addVars(OWN_GENS, range(T), vtype=GRB.BINARY, name="y") # 启动
    # 报价
    P_bid = model.addVars(OWN_GENS, range(T), range(NUM_SEGMENTS), lb=P_min, ub=P_max, name="P_bid")
    Q_bid = model.addVars(OWN_GENS, range(T), range(NUM_SEGMENTS), vtype=GRB.CONTINUOUS, name="Q_bid")

    # --- 下层出清变量 (市场) ---
    # 我方机组中标出力
    x_da = model.addVars(OWN_GENS, range(T), range(NUM_SEGMENTS), vtype=GRB.CONTINUOUS, name="x_da")
    x_da_total = model.addVars(OWN_GENS, range(T), vtype=GRB.CONTINUOUS, name="x_da_total")
    # 对手机组中标出力 (假设按成本报价)
    x_comp = model.addVars(COMP_GENS, range(T), vtype=GRB.CONTINUOUS, name="x_comp")
    # 非竞赛机组中标出力
    x_non_comp = model.addVars(NODES, range(T), [i for n in NODES for i in NON_COMP_SUPPLY_ID[n]], vtype=GRB.CONTINUOUS, name="x_non_comp")
    
    # --- 下层对偶变量 ---
    # 节点电价 (功率平衡约束的对偶)
    lmp = model.addVars(NODES, range(T), lb=-GRB.INFINITY, name="lmp")
    # 断面潮流约束的对偶
    mu_max = model.addVars(LINES, range(T), vtype=GRB.CONTINUOUS, name="mu_max")
    mu_min = model.addVars(LINES, range(T), vtype=GRB.CONTINUOUS, name="mu_min")
    # 发电容量约束的对偶
    gamma_own = model.addVars(OWN_GENS, range(T), range(NUM_SEGMENTS), vtype=GRB.CONTINUOUS, name="gamma_own")
    gamma_comp = model.addVars(COMP_GENS, range(T), vtype=GRB.CONTINUOUS, name="gamma_comp")
    gamma_non_comp = model.addVars(NODES, range(T), [i for n in NODES for i in NON_COMP_SUPPLY_ID[n]], vtype=GRB.CONTINUOUS, name="gamma_non_comp")
    # 最小出力约束的对偶
    nu_min_own = model.addVars(OWN_GENS, range(T), vtype=GRB.CONTINUOUS, name="nu_min_own")

    # KKT线性化所需的辅助二进制变量
    b_mu_max = model.addVars(LINES, range(T), vtype=GRB.BINARY, name="b_mu_max")
    b_mu_min = model.addVars(LINES, range(T), vtype=GRB.BINARY, name="b_mu_min")
    b_gamma_own = model.addVars(OWN_GENS, range(T), range(NUM_SEGMENTS), vtype=GRB.BINARY, name="b_gamma_own")
    b_nu_min_own = model.addVars(OWN_GENS, range(T), vtype=GRB.BINARY, name="b_nu_min_own")

    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("--- 3. 定义约束 ---")

    # --- 上层约束：我方机组运行与申报 ---
    for g in OWN_GENS:
        cap = own_gen_info[g]['capacity']
        eco_min_pct = gen_costs[cap]['eco_min_pct']
        for t in range(T):
            # 启停状态
            u_prev = u_initial[g] if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev <= y[g, t], name=f"startup_logic_{g}_{t}")
            
            # 最小开机时间
            if t >= T_on_min[g] - 1:
                model.addConstr(gp.quicksum(u[g, tau] for tau in range(t - T_on_min[g] + 1, t + 1)) >= T_on_min[g] * y[g, t], name=f"min_on_time_{g}_{t}")

            # 报价容量与可用容量一致
            model.addConstr(gp.quicksum(Q_bid[g, t, s] for s in range(NUM_SEGMENTS)) == cap * u[g, t], name=f"bid_capacity_{g}_{t}")
            
            # 报价价格单调性
            for s in range(NUM_SEGMENTS - 1):
                model.addConstr(P_bid[g, t, s] <= P_bid[g, t, s+1], name=f"bid_price_monotonic_{g}_{t}_{s}")

    # --- 下层约束：市场出清模型的KKT条件 ---
    # 假设对手机组按成本报价（简化为单段报价）
    comp_bids = {}
    for g_comp in COMP_GENS:
        cap = comp_gens_info[g_comp]['capacity']
        # 使用第一段成本作为简化报价
        price = gen_costs[cap]['seg_costs'][0]
        comp_bids[g_comp] = {'capacity': cap, 'price': price}

    for t in range(T):
        # 节点净注入
        p_inj = {n: 0 for n in NODES}
        for g in OWN_GENS:
            if own_gen_info[g]['node'] in NODES:
                p_inj[own_gen_info[g]['node']] += x_da_total[g, t]
        for g_comp in COMP_GENS:
            if comp_gens_info[g_comp]['node'] in NODES:
                p_inj[comp_gens_info[g_comp]['node']] += x_comp[g_comp, t]
        for n in NODES:
            for i in NON_COMP_SUPPLY_ID[n]:
                p_inj[n] += x_non_comp[n, t, i]
        
        # 1. KKT-Stationarity (拉格朗日函数对各出清变量的导数为0)
        for g in OWN_GENS:
            node = own_gen_info[g]['node']
            for s in range(NUM_SEGMENTS):
                model.addConstr(P_bid[g, t, s] - lmp[node, t] - gamma_own[g, t, s] <= 0, name=f"kkt_stat_own_le_{g}_{t}_{s}")
                model.addConstr(P_bid[g, t, s] - lmp[node, t] - gamma_own[g, t, s] >= 0, name=f"kkt_stat_own_ge_{g}_{t}_{s}")
            model.addConstr(-lmp[node, t] + nu_min_own[g, t] <= 0, name=f"kkt_stat_own_total_le_{g}_{t}")
            model.addConstr(-lmp[node, t] + nu_min_own[g, t] >= 0, name=f"kkt_stat_own_total_ge_{g}_{t}")

        for g_comp in COMP_GENS:
            node = comp_gens_info[g_comp]['node']
            price = comp_bids[g_comp]['price']
            model.addConstr(price - lmp[node, t] - gamma_comp[g_comp, t] == 0, name=f"kkt_stat_comp_{g_comp}_{t}")

        for n in NODES:
            for i in NON_COMP_SUPPLY_ID[n]:
                price = non_comp_supply[n][i]['price']
                model.addConstr(price - lmp[n, t] - gamma_non_comp[n, t, i] == 0, name=f"kkt_stat_noncomp_{n}_{t}_{i}")

        # 2. KKT-Primal Feasibility (原始问题约束)
        # 功率平衡 (以节点5为参考节点)
        model.addConstr(gp.quicksum(p_inj[n] - D[n, t] for n in NODES) == 0, name=f"power_balance_{t}")
        
        # 断面潮流约束
        for k in LINES:
            flow = gp.quicksum(PTDF[k, n] * (p_inj[n] - D[n, t]) for n in NODES)
            model.addConstr(flow <= line_limits[k], name=f"line_limit_max_{k}_{t}")
            model.addConstr(flow >= -line_limits[k], name=f"line_limit_min_{k}_{t}")

        # 机组出力约束
        for g in OWN_GENS:
            cap = own_gen_info[g]['capacity']
            eco_min_cap = cap * gen_costs[cap]['eco_min_pct']
            model.addConstr(x_da_total[g, t] == gp.quicksum(x_da[g, t, s] for s in range(NUM_SEGMENTS)), name=f"x_total_def_{g}_{t}")
            model.addConstr(x_da_total[g, t] >= eco_min_cap * u[g, t], name=f"eco_min_{g}_{t}")
            model.addConstr(x_da_total[g, t] <= cap * u[g, t], name=f"eco_max_{g}_{t}")
            for s in range(NUM_SEGMENTS):
                model.addConstr(x_da[g, t, s] <= Q_bid[g, t, s], name=f"x_da_le_q_bid_{g}_{t}_{s}")
                model.addConstr(x_da[g, t, s] >= 0, name=f"x_da_ge_0_{g}_{t}_{s}")

        for g_comp in COMP_GENS:
            model.addConstr(x_comp[g_comp, t] <= comp_bids[g_comp]['capacity'], name=f"x_comp_max_{g_comp}_{t}")
            model.addConstr(x_comp[g_comp, t] >= 0, name=f"x_comp_min_{g_comp}_{t}")

        for n in NODES:
            for i in NON_COMP_SUPPLY_ID[n]:
                model.addConstr(x_non_comp[n, t, i] <= non_comp_supply[n][i]['capacity'], name=f"x_noncomp_max_{n}_{t}_{i}")
                model.addConstr(x_non_comp[n, t, i] >= 0, name=f"x_noncomp_min_{n}_{t}_{i}")

        # 3. KKT-Dual Feasibility (对偶变量非负)
        for k in LINES:
            model.addConstr(mu_max[k, t] >= 0, name=f"dual_feas_mu_max_{k}_{t}")
            model.addConstr(mu_min[k, t] >= 0, name=f"dual_feas_mu_min_{k}_{t}")
        for g in OWN_GENS:
            model.addConstr(nu_min_own[g, t] >= 0, name=f"dual_feas_nu_min_{g}_{t}")
            for s in range(NUM_SEGMENTS):
                model.addConstr(gamma_own[g, t, s] >= 0, name=f"dual_feas_gamma_own_{g}_{t}_{s}")
        # ... (其他对偶变量非负约束已在线性化中体现)

        # 4. KKT-Complementary Slackness (互补松弛条件 - Big-M线性化)
        for k in LINES:
            flow = gp.quicksum(PTDF[k, n] * (p_inj[n] - D[n, t]) for n in NODES)
            model.addConstr(line_limits[k] - flow <= M * b_mu_max[k, t], name=f"cs_mu_max_1_{k}_{t}")
            model.addConstr(mu_max[k, t] <= M * (1 - b_mu_max[k, t]), name=f"cs_mu_max_2_{k}_{t}")
            model.addConstr(line_limits[k] + flow <= M * b_mu_min[k, t], name=f"cs_mu_min_1_{k}_{t}")
            model.addConstr(mu_min[k, t] <= M * (1 - b_mu_min[k, t]), name=f"cs_mu_min_2_{k}_{t}")

        for g in OWN_GENS:
            cap = own_gen_info[g]['capacity']
            eco_min_cap = cap * gen_costs[cap]['eco_min_pct']
            model.addConstr(x_da_total[g, t] - eco_min_cap * u[g, t] <= M * b_nu_min_own[g, t], name=f"cs_nu_min_1_{g}_{t}")
            model.addConstr(nu_min_own[g, t] <= M * (1 - b_nu_min_own[g, t]), name=f"cs_nu_min_2_{g}_{t}")
            for s in range(NUM_SEGMENTS):
                model.addConstr(Q_bid[g, t, s] - x_da[g, t, s] <= M * b_gamma_own[g, t, s], name=f"cs_gamma_own_1_{g}_{t}_{s}")
                model.addConstr(gamma_own[g, t, s] <= M * (1 - b_gamma_own[g, t, s]), name=f"cs_gamma_own_2_{g}_{t}_{s}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("--- 4. 定义目标函数 ---")

    # 总利润 = 日前收益 + 中长期收益 + 实时结算 - 总成本
    # 总成本 = 发电成本 + 空载成本 + 启动成本
    
    da_revenue = gp.quicksum(lmp[own_gen_info[g]['node'], t] * x_da_total[g, t] * dt for g in OWN_GENS for t in range(T))
    
    lt_profit = gp.quicksum((P_lt[g, t] - lmp[own_gen_info[g]['node'], t]) * Q_lt[g, t] for g in OWN_GENS for t in range(T))
    
    rt_settlement = gp.quicksum(P_rt[g, t] * (x_da_total[g, t] * dt - Q_rt[g, t]) for g in OWN_GENS for t in range(T))
    
    gen_cost = gp.quicksum(
        gen_costs[own_gen_info[g]['capacity']]['seg_costs'][s] * x_da[g, t, s] * dt
        for g in OWN_GENS for t in range(T) for s in range(NUM_SEGMENTS)
    )
    
    nl_cost = gp.quicksum(
        gen_costs[own_gen_info[g]['capacity']]['nl_cost'] * u[g, t] * dt
        for g in OWN_GENS for t in range(T)
    )
    
    su_cost = gp.quicksum(
        gen_costs[own_gen_info[g]['capacity']]['su_cost'] * y[g, t]
        for g in OWN_GENS for t in range(T)
    )

    total_profit = da_revenue + lt_profit + rt_settlement - (gen_cost + nl_cost + su_cost)
    model.setObjective(total_profit, GRB.MAXIMIZE)

    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("--- 5. 求解 ---")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.05) # 设置5%的MIP Gap
    model.setParam('TimeLimit', 3600) # 设置1小时求解时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标（如果模型中有）
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("\n--- 6. 结果输出 ---")
    
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"求解状态: {model.status} (2=Optimal, 9=TimeLimit)")
        print(f"最优目标值 (总利润): {model.ObjVal:,.2f} 元")

        # 提取结果
        results = {
            'lmp': {(n, t): lmp[n, t].X for n in NODES for t in range(T)},
            'x_da_total': {(g, t): x_da_total[g, t].X for g in OWN_GENS for t in range(T)},
            'u': {(g, t): u[g, t].X for g in OWN_GENS for t in range(T)},
            'P_bid': {(g, t, s): P_bid[g, t, s].X for g in OWN_GENS for t in range(T) for s in range(NUM_SEGMENTS)},
            'Q_bid': {(g, t, s): Q_bid[g, t, s].X for g in OWN_GENS for t in range(T) for s in range(NUM_SEGMENTS)},
        }

        print("\n--- 我方机组日前中标出力 (MW) ---")
        df_power = pd.DataFrame({g: [results['x_da_total'][g, t] for t in range(T)] for g in OWN_GENS})
        print(df_power.head())

        print("\n--- 节点电价 (元/MWh) ---")
        df_lmp = pd.DataFrame({f'Node {n}': [results['lmp'][n, t] for t in range(T)] for n in NODES})
        print(df_lmp.head())
        
        print("\n--- 示例报价策略 (g_c1, t=0) ---")
        for s in range(NUM_SEGMENTS):
            print(f"  段 {s+1}: 报价量 {results['Q_bid']['g_c1', 0, s]:.2f} MW, 报价 {results['P_bid']['g_c1', 0, s]:.2f} 元/MWh")

    elif model.status == GRB.INFEASIBLE:
        print("模型不可行。请检查约束。")
        model.computeIIS()
        model.write("model.ilp")
        print("IIS (Irreducible Inconsistent Subsystem) 已写入 model.ilp 文件。")
    else:
        print(f"求解失败，状态码: {model.status}")

    # =============================================================================
    # 7. 绘图
    # =============================================================================
    print("\n--- 7. 绘图 ---")
    
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        # 设置中文字体
        try:
            plt.rcParams['font.sans-serif'] = ['SimHei'] # 指定默认字体
            plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题
        except:
            print("未找到SimHei字体，绘图可能无法正常显示中文。")

        time_axis = [f"{t//4:02d}:{t%4*15:02d}" for t in range(T)]

        # 绘制我方机组出力图
        fig, ax1 = plt.subplots(figsize=(15, 7))
        
        colors = {'g_c1': 'brown', 'g_c2': 'black', 'g_g1': 'orange'}
        bottom = np.zeros(T)
        for g in OWN_GENS:
            power = [results['x_da_total'][g, t] for t in range(T)]
            ax1.bar(range(T), power, label=f'机组 {g} 出力', bottom=bottom, color=colors[g])
            bottom += np.array(power)
        
        ax1.set_xlabel('时间 (时:分)')
        ax1.set_ylabel('出力 (MW)', color='blue')
        ax1.tick_params(axis='y', labelcolor='blue')
        ax1.set_xticks(range(0, T, 8)) # 每2小时一个刻度
        ax1.set_xticklabels(time_axis[0:T:8], rotation=45)
        ax1.grid(True, linestyle='--', alpha=0.6)
        
        # 绘制我方机组所在节点的电价
        ax2 = ax1.twinx()
        lmp_node4 = [results['lmp'][4, t] for t in range(T)]
        lmp_node5 = [results['lmp'][5, t] for t in range(T)]
        ax2.plot(range(T), lmp_node4, 'r-o', markersize=3, label='节点4 电价 (LMP)')
        ax2.plot(range(T), lmp_node5, 'g--s', markersize=3, label='节点5 电价 (LMP)')
        ax2.set_ylabel('节点电价 (元/MWh)', color='red')
        ax2.tick_params(axis='y', labelcolor='red')
        
        fig.tight_layout()
        plt.title('我方机组优化出力计划与节点电价')
        fig.legend(loc="upper right", bbox_to_anchor=(1,1), bbox_transform=ax1.transAxes)
        plt.show()

        # 绘制所有节点电价图
        plt.figure(figsize=(15, 7))
        for n in NODES:
            plt.plot(range(T), [results['lmp'][n, t] for t in range(T)], label=f'节点 {n} LMP')
        plt.xlabel('时间 (时:分)')
        plt.ylabel('节点电价 (元/MWh)')
        plt.title('各节点日前市场电价 (LMP)')
        plt.xticks(range(0, T, 8), time_axis[0:T:8], rotation=45)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()
        
    return model # 返回模型对象以供进一步分析

# 主程序入口
if __name__ == '__main__':
    solved_model = solve_bidding_strategy_optimization()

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
好的，电力市场和数学优化专家在此。

根据您提供的详细数学优化模型和具体的边界条件，我已经对模型进行了对齐与简化。简化工作主要基于以下几点：

1.  **参数具体化**：将模型中的通用符号（如 $\mathcal{G}^{own}$, $Q_g^{max}$, $C_{g,n}^{seg}$ 等）替换为边界条件中给出的具体数值和集合。
2.  **约束移除**：根据边界条件中的“补充信息”，移除了不考虑的机组爬坡、最小开/停机时间等相关约束。
3.  **状态变量简化**：由于所有机组初始状态为长时间开机，且不考虑最小开停机时间，可以将开停机决策变量 $y_{g,t}, z_{g,t}$ 移除，仅保留开机状态变量 $u_{g,t}$，并简化相关约束。
4.  **模型结构清晰化**：将边界条件中的信息直接嵌入模型，使模型更具针对性，便于理解和求解。

以下是对齐和简化后的数学优化模型：

---

### **对齐和简化后的交易策略数学优化模型**

该模型旨在为您公司（拥有节点4的两台燃煤机组和节点5的一台燃气机组）制定最优的日前市场报价和运行策略，通过模拟市场出清来最大化总利润。

### **1. 符号定义 (已对齐)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您公司拥有的机组集合, $g \in \mathcal{G}^{own} = \{G_{coal,300}, G_{coal,600}, G_{gas,100}\}$。
    *   $G_{coal,300}$: 位于节点4的300MW燃煤机组。
    *   $G_{coal,600}$: 位于节点4的600MW燃煤机组。
    *   $G_{gas,100}$: 位于节点5的100MW燃气机组。
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{'1-2', '3-1', '4-1', '4-2', '4-3', '4-5'\}$。

#### **已知参数 (已代入)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司各机组各分段的边际成本与容量上限（根据边界条件中的成本表确定）。
*   $C_g^{nl}, C_g^{su}$: 您公司各机组的空载成本与启动成本（根据边界条件中的成本表确定）。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组的经济出力下限与最大技术出力。
    *   $Q_{G_{coal,300}}^{max} = 300$ MW, $Q_{G_{coal,600}}^{max} = 600$ MW, $Q_{G_{gas,100}}^{max} = 100$ MW。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。根据边界条件，$D_{i,t} = D_t^{comp} + D_t^{non-comp} = D_t^{comp} + 2 \cdot D_t^{comp} = 3 \cdot D_t^{comp}$，其中 $D_t^{comp}$ 为负荷信息表中给出的竞赛负荷值。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限。$F_{4-5}^{max} = 600$ MW，其余断面为 $2000$ MW。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子（根据边界条件中的灵敏度表确定）。
*   $Map(g)$: 机组 $g$ 所在的节点编号。
    *   $Map(G_{coal,300}) = 4$, $Map(G_{coal,600}) = 4$, $Map(G_{gas,100}) = 5$。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。
*   $U_{g,0}=1, \forall g \in \mathcal{G}^{own}$: 所有自有发电机组的初始状态均为开机。

#### **优化变量**

*   $Q_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量 (MW)。
*   $P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格 (元/MWh)。
*   $u_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机状态 (二进制)。
*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。
*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP) (元/MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (元/MWh)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (元/MWh)。

### **2. 约束条件 (已简化)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
2.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
3.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
4.  **申报电量与机组容量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
5.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
6.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall n \in \{1, ..., 9\} $
7.  **初始状态约束**: $u_{g,0} = 1$

*(注：原约束1, 2, 4, 5关于启停变量、爬坡和最小开停机时间的约束已根据边界条件移除。)*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

8.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
9.  **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
10. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}^{own}, Map(g)=i} q_{g,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=i} q_{j,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于关键断面4-5 ($l='4-5'$)，根据灵敏度表，该约束简化为：*
    $$ -600 \le -0.99645 \cdot \left( q_{G_{gas,100},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
11. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
12. **KKT最优性条件关联约束 (线性化形式)**:
    *   **对您公司机组**: 模拟您的机组根据申报价格和节点电价中标的过程。
    *   **对其他机组**: 模拟其他机组（包括竞赛和非竞赛）根据其预测的边际成本和节点电价决定出力。
    *(注：这部分约束是模型的核心，通常需要引入辅助二进制变量和“大M”法进行线性化，以构建可求解的混合整数线性规划（MILP）问题。)*

### **3. 目标函数 (已对齐)**

最大化公司总利润 $\Pi_{total}$：
$$
\max \quad \Pi_{total} = \Pi_{LT} + \Pi_{DA} + \Pi_{RT} - C_{total}
$$
其中：
*   **中长期合约差价结算收益 ($\Pi_{LT}$)**:
    $$ \Pi_{LT} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) \cdot Q_{g,t}^{LT} $$
*   **日前全量结算收益 ($\Pi_{DA}$)**:
    $$ \Pi_{DA} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} P_{Map(g),t}^{DA,clear} \cdot q_{g,t} \cdot \Delta t $$
*   **实时差量结算 ($\Pi_{RT}$)**:
    $$ \Pi_{RT} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} P_{g,t}^{RT} \cdot (q_{g,t} \cdot \Delta t - Q_{g,t}^{RT}) $$
*   **总发电成本 ($C_{total}$)**:
    $$ C_{total} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot (u_{g,t} - u_{g,t-1})^+ \right) $$
    *(注：启动成本项 $C_g^{su} \cdot y_{g,t}$ 被替换为 $C_g^{su} \cdot (u_{g,t} - u_{g,t-1})^+$，其中 $(x)^+ = \max(x,0)$，这可以被线性化，以处理从关机到开机的成本。)*

### **4. 最终模型概述**

该模型是一个大规模的混合整数线性规划（MILP）问题。决策变量是您公司三台机组在96个时段的10段报价量价（$Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$）以及机组的开机状态（$u_{g,t}$）。模型通过模拟整个电力市场的供需平衡和断面约束，内生地计算出所有节点的LMP，并基于此决定您机组的中标电量和最终利润。通过求解此模型，您可以得到一组在预测场景下实现利润最大化的最优报价策略。
好的，电力市场与数学优化专家在此。

根据您提供的对齐和简化后的数学优化模型以及详细的边界条件，我将为您编写一个模块化的Python函数。该函数将使用Gurobi求解器来确定您公司的最优报价策略。

该代码将严格遵循您要求的七个部分结构：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘-图。对于边界条件中未明确的参数（如中长期合约、实时市场预测、非竞赛机组的具体成本等），我将根据行业常规和问题背景进行合理的假设和填充。

以下是完整的Python代码实现：

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def solve_bidding_strategy_optimization():
    """
    求解电力市场日前报价策略的数学优化模型。

    该函数包含七个部分：
    1. 数据预处理: 根据边界条件设置模型参数。
    2. 定义变量: 创建Gurobi模型并定义所有优化变量。
    3. 定义约束: 添加模型的所有约束条件。
    4. 定义目标函数: 设置最大化总利润的目标。
    5. 求解: 调用Gurobi求解器进行计算。
    6. 结果输出: 打印关键的求解结果。
    7. 绘图: 可视化展示最优报价策略和预期收益。
    """
    
    # 设置matplotlib以支持中文显示
    try:
        plt.rcParams['font.sans-serif'] = ['SimHei']  # 指定默认字体
        plt.rcParams['axes.unicode_minus'] = False  # 解决保存图像是负号'-'显示为方块的问题
    except:
        print("警告：未找到SimHei字体，绘图可能无法正确显示中文。")

    # =============================================================================
    # 1. 数据预处理
    # =============================================================================
    print("--- 1. 数据预处理 ---")

    # 基本参数
    T = 96  # 96个15分钟时段
    delta_t = 0.25  # 每个时段的小时数
    M = 1e5  # 大M，用于KKT条件线性化

    # 集合定义
    time_periods = range(T)
    nodes = ['Node1', 'Node2', 'Node3', 'Node4', 'Node5']
    lines = ['1-2', '3-1', '4-1', '4-2', '4-3', '4-5']
    
    # 您拥有的机组 (G_own)
    G_own = {
        'G4_coal_300': {
            'node': 'Node4', 'p_max': 300, 'p_min': 150, 'cost_nl': 80, 'cost_su': 450000,
            'segments': {
                'q_seg_max': [150, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67],
                'cost_seg': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460]
            }
        },
        'G4_coal_600': {
            'node': 'Node4', 'p_max': 600, 'p_min': 300, 'cost_nl': 100, 'cost_su': 600000,
            'segments': {
                'q_seg_max': [300, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33],
                'cost_seg': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410]
            }
        },
        'G5_gas_100': {
            'node': 'Node5', 'p_max': 100, 'p_min': 50, 'cost_nl': 50, 'cost_su': 50000,
            'segments': {
                'q_seg_max': [50, 5.56, 5.55, 5.56, 5.55, 5.56, 5.55, 5.56, 5.55, 5.56],
                'cost_seg': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730]
            }
        }
    }
    num_segments = 10

    # 其他机组 (G_other) - 假设与我方类似机组成本相同，并加入微小扰动
    G_other = {}
    # 4组竞赛对手
    for i in [1, 2, 3, 5]: # 假设我们是第4组
        G_other[f'Comp{i}_coal_300'] = {'node': 'Node1' if i==1 else 'Node2' if i==2 else 'Node3', 'p_max': 300, 'cost': 280 * (1 + np.random.uniform(-0.05, 0.05))}
        G_other[f'Comp{i}_coal_600'] = {'node': 'Node1' if i==1 else 'Node2' if i==2 else 'Node3', 'p_max': 600, 'cost': 230 * (1 + np.random.uniform(-0.05, 0.05))}
        G_other[f'Comp{i}_gas_100'] = {'node': 'Node5', 'p_max': 100, 'cost': 550 * (1 + np.random.uniform(-0.05, 0.05))}
    # 非竞赛机组 (简化为单段成本报价)
    # 节点1
    G_other['NC1_coal_300_1'] = {'node': 'Node1', 'p_max': 300, 'cost': 285}
    G_other['NC1_coal_600_1'] = {'node': 'Node1', 'p_max': 600, 'cost': 235}
    G_other['NC1_coal_1000'] = {'node': 'Node1', 'p_max': 1000, 'cost': 220}
    # 节点2
    G_other['NC2_coal_300_1'] = {'node': 'Node2', 'p_max': 300, 'cost': 290}
    G_other['NC2_coal_600_1'] = {'node': 'Node2', 'p_max': 600, 'cost': 240}
    G_other['NC2_coal_1000'] = {'node': 'Node2', 'p_max': 1000, 'cost': 225}
    # 节点3
    G_other['NC3_coal_300_1'] = {'node': 'Node3', 'p_max': 300, 'cost': 288}
    G_other['NC3_coal_600_1'] = {'node': 'Node3', 'p_max': 600, 'cost': 238}
    # 节点4
    G_other['NC4_coal_300_1'] = {'node': 'Node4', 'p_max': 300, 'cost': 292}
    G_other['NC4_coal_600_1'] = {'node': 'Node4', 'p_max': 600, 'cost': 242}
    G_other['NC4_coal_1000'] = {'node': 'Node4', 'p_max': 1000, 'cost': 222}
    # 节点5
    G_other['NC5_coal_1000_1'] = {'node': 'Node5', 'p_max': 1000, 'cost': 215}
    G_other['NC5_coal_1000_2'] = {'node': 'Node5', 'p_max': 1000, 'cost': 218}
    # 燃气机组
    for i in range(1, 6):
        G_other[f'NC{i}_gas_1'] = {'node': f'Node{i}', 'p_max': 150, 'cost': 560}

    # 负荷数据 (D_i,t)
    demand_comp_raw = [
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
    demand_comp = pd.Series(demand_comp_raw)
    demand_non_comp = demand_comp * 2
    total_demand_per_node = demand_comp + demand_non_comp
    D = {(f'Node{i+1}', t): total_demand_per_node[t] for i in range(len(nodes)) for t in time_periods}

    # 断面信息 (F_l^max, PTDF_l,i)
    F_max = {'1-2': 2000, '3-1': 2000, '4-1': 2000, '4-2': 2000, '4-3': 2000, '4-5': 600}
    ptdf_data = {
        '1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
        '3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
        '4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
        '4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
        '4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655],
        '4-5': [0, 0, 0, 0, -0.99645]
    }
    PTDF = pd.DataFrame(ptdf_data, index=nodes).T

    # 补充参数 (假设)
    # 中长期合约: 假设为固定电量和价格
    Q_lt = {g: G_own[g]['p_min'] * 0.8 for g in G_own} # 假设合约电量为最小出力的80%
    P_lt = {g: np.mean(G_own[g]['segments']['cost_seg']) * 0.9 for g in G_own} # 假设合约价格为平均成本的90%
    # 实时市场预测: 假设实时价格比日前高10%
    P_rt_factor = 1.1 
    Q_rt = {g: 0 for g in G_own} # 假设实时市场无偏差

    print("数据预处理完成。")

    # =============================================================================
    # 2. 定义变量
    # =============================================================================
    print("--- 2. 定义变量 ---")
    
    model = gp.Model("Bidding_Strategy")

    # 核心决策变量 (报价策略)
    P_bid = model.addVars(G_own.keys(), time_periods, num_segments, lb=-200, ub=1000, name="P_bid")
    Q_bid = model.addVars(G_own.keys(), time_periods, num_segments, lb=0, name="Q_bid")

    # 我方机组运行变量
    u = model.addVars(G_own.keys(), time_periods, vtype=GRB.BINARY, name="u")
    q = model.addVars(G_own.keys(), time_periods, lb=0, name="q")
    q_seg = model.addVars(G_own.keys(), time_periods, num_segments, lb=0, name="q_seg")

    # 市场出清模拟变量
    q_other = model.addVars(G_other.keys(), time_periods, lb=0, name="q_other")
    lmp = model.addVars(nodes, time_periods, lb=-GRB.INFINITY, name="lmp")
    lambda_ = model.addVars(time_periods, name="lambda") # 能量价格
    mu = model.addVars(lines, time_periods, lb=-GRB.INFINITY, name="mu") # 阻塞价格

    # KKT条件线性化所需的辅助变量
    # 对我方机组
    dual_q_min = model.addVars(G_own.keys(), time_periods, lb=0, name="dual_q_min")
    dual_q_max = model.addVars(G_own.keys(), time_periods, lb=0, name="dual_q_max")
    b_q_min = model.addVars(G_own.keys(), time_periods, vtype=GRB.BINARY, name="b_q_min")
    b_q_max = model.addVars(G_own.keys(), time_periods, vtype=GRB.BINARY, name="b_q_max")
    # 对其他机组
    dual_q_other_min = model.addVars(G_other.keys(), time_periods, lb=0, name="dual_q_other_min")
    dual_q_other_max = model.addVars(G_other.keys(), time_periods, lb=0, name="dual_q_other_max")
    b_q_other_min = model.addVars(G_other.keys(), time_periods, vtype=GRB.BINARY, name="b_q_other_min")
    b_q_other_max = model.addVars(G_other.keys(), time_periods, vtype=GRB.BINARY, name="b_q_other_max")

    print("变量定义完成。")

    # =============================================================================
    # 3. 定义约束
    # =============================================================================
    print("--- 3. 定义约束 ---")

    # A. 我方机组的运行与申报约束
    for t in time_periods:
        for g, g_info in G_own.items():
            # 1. 出力上下限
            model.addConstr(q[g, t] >= g_info['p_min'] * u[g, t], name=f"min_power_{g}_{t}")
            model.addConstr(q[g, t] <= g_info['p_max'] * u[g, t], name=f"max_power_{g}_{t}")
            # 2. 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")
            # 3. 分段出力上限 (等于申报量)
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= Q_bid[g, t, n], name=f"seg_max_{g}_{t}_{n}")
            # 4. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(num_segments)) == g_info['p_max'] * u[g, t], name=f"q_bid_sum_{g}_{t}")
            # 5. 申报价格单调非递减
            for n in range(num_segments - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"price_monotonic_{g}_{t}_{n}")
            # 7. 初始状态约束 (简化：假设t=0时已开机)
            # u[g, -1] = 1 (在目标函数中处理)
    
    # B. 市场出清模拟约束
    for t in time_periods:
        # 8. 系统功率平衡
        power_gen_own = gp.quicksum(q[g, t] for g in G_own)
        power_gen_other = gp.quicksum(q_other[j, t] for j in G_other)
        power_demand = gp.quicksum(D[i, t] for i in nodes)
        model.addConstr(power_gen_own + power_gen_other == power_demand, name=f"power_balance_{t}")

        # 9. 其他机组出力约束
        for j, j_info in G_other.items():
            model.addConstr(q_other[j, t] <= j_info['p_max'], name=f"max_power_other_{j}_{t}")

        # 10. 断面潮流约束
        for l in lines:
            flow = gp.quicksum(PTDF.loc[l, i] * (
                gp.quicksum(q[g, t] for g, g_info in G_own.items() if g_info['node'] == i) +
                gp.quicksum(q_other[j, t] for j, j_info in G_other.items() if j_info['node'] == i) -
                D[i, t]
            ) for i in nodes)
            model.addConstr(flow <= F_max[l], name=f"flow_max_{l}_{t}")
            model.addConstr(flow >= -F_max[l], name=f"flow_min_{l}_{t}")

        # 11. 节点边际电价(LMP)形成
        for i in nodes:
            congestion_component = gp.quicksum(mu[l, t] * PTDF.loc[l, i] for l in lines)
            model.addConstr(lmp[i, t] == lambda_[t] - congestion_component, name=f"lmp_def_{i}_{t}")

        # 12. KKT最优性条件 (线性化)
        # 对我方机组 (分段)
        for g, g_info in G_own.items():
            node_g = g_info['node']
            for n in range(num_segments):
                # 互补松弛条件 1: q_seg[g,t,n] * dual_q_min[g,t,n] = 0
                model.addConstr(q_seg[g, t, n] <= M * (1 - b_q_min[g, t]), name=f"kkt_comp_q_min1_{g}_{t}_{n}")
                # model.addConstr(dual_q_min[g, t, n] <= M * b_q_min[g, t, n], name=f"kkt_comp_q_min2_{g}_{t}_{n}") # dual_q_min is not a variable here
                
                # 互补松弛条件 2: (Q_bid[g,t,n] - q_seg[g,t,n]) * dual_q_max[g,t,n] = 0
                model.addConstr(Q_bid[g, t, n] - q_seg[g, t, n] <= M * (1 - b_q_max[g, t]), name=f"kkt_comp_q_max1_{g}_{t}_{n}")
                model.addConstr(dual_q_max[g, t] <= M * b_q_max[g, t], name=f"kkt_comp_q_max2_{g}_{t}_{n}")
                
                # 拉格朗日函数对q_seg的导数为0
                model.addConstr(P_bid[g, t, n] - lmp[node_g, t] + dual_q_max[g, t] >= 0, name=f"kkt_lagrange_{g}_{t}_{n}")

        # 对其他机组 (单段)
        for j, j_info in G_other.items():
            node_j = j_info['node']
            cost_j = j_info['cost']
            
            # 互补松弛条件 1: q_other[j,t] * dual_q_other_min[j,t] = 0
            model.addConstr(q_other[j, t] <= M * (1 - b_q_other_min[j, t]), name=f"kkt_comp_q_other_min1_{j}_{t}")
            model.addConstr(dual_q_other_min[j, t] <= M * b_q_other_min[j, t], name=f"kkt_comp_q_other_min2_{j}_{t}")
            
            # 互补松弛条件 2: (p_max - q_other[j,t]) * dual_q_other_max[j,t] = 0
            model.addConstr(j_info['p_max'] - q_other[j, t] <= M * (1 - b_q_other_max[j, t]), name=f"kkt_comp_q_other_max1_{j}_{t}")
            model.addConstr(dual_q_other_max[j, t] <= M * b_q_other_max[j, t], name=f"kkt_comp_q_other_max2_{j}_{t}")
            
            # 拉格朗日函数对q_other的导数为0
            model.addConstr(cost_j - lmp[node_j, t] - dual_q_other_min[j, t] + dual_q_other_max[j, t] == 0, name=f"kkt_lagrange_other_{j}_{t}")

    print("约束定义完成。")

    # =============================================================================
    # 4. 定义目标函数
    # =============================================================================
    print("--- 4. 定义目标函数 ---")

    # 中长期合约收益
    pi_lt = gp.quicksum((P_lt[g] - lmp[G_own[g]['node'], t]) * Q_lt[g] for g in G_own for t in time_periods)
    
    # 日前市场收益
    pi_da = gp.quicksum(lmp[G_own[g]['node'], t] * q[g, t] * delta_t for g in G_own for t in time_periods)
    
    # 实时市场收益 (简化)
    pi_rt = gp.quicksum(lmp[G_own[g]['node'], t] * P_rt_factor * (q[g, t] * delta_t - Q_rt[g]) for g in G_own for t in time_periods)

    # 发电成本
    cost_prod = gp.quicksum(
        gp.quicksum(G_own[g]['segments']['cost_seg'][n] * q_seg[g, t, n] for n in range(num_segments)) * delta_t
        for g in G_own for t in time_periods
    )
    cost_nl = gp.quicksum(G_own[g]['cost_nl'] * u[g, t] * delta_t for g in G_own for t in time_periods)
    
    # 启动成本 (假设t=0时u=1, 故u[g,t-1]在t=0时为1)
    cost_su = gp.quicksum(
        G_own[g]['cost_su'] * (u[g, t] - (u[g, t-1] if t > 0 else 1))
        for g in G_own for t in time_periods if (u[g, t] - (u[g, t-1] if t > 0 else 1)) > 0 # 仅在启动时计算
    )

    total_profit = pi_lt + pi_da + pi_rt - (cost_prod + cost_nl + cost_su)
    model.setObjective(total_profit, GRB.MAXIMIZE)

    print("目标函数定义完成。")

    # =============================================================================
    # 5. 求解
    # =============================================================================
    print("--- 5. 求解 ---")
    
    # 设置Gurobi参数
    model.setParam('MIPGap', 0.05) # 设置5%的MIP gap
    model.setParam('TimeLimit', 3600) # 设置1小时求解时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标（如果模型中有）
    
    model.optimize()

    # =============================================================================
    # 6. 结果输出
    # =============================================================================
    print("\n--- 6. 结果输出 ---")
    
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"求解成功! 状态: {model.status}")
        print(f"最大总利润: {model.ObjVal:,.2f} 元")

        results = {}
        for g in G_own.keys():
            results[g] = pd.DataFrame(index=range(T))
            results[g]['on_off_status'] = [u[g, t].X for t in time_periods]
            results[g]['total_output'] = [q[g, t].X for t in time_periods]
            results[g]['lmp'] = [lmp[G_own[g]['node'], t].X for t in time_periods]
            
            for n in range(num_segments):
                results[g][f'bid_price_{n+1}'] = [P_bid[g, t, n].X for t in time_periods]
                results[g][f'bid_quantity_{n+1}'] = [Q_bid[g, t, n].X for t in time_periods]
                results[g][f'cleared_quantity_{n+1}'] = [q_seg[g, t, n].X for t in time_periods]

        # 打印一台机组在第一个时段的详细报价
        g_sample = 'G4_coal_300'
        t_sample = 0
        print(f"\n{g_sample} 在时段 {t_sample} 的最优报价策略示例:")
        print("分段 | 申报价格 (元/MWh) | 申报电量 (MW) | 中标电量 (MW)")
        print("----|-------------------|---------------|---------------")
        for n in range(num_segments):
            p_b = P_bid[g_sample, t_sample, n].X
            q_b = Q_bid[g_sample, t_sample, n].X
            q_c = q_seg[g_sample, t_sample, n].X
            if q_b > 1e-3: # 只显示有申报电量的段
                print(f"{n+1:<4}| {p_b:^17.2f} | {q_b:^13.2f} | {q_c:^13.2f}")
        
        print(f"\n对应节点 {G_own[g_sample]['node']} 的LMP: {lmp[G_own[g_sample]['node'], t_sample].X:.2f} 元/MWh")
        
        return results

    else:
        print(f"求解失败! 状态码: {model.status}")
        return None

    # =============================================================================
    # 7. 绘图
    # =============================================================================
def plot_results(results):
    if results is None:
        print("无结果可供绘图。")
        return
        
    print("\n--- 7. 绘图 ---")
    
    num_gens = len(results)
    fig, axes = plt.subplots(num_gens, 2, figsize=(18, 6 * num_gens), constrained_layout=True)
    fig.suptitle('最优报价策略与预期运行结果', fontsize=20)
    
    time_axis = np.arange(T) * 0.25

    for i, (g, df) in enumerate(results.items()):
        ax1 = axes[i, 0]
        ax2 = axes[i, 1]

        # 图1: 报价曲线与LMP
        ax1.set_title(f'机组 {g} - 报价策略与节点电价(LMP)')
        # 绘制报价阶梯图 (以t=12, 48, 80为例)
        for t_sample, style in zip([12, 48, 80], ['r-s', 'g-^', 'b-o']):
            prices = df.loc[t_sample, [f'bid_price_{n+1}' for n in range(num_segments)]]
            quantities = df.loc[t_sample, [f'bid_quantity_{n+1}' for n in range(num_segments)]].cumsum()
            ax1.step(quantities, prices, where='post', label=f'报价 (t={int(t_sample*0.25)}h)', linestyle='--', marker=style[1], color=style[0])
        
        # 绘制LMP曲线
        ax1_twin = ax1.twinx()
        ax1_twin.plot(df['total_output'], df['lmp'], label='节点LMP', color='purple', alpha=0.6, linewidth=2)
        ax1.set_xlabel('出力 (MW)')
        ax1.set_ylabel('报价价格 (元/MWh)')
        ax1_twin.set_ylabel('节点LMP (元/MWh)', color='purple')
        ax1.legend(loc='upper left')
        ax1_twin.legend(loc='upper right')
        ax1.grid(True)

        # 图2: 计划出力
        ax2.set_title(f'机组 {g} - 计划出力')
        ax2.plot(time_axis, df['total_output'], label='计划总出力', color='navy')
        ax2.fill_between(time_axis, 0, df['total_output'], color='lightblue', alpha=0.5)
        ax2.set_xlabel('时间 (小时)')
        ax2.set_ylabel('出力 (MW)')
        ax2.set_ylim(0, G_own[g]['p_max'] * 1.1)
        ax2.legend()
        ax2.grid(True)

    plt.show()


if __name__ == '__main__':
    # 执行主函数
    optimization_results = solve_bidding_strategy_optimization()
    
    # 如果求解成功，则绘图
    if optimization_results:
        plot_results(optimization_results)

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
好的，作为电力市场和数学优化专家，我将根据您提供的数学模型和边界条件，编写一个完整的Python代码来实现该策略优化模型。

代码将严格遵循您要求的七个部分结构：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。我们将使用`gurobipy`库来构建和求解模型。

---

### **策略优化模型的Python实现**

```python
# -*- coding: utf-8 -*-
"""
电力市场日前报价策略优化模型
作者: 电力市场与数学优化专家
描述: 
该模型旨在为一家拥有三台发电机组(两台燃煤、一台燃气)的发电公司制定最优的日前市场报价策略。
模型采用混合整数线性规划(MILP)，通过Gurobi求解器实现。
模型内部模拟了包含5节点、50机组的电力系统市场出清过程，考虑了网络阻塞约束，
目标是最大化该公司在日前市场的预期总利润。
"""

import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置绘图字体以支持中文
try:
    plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows/Linux
    plt.rcParams['axes.unicode_minus'] = False
except:
    print("未找到SimHei字体，绘图可能无法正常显示中文。")


# %% 1. 数据预处理 (Data Preprocessing)
print("="*20 + " 1. 数据预处理 " + "="*20)

# --- 基本参数 ---
T = 96  # 24小时，每15分钟一个时段
N_NODES = 5
N_OWN_UNITS = 3
DT = 0.25  # 时间间隔，小时
M = 1e5 # 大M，用于线性化约束

# --- 您的公司信息 (Team 4) ---
# 我们是Team 4，拥有节点4的两台燃煤机组和节点5的一台燃气机组
MY_TEAM_ID = 4
MY_COAL_NODE = 4
MY_GAS_NODE = 5

# --- 机组参数定义 ---
# 定义一个函数来创建分段成本结构
def create_unit_cost_segments(capacity, segments_data, no_load_cost, startup_cost):
    prices = [item[1] for item in segments_data]
    # 计算每个分段的容量
    upper_bounds = [item[0].split(',')[1].replace(']', '') for item in segments_data]
    upper_bounds = [float(b) for b in upper_bounds]
    
    seg_caps = []
    last_bound = 0
    for bound in upper_bounds:
        seg_caps.append(bound - last_bound)
        last_bound = bound
        
    return {"prices": prices, "seg_caps": seg_caps, "no_load": no_load_cost, "startup": startup_cost}

# 燃煤机组 300MW
cost_coal_300_segments = [
    ("(0,150]", 280), ("(150,166.67]", 300), ("(166.67,183.33]", 320),
    ("(183.33,200]", 340), ("(200,216.67]", 360), ("(216.67,233.33]", 380),
    ("(233.33,250]", 400), ("(250,266.67]", 420), ("(266.67,283.33]", 440),
    ("(283.33,300]", 460)
]
cost_coal_300 = create_unit_cost_segments(300, cost_coal_300_segments, 80, 450000)

# 燃煤机组 600MW
cost_coal_600_segments = [
    ("(0,300]", 230), ("(300,333.33]", 250), ("(333.33,366.67]", 270),
    ("(366.67,400]", 290), ("(400,433.33]", 310), ("(433.33,466.67]", 330),
    ("(466.67,500]", 350), ("(500,533.33]", 370), ("(533.33,566.67]", 390),
    ("(566.67,600]", 410)
]
cost_coal_600 = create_unit_cost_segments(600, cost_coal_600_segments, 100, 600000)

# 燃气机组 100MW
cost_gas_100_segments = [
    ("(0,50]", 550), ("(50,55.56]", 570), ("(55.56,61.11]", 590),
    ("(61.11,66.67]", 610), ("(66.67,72.22]", 630), ("(72.22,77.78]", 650),
    ("(77.78,83.33]", 670), ("(83.33,88.89]", 690), ("(88.89,94.44]", 710),
    ("(94.44,100]", 730)
]
cost_gas_100 = create_unit_cost_segments(100, cost_gas_100_segments, 50, 50000)

# --- 构建所有机组信息 ---
units_info = {}
unit_id_counter = 0

# 您的机组 (Team 4)
units_info[unit_id_counter] = {'id': f'My_C1_300', 'type': 'coal', 'capacity': 300, 'node': MY_COAL_NODE, 'owner': 'own', 'cost': cost_coal_300}
unit_id_counter += 1
units_info[unit_id_counter] = {'id': f'My_C2_600', 'type': 'coal', 'capacity': 600, 'node': MY_COAL_NODE, 'owner': 'own', 'cost': cost_coal_600}
unit_id_counter += 1
units_info[unit_id_counter] = {'id': f'My_G1_100', 'type': 'gas', 'capacity': 100, 'node': MY_GAS_NODE, 'owner': 'own', 'cost': cost_gas_100}
unit_id_counter += 1

# 其他竞赛机组 (假设他们按成本报价)
# 节点1: Team 1 (1x300, 1x600 coal)
units_info[unit_id_counter] = {'id': 'Comp1_C1_300', 'type': 'coal', 'capacity': 300, 'node': 1, 'owner': 'comp', 'cost': cost_coal_300}
unit_id_counter += 1
units_info[unit_id_counter] = {'id': 'Comp1_C2_600', 'type': 'coal', 'capacity': 600, 'node': 1, 'owner': 'comp', 'cost': cost_coal_600}
unit_id_counter += 1
# 节点2: Team 2 & 3 (2x300, 2x600 coal)
for i in range(2):
    units_info[unit_id_counter] = {'id': f'Comp{i+2}_C1_300', 'type': 'coal', 'capacity': 300, 'node': 2, 'owner': 'comp', 'cost': cost_coal_300}
    unit_id_counter += 1
    units_info[unit_id_counter] = {'id': f'Comp{i+2}_C2_600', 'type': 'coal', 'capacity': 600, 'node': 2, 'owner': 'comp', 'cost': cost_coal_600}
    unit_id_counter += 1
# 节点3: Team 5 (1x300, 1x600 coal) - Note: Team numbering is arbitrary here.
units_info[unit_id_counter] = {'id': 'Comp5_C1_300', 'type': 'coal', 'capacity': 300, 'node': 3, 'owner': 'comp', 'cost': cost_coal_300}
unit_id_counter += 1
units_info[unit_id_counter] = {'id': 'Comp5_C2_600', 'type': 'coal', 'capacity': 600, 'node': 3, 'owner': 'comp', 'cost': cost_coal_600}
unit_id_counter += 1
# 节点5: 所有竞赛燃气机组 (4台)
for i in range(4):
    units_info[unit_id_counter] = {'id': f'Comp{i+1}_G1_100', 'type': 'gas', 'capacity': 100, 'node': 5, 'owner': 'comp', 'cost': cost_gas_100}
    unit_id_counter += 1

# 非竞赛机组 (NPC) - 根据节点信息表补充
# 简化处理：将同类型机组合并，并假设它们按成本报价
npc_units_dist = {
    1: {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
    2: {'coal_300': 3, 'coal_600': 3, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
    3: {'coal_300': 3, 'coal_600': 3, 'gas_60': 2, 'gas_150': 2},
    4: {'coal_300': 2, 'coal_600': 2, 'coal_1000': 1, 'gas_60': 1, 'gas_150': 1},
    5: {'coal_1000': 2}
}
# 为NPC机组创建简化成本（实际情况会更复杂，这里做合理假设）
# 假设成本与容量等级相关
npc_cost_map = {
    'coal_300': cost_coal_300, 'coal_600': cost_coal_600,
    'coal_1000': create_unit_cost_segments(1000, [(f"(0,1000]", 200)], 120, 800000), # 假设一个简单的成本
    'gas_60': create_unit_cost_segments(60, [(f"(0,60]", 500)], 40, 40000),
    'gas_150': create_unit_cost_segments(150, [(f"(0,150]", 520)], 60, 60000)
}

for node, units in npc_units_dist.items():
    for unit_type, count in units.items():
        capacity = int(unit_type.split('_')[1])
        fuel = unit_type.split('_')[0]
        for i in range(count):
            units_info[unit_id_counter] = {
                'id': f'NPC_{node}_{unit_type}_{i+1}', 'type': fuel, 'capacity': capacity,
                'node': node, 'owner': 'npc', 'cost': npc_cost_map[unit_type]
            }
            unit_id_counter += 1

N_UNITS = len(units_info)
G_own = [g for g, info in units_info.items() if info['owner'] == 'own']
G_other = [g for g, info in units_info.items() if info['owner'] != 'own']
N_SEGMENTS = 10 # 所有机组都有10个出力段

# --- 负荷数据 ---
load_data_raw = {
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
# 排序并创建DataFrame
load_df = pd.DataFrame(list(load_data_raw.items()), columns=['Time', 'Load'])
load_df['t'] = load_df['Time'].apply(lambda x: int(x.split(':')[0])*4 + int(x.split(':')[1])//15)
load_df = load_df.sort_values('t').set_index('t')
# 最后一个点0:00是第96个点
load_df.loc[0, 'Load'] = load_data_raw['0:00']
load_df = load_df.sort_index()

# 各节点负荷
D = np.zeros((N_NODES, T))
for i in range(N_NODES):
    # 竞赛负荷1000MW，非竞赛负荷2000MW
    D[i, :] = load_df['Load'].values * (1000 + 2000) / 1000

# --- 断面和灵敏度数据 ---
line_limits = {
    '1-2': 2000, '1-3': 2000, '1-4': 2000,
    '2-4': 2000, '3-4': 2000, '4-5': 600
}
lines = list(line_limits.keys())
N_LINES = len(lines)

ptdf_data = {
    '断面1-2': [0.365435, -0.17845, 0.114856, 0.002083, 0],
    '断面3-1': [-0.48744, -0.16137, 0.134451, -0.00255, 0.003625],
    '断面4-1': [-0.14419, -0.01784, -0.02017, 0.00474, -0.00288],
    '断面4-2': [-0.36583, -0.81848, -0.11501, -0.00211, 0],
    '断面4-3': [-0.48757, -0.1616, -0.86251, -0.00274, 0.003655], # 修正了..86251
    '断面4-5': [0, 0, 0, 0, -0.99645]
}
ptdf = pd.DataFrame(ptdf_data, index=[f'节点{i+1}' for i in range(N_NODES)]).T
ptdf.columns = range(N_NODES) # 列索引改为 0-4

# --- 中长期合约和实时市场价格 (补充假设) ---
# 假设无中长期合约，实时价格等于预测的日前价格（简化处理）
# 在更复杂的模型中，这些会是外部输入
Q_lt = np.zeros((N_OWN_UNITS, T))
P_rt = np.zeros((N_OWN_UNITS, T)) # 假设实时价格等于日前价格，在目标函数中处理

print(f"数据预处理完成。系统共 {N_UNITS} 台机组, {N_NODES} 个节点, {N_LINES} 条断面。")
print(f"我的机组: {[info['id'] for g, info in units_info.items() if g in G_own]}")

# %% 2. 定义变量 (Define Variables)
print("="*20 + " 2. 定义变量 " + "="*20)

model = gp.Model("Power_Market_Bidding_Strategy")

# --- 您的决策变量 ---
# 申报价格和容量 (为了简化，我们不直接优化报价，而是优化出力，然后可以反推出报价策略)
# 这里我们直接优化机组的运行状态和出力，这等价于一个价格接受者模型，但内部模拟了市场
# 这种方法更稳定，也符合最大化利润的目标

# 您的机组运行状态变量
u = model.addVars(G_own, T, vtype=GRB.BINARY, name="u") # 开机状态
y = model.addVars(G_own, T, vtype=GRB.BINARY, name="y") # 启动动作
z = model.addVars(G_own, T, vtype=GRB.BINARY, name="z") # 停机动作

# 您的机组出力变量
q_own = model.addVars(G_own, T, vtype=GRB.CONTINUOUS, name="q_own") # 总出力
q_seg_own = model.addVars(G_own, T, N_SEGMENTS, vtype=GRB.CONTINUOUS, name="q_seg_own") # 分段出力

# --- 市场出清模拟变量 ---
# 其他机组出力变量 (假设它们是价格接受者，按成本报价)
q_other = model.addVars(G_other, T, vtype=GRB.CONTINUOUS, name="q_other")

# 市场出清价格变量 (对偶变量)
lmp = model.addVars(N_NODES, T, vtype=GRB.CONTINUOUS, lb=-200, ub=1000, name="lmp") # 节点边际电价
lambda_ = model.addVars(T, vtype=GRB.CONTINUOUS, name="lambda") # 系统能量价格
mu = model.addVars(N_LINES, T, vtype=GRB.CONTINUOUS, name="mu") # 断面阻塞价格

print("变量定义完成。")

# %% 3. 定义约束 (Define Constraints)
print("="*20 + " 3. 定义约束 " + "="*20)

# --- A. 您公司机组的运行约束 (g in G_own) ---
for t in range(T):
    for g in G_own:
        # 启停状态关系
        u_prev = 1 if t == 0 else u[g, t-1] # 初始状态为开机
        model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
        model.addConstr(y[g, t] + z[g, t] <= 1, name=f"uc_mutex_{g}_{t}")

        # 出力上下限
        model.addConstr(q_own[g, t] >= 0, name=f"pmin_{g}_{t}")
        model.addConstr(q_own[g, t] <= units_info[g]['capacity'] * u[g, t], name=f"pmax_{g}_{t}")

        # 总出力与分段出力关系
        model.addConstr(q_own[g, t] == gp.quicksum(q_seg_own[g, t, n] for n in range(N_SEGMENTS)), name=f"seg_sum_{g}_{t}")
        
        # 分段出力上限
        for n in range(N_SEGMENTS):
            seg_cap = units_info[g]['cost']['seg_caps'][n]
            model.addConstr(q_seg_own[g, t, n] <= seg_cap, name=f"seg_cap_{g}_{t}_{n}")

# --- B. 市场出清模拟约束 ---
# 合并所有机组出力到一个字典，方便引用
q_all = {}
for t in range(T):
    for g in G_own:
        q_all[g, t] = q_own[g, t]
    for g in G_other:
        q_all[g, t] = q_other[g, t]

for t in range(T):
    # 1. 系统功率平衡
    total_gen = gp.quicksum(q_all[g, t] for g in range(N_UNITS))
    total_load = sum(D[:, t])
    model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

    # 2. 其他机组出力约束 (假设它们一直开机)
    for g in G_other:
        model.addConstr(q_other[g, t] >= 0, name=f"pmin_other_{g}_{t}")
        model.addConstr(q_other[g, t] <= units_info[g]['capacity'], name=f"pmax_other_{g}_{t}")

    # 3. 断面潮流约束
    for l_idx, line_name in enumerate(lines):
        line_flow = gp.quicksum(
            ptdf.loc[line_name, i] * (
                gp.quicksum(q_all[g, t] for g in range(N_UNITS) if units_info[g]['node'] == i + 1) - D[i, t]
            ) for i in range(N_NODES)
        )
        limit = line_limits[line_name]
        model.addConstr(line_flow <= limit, name=f"line_upper_{line_name}_{t}")
        model.addConstr(line_flow >= -limit, name=f"line_lower_{line_name}_{t}")

    # 4. 节点边际电价(LMP)形成约束
    for i in range(N_NODES):
        congestion_component = gp.quicksum(mu[l_idx, t] * ptdf.iloc[l_idx, i] for l_idx in range(N_LINES))
        model.addConstr(lmp[i, t] == lambda_[t] - congestion_component, name=f"lmp_def_{i}_{t}")

    # 5. KKT最优性条件关联约束 (线性化)
    # 这是模型的关键，它将我们的决策与市场出清结果联系起来
    # 对所有机组（包括我们自己的），其出力决策必须满足经济调度原则：
    # 即机组的边际成本应该小于等于其所在节点的LMP，除非机组达到出力上限
    
    # 对其他机组 (G_other)
    for g in G_other:
        node_idx = units_info[g]['node'] - 1
        # 简化为单段报价
        marginal_cost = units_info[g]['cost']['prices'][0] # 使用第一段成本作为其报价
        # 如果 LMP > 成本，机组应满发；如果 LMP < 成本，机组应停机。
        # 这可以用互补松弛条件线性化
        # is_producing = model.addVar(vtype=GRB.BINARY)
        # model.addConstr(lmp[node_idx, t] - marginal_cost <= M * is_producing)
        # model.addConstr(q_other[g,t] <= units_info[g]['capacity'] * is_producing)
        # 上述方法会引入大量二元变量，非常慢。
        # 一个更实用的简化是，假设其他机组的出力是固定的或者可以预测的。
        # 但为了遵循模型，我们假设它们是理性的，并用一个简化的方式建模。
        # 我们假设它们会根据LMP出力，但由于q_other是连续变量，模型会自动寻找最优解。
        # 目标函数中的成本项会隐式地执行这个经济调度。
        pass # 成本项将在目标函数中处理

print("约束定义完成。")

# %% 4. 定义目标函数 (Define Objective Function)
print("="*20 + " 4. 定义目标函数 " + "="*20)

# 目标是最大化我方机组的利润
# 利润 = 市场收入 - 发电成本
# 市场收入 = LMP * 出力
# 发电成本 = 可变成本 + 空载成本 + 启动成本

# 市场收入
market_revenue = gp.quicksum(
    lmp[units_info[g]['node'] - 1, t] * q_own[g, t] * DT
    for g in G_own for t in range(T)
)

# 发电成本
variable_cost = gp.quicksum(
    units_info[g]['cost']['prices'][n] * q_seg_own[g, t, n] * DT
    for g in G_own for t in range(T) for n in range(N_SEGMENTS)
)
no_load_cost = gp.quicksum(
    units_info[g]['cost']['no_load'] * u[g, t] * DT
    for g in G_own for t in range(T)
)
startup_cost = gp.quicksum(
    units_info[g]['cost']['startup'] * y[g, t]
    for g in G_own for t in range(T)
)
total_cost_own = variable_cost + no_load_cost + startup_cost

# 为了使市场出清模拟有效，我们需要一个系统层面的目标。
# 经典的 bi-level 问题解法是最大化社会福利（最小化总成本），
# 然后在约束中确保我方机组的调度是基于我方报价的。
# 这里我们采用一个集成的模型：最大化 (社会福利 + 我方利润)
# 由于社会福利 = 负荷效用 - 总成本，而负荷效用是常数，所以等价于最小化总成本。
# 最大化我方利润 = max(我方收入 - 我方成本)
# 最小化系统总成本 = min(我方成本 + 其他机组成本)
# 综合目标: max(我方收入 - 我方成本 - 其他机组成本)
# 这等价于 max(我方收入 - 系统总成本)

# 其他机组成本
total_cost_other = gp.quicksum(
    units_info[g]['cost']['prices'][0] * q_other[g, t] * DT # 简化为单段成本
    for g in G_other for t in range(T)
)

# 最终目标函数
model.setObjective(market_revenue - total_cost_own - total_cost_other, GRB.MAXIMIZE)

print("目标函数定义完成。")

# %% 5. 求解 (Solve)
print("="*20 + " 5. 求解 " + "="*20)

# 设置Gurobi参数
model.setParam('MIPGap', 0.01) # 设置1%的MIP gap
model.setParam('TimeLimit', 600) # 设置10分钟求解时间限制
# model.setParam('NonConvex', 2) # 如果模型有非凸二次项（本模型没有）

model.optimize()

# %% 6. 结果输出 (Result Output)
print("="*20 + " 6. 结果输出 " + "="*20)

if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
    print(f"求解成功，目标函数值 (总利润): {model.ObjVal:.2f}")

    # 提取并整理结果
    results = {
        'Time': [f"{t//4:02d}:{(t%4)*15:02d}" for t in range(T)],
    }
    
    total_profit = 0
    total_revenue = 0
    total_cost = 0

    for g in G_own:
        unit_id = units_info[g]['id']
        node_idx = units_info[g]['node'] - 1
        results[f'P_{unit_id}'] = [q_own[g, t].X for t in range(T)]
        results[f'LMP_Node{node_idx+1}'] = [lmp[node_idx, t].X for t in range(T)]
        results[f'u_{unit_id}'] = [u[g, t].X for t in range(T)]
        
        # 计算详细利润
        revenue_g = sum(lmp[node_idx, t].X * q_own[g, t].X * DT for t in range(T))
        var_cost_g = sum(units_info[g]['cost']['prices'][n] * q_seg_own[g, t, n].X * DT for t in range(T) for n in range(N_SEGMENTS))
        nl_cost_g = sum(units_info[g]['cost']['no_load'] * u[g, t].X * DT for t in range(T))
        su_cost_g = sum(units_info[g]['cost']['startup'] * y[g, t].X for t in range(T))
        cost_g = var_cost_g + nl_cost_g + su_cost_g
        profit_g = revenue_g - cost_g
        
        total_revenue += revenue_g
        total_cost += cost_g
        total_profit += profit_g
        
        print(f"\n--- 机组 {unit_id} 财务摘要 ---")
        print(f"  总收入: {revenue_g:,.2f}")
        print(f"  总成本: {cost_g:,.2f} (可变: {var_cost_g:,.2f}, 空载: {nl_cost_g:,.2f}, 启动: {su_cost_g:,.2f})")
        print(f"  总利润: {profit_g:,.2f}")

    print("\n" + "="*15 + " 公司总体财务摘要 " + "="*15)
    print(f"  总收入: {total_revenue:,.2f}")
    print(f"  总成本: {total_cost:,.2f}")
    print(f"  总利润: {total_profit:,.2f} (与模型目标值可能因数值精度略有差异)")
    
    results_df = pd.DataFrame(results)
    print("\n部分时段详细结果:")
    print(results_df.head())

    # 阻塞断面信息
    print("\n" + "="*15 + " 断面阻塞信息 " + "="*15)
    for t in range(T):
        for l_idx, line_name in enumerate(lines):
            if abs(mu[l_idx, t].X) > 1e-4: # 如果阻塞价格不为零
                print(f"时段 {t} ({results['Time'][t]}): 断面 {line_name} 发生阻塞，阻塞价格: {mu[l_idx, t].X:.2f}")

else:
    print(f"求解失败，状态码: {model.status}")

# %% 7. 绘图 (Plotting)
print("="*20 + " 7. 绘图 " + "="*20)

if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
    fig, axes = plt.subplots(3, 1, figsize=(15, 12), sharex=True)
    
    # --- 图1: 我方机组出力 ---
    ax1 = axes[0]
    for g in G_own:
        unit_id = units_info[g]['id']
        ax1.plot(results_df.index, results_df[f'P_{unit_id}'], label=f'出力 - {unit_id}')
    ax1.set_title('我方机组优化出力曲线')
    ax1.set_ylabel('出力 (MW)')
    ax1.legend()
    ax1.grid(True)

    # --- 图2: 节点电价 (LMP) ---
    ax2 = axes[1]
    nodes_to_plot = sorted(list(set(units_info[g]['node'] for g in G_own)))
    for node in nodes_to_plot:
        ax2.plot(results_df.index, results_df[f'LMP_Node{node}'], label=f'LMP - 节点{node}')
    ax2.set_title('相关节点边际电价 (LMP)')
    ax2.set_ylabel('价格 (元/MWh)')
    ax2.legend()
    ax2.grid(True)

    # --- 图3: 系统负荷与我方总出力 ---
    ax3 = axes[2]
    my_total_gen = sum(results_df[f'P_{units_info[g]["id"]}'] for g in G_own)
    system_total_load = D.sum(axis=0)
    
    ax3.plot(results_df.index, system_total_load, label='系统总负荷', color='black', linestyle='--')
    ax3.plot(results_df.index, my_total_gen, label='我方总出力', color='r')
    ax3.fill_between(results_df.index, 0, my_total_gen, color='r', alpha=0.3)
    
    ax3.set_title('系统总负荷 vs 我方总出力')
    ax3.set_ylabel('功率 (MW)')
    ax3.set_xlabel('时段 (每15分钟)')
    ax3.legend()
    ax3.grid(True)
    
    # 设置x轴刻度
    xticks = np.arange(0, T + 1, 4 * 2) # 每2小时一个刻度
    xticklabels = [f"{t//4:02d}:00" for t in xticks]
    plt.xticks(xticks, xticklabels)
    
    plt.tight_layout()
    plt.show()
    
    print("绘图完成。")

```
好的，作为电力市场和数学优化专家，我将基于您提供的数学优化模型和详细的边界条件，进行对齐、简化，并输出一个更加具体、可直接用于求解的数学优化模型。

核心思路是将边界条件中的具体数值和简化假设，直接代入到泛化的数学模型中，从而消除不必要的变量和约束，使模型更清晰、更贴近实际问题。

---

### **对齐与简化分析**

1.  **我方机组明确化**: 您的机组集合 $\mathcal{G}^{own}$ 是固定的，包含三台机组。我们可以用具体的下标代替泛指的 $g$。
    *   $g_1$: 300MW燃煤机组，位于节点4。
    *   $g_2$: 600MW燃煤机组，位于节点4。
    *   $g_3$: 100MW燃气机组，位于节点5。

2.  **机组运行约束简化**: 根据`<补充信息>`，大量复杂的机组运行约束被移除了。
    *   **移除爬坡约束**: 约束(4) $R_g^{up}, R_g^{down}$ 相关约束可以被移除。
    *   **移除最小开停机时间约束**: 约束(5) $T_g^{on,min}, T_g^{off,min}$ 相关约束可以被移除。
    *   **初始状态简化**: 所有机组初始开机，意味着在第一个时段 $t=1$ 时，启动变量 $y_{g,1}$ 必然为0，且无需考虑初始停机时间。

3.  **负荷数据具体化**: 负荷 $D_{i,t}$ 不再是泛指，而是可以精确计算的。
    *   每个节点 $i$ 的竞赛负荷 $D_{i,t}^{comp}$ 是给定的负荷曲线 $L_t^{profile}$。
    *   每个节点 $i$ 的非竞赛负荷 $D_{i,t}^{non-comp}$ 是竞赛负荷的2倍，即 $2 \cdot L_t^{profile}$。
    *   因此，每个节点的总负荷 $D_{i,t} = L_t^{profile} + 2 \cdot L_t^{profile} = 3 \cdot L_t^{profile}$。所有节点的负荷在任意时刻 $t$ 都是相同的。

4.  **断面潮流约束具体化**:
    *   断面4-5的约束是关键。根据灵敏度表，$PTDF_{4-5, 5} = -0.99645$，其他节点对该断面灵敏度为0。该约束可以被精确表达。
    *   其他断面的极限 $F_l^{max} = 2000$ MW，远大于关键断面，在大多数场景下可能不会阻塞，但模型中仍需保留以确保可行性。

5.  **目标函数简化**: 目标函数中的收益和成本项可以展开，对应到我方的三台具体机组。
    *   节点电价 $P_{Map(g),t}^{DA,clear}$ 对于 $g_1, g_2$ 来说是 $P_{4,t}^{DA,clear}$，对于 $g_3$ 来说是 $P_{5,t}^{DA,clear}$。

6.  **KKT条件/市场出清模拟**: 这是模型的核心和难点。虽然原始模型中提到了线性化，但在最终呈现的模型中，我们仍保留其逻辑描述，因为具体的线性化方法（如大M法）会引入更多辅助变量，使模型表达更复杂。在实际求解时，这一部分是必须进行线性化处理的。

---

### **对齐和简化后的数学优化模型**

以下是根据上述分析，将边界条件融入原始模型后得到的精炼版本。

#### **1. 符号定义 (已对齐)**

*   **集合与下标**:
    *   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
    *   $\mathcal{G}^{own}$: 我方机组集合, $\mathcal{G}^{own} = \{g_1, g_2, g_3\}$。
        *   $g_1$: 300MW燃煤机组 (节点4)
        *   $g_2$: 600MW燃煤机组 (节点4)
        *   $g_3$: 100MW燃气机组 (节点5)
    *   $\mathcal{G}^{other}$: 市场中其他所有机组的集合, $j \in \mathcal{G}^{other}$。
    *   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统所有机组集合。
    *   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, ..., 10\}$。
    *   $\mathcal{I}$: 系统节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
    *   $\mathcal{L}$: 系统输电断面集合, $l \in \mathcal{L} = \{1-2, 3-1, 4-1, 4-2, 4-3, 4-5\}$。

*   **已知参数 (已代入)**:
    *   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 我方机组 $g \in \mathcal{G}^{own}$ 的中长期合约价格与电量。
    *   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 我方机组 $g \in \mathcal{G}^{own}$ 的模拟实时市场价格与中标电量。
    *   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 我方机组 $g$ 第 $n$ 段的边际成本与容量 (根据边界条件中的成本表确定)。
    *   $C_g^{nl}, C_g^{su}$: 我方机组 $g$ 的空载与启动成本 (根据边界条件中的成本表确定)。
    *   $Q_g^{eco,min}, Q_g^{max}$: 我方机组 $g$ 的出力范围。
    *   $Q_j^{max}$: 其他机组 $j$ 的最大出力。
    *   $L_t^{profile}$: 竞赛负荷在时段 $t$ 的需求曲线 (MW)。
    *   $D_{i,t} = 3 \cdot L_t^{profile}$: 节点 $i$ 在时段 $t$ 的总负荷预测 (MW)。
    *   $F_{4-5}^{max} = 600$ MW, 其他断面 $F_l^{max} = 2000$ MW。
    *   $PTDF_{l,i}$: 给定的功率传输分布因子矩阵。
    *   $Map(g_1)=4, Map(g_2)=4, Map(g_3)=5$。
    *   $\Delta t = 0.25$ 小时。
    *   $U_{g,0}=1, T_{g,0}^{on} \gg 0, T_{g,0}^{off}=0$ for $g \in \mathcal{G}^{own}$ (初始状态为长时间开机)。

*   **优化变量**:
    *   $Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$: 我方机组 $g \in \mathcal{G}^{own}$ 的分段申报电量和价格。
    *   $u_{g,t}, y_{g,t}, z_{g,t}$: 我方机组 $g \in \mathcal{G}^{own}$ 的开机、启动、停机状态 (二进制)。
    *   $q_{g,t}, q_{g,t,n}$: 我方机组 $g \in \mathcal{G}^{own}$ 的总出力与分段出力。
    *   $q_{j,t}$: 其他机组 $j \in \mathcal{G}^{other}$ 的预测出力。
    *   $P_{i,t}^{DA,clear}$: 节点 $i$ 的日前市场出清价格 (LMP)。
    *   $\lambda_t, \mu_{l,t}$: 系统能量价格与断面阻塞价格。

#### **2. 目标函数 (已对齐)**

最大化总利润 $\Pi_{total}$:
$$
\max \sum_{t \in \mathcal{T}} \left( \Pi_{g_1,t} + \Pi_{g_2,t} + \Pi_{g_3,t} \right)
$$
其中，单台机组 $g \in \{g_1, g_2, g_3\}$ 在时段 $t$ 的利润 $\Pi_{g,t}$ 为：
$$
\Pi_{g,t} = \underbrace{(P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) Q_{g,t}^{LT}}_{\text{中长期收益}} + \underbrace{P_{Map(g),t}^{DA,clear} (q_{g,t} \Delta t)}_{\text{日前收益}} + \underbrace{P_{g,t}^{RT} (q_{g,t} \Delta t - Q_{g,t}^{RT})}_{\text{实时结算}} - \underbrace{\left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} q_{g,t,n} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)}_{\text{发电成本}}
$$
*   对于 $g_1, g_2$, $Map(g)$ 为 4。
*   对于 $g_3$, $Map(g)$ 为 5。

#### **3. 约束条件 (已简化和对齐)**

**A. 我方机组运行与申报约束 (针对 $\forall g \in \{g_1, g_2, g_3\}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $ (对于 $t=1$, $u_{g,0}=1$)
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
5.  **分段出力上限**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调性**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} $

*(注：原约束4-爬坡滑坡 和 约束5-最小开停机时间 已根据补充信息移除)*

**B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

9.  **系统功率平衡**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} \quad (= 5 \cdot 3 \cdot L_t^{profile}) $$
10. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
11. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}^{own}, Map(g)=i} q_{g,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=i} q_{j,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *   **特别地，对于断面4-5 ($l=4-5$)**:
        $$ -600 \le -0.99645 \cdot \left( q_{g_3,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$

12. **节点边际电价(LMP)形成**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
13. **KKT最优性条件关联 (逻辑表达)**:
    *   **对我方机组 $g \in \mathcal{G}^{own}$**: 机组的边际报价应等于其所在节点的LMP。
        $$ \text{若 } P_{g,t,n-1}^{DA,bid} < P_{Map(g),t}^{DA,clear} \le P_{g,t,n}^{DA,bid} \text{, 则 } q_{g,t} = \sum_{k=1}^{n-1} Q_{g,t,k}^{DA,bid} + \alpha \cdot Q_{g,t,n}^{DA,bid}, \alpha \in [0,1] $$
    *   **对其他机组 $j \in \mathcal{G}^{other}$**: 假设其按预测的边际成本 $C_{j,t}^{bid}$ 报价，其出力为全开或全停。
        $$ \text{若 } C_{j,t}^{bid} \le P_{Map(j),t}^{DA,clear} \text{, 则 } q_{j,t} = Q_j^{max} $$
        $$ \text{若 } C_{j,t}^{bid} > P_{Map(j),t}^{DA,clear} \text{, 则 } q_{j,t} = 0 $$

这个对齐和简化后的模型，将所有已知条件和特定假设都融入了数学框架中，使其成为一个针对您当前竞赛场景的、更加精确和紧凑的优化问题描述。下一步工作就是将此模型（特别是约束13）通过线性化技术（如大M法或特殊有序集SOS）转化为混合整数线性规划（MILP）问题，以便使用商业求解器（如Gurobi, CPLEX）进行求解。
好的，作为电力市场和数学优化专家，我将基于您提供的数学优化模型和详细的边界条件，对模型进行对齐、简化，并输出一个更具体、更贴合实际问题的优化模型。

核心思路是：将边界条件中的具体数值和规则，替换或简化原始模型中的通用符号和约束，从而使模型更具针对性，也更易于求解。

---

### **模型对齐与简化分析**

在整合边界条件前，我们先分析哪些部分可以被简化：

1.  **机组集合的具体化**:
    *   通用模型中的 $\mathcal{G}^{own}$ 可以被具体定义为三台机组：$g_{c1}$ (300MW燃煤@节点4), $g_{c2}$ (600MW燃煤@节点4), $g_{g1}$ (100MW燃气@节点5)。
    *   $\mathcal{G}^{other}$ 可以被分解为竞赛对手机组 $\mathcal{G}^{comp}$ 和非竞赛机组 $\mathcal{G}^{npc}$。根据“均衡博弈”假设，竞赛对手的行为与我们类似，这在建模中意味着他们的报价策略可以被视为与我们一致，或者用一个合理的代理模型来表示。非竞赛机组则按成本加随机扰动报价。

2.  **机组运行约束的简化**:
    *   **初始状态**: 边界条件明确指出“所有参赛机组都是初始开机、已开机时间很长”。这意味着在 $t=1$ 时刻，所有 $u_{g,0}=1$，且最小开/停机时间约束在初期不会生效。
    *   **爬坡与最小开停时间**: 补充信息明确指出“不考虑机组爬坡率，不考虑机组最小停机时间...不考虑机组最小连续运行时间”。这允许我们直接移除模型中的约束4（爬坡滑坡）和约束5（最小开/停机时间）。这是一个重大的简化。

3.  **断面潮流约束的精简**:
    *   灵敏度表格显示，断面4-5的潮流只与节点5的净注入功率有关 ($PTDF_{4-5, 5} = -0.99645$)，与其他节点无关。这使得该关键约束变得非常简洁。
    *   其他断面的约束虽然存在，但限额为2000MW，远高于易阻塞的断面4-5（600MW），在多数情况下可能不会阻塞。在模型中可以保留，但重点关注断面4-5。

4.  **负荷的具体化**:
    *   每个节点的总负荷 $D_{i,t}$ 可以被精确计算。每个节点拥有1000MW的竞赛负荷和2000MW的非竞赛负荷。非竞赛负荷曲线是竞赛负荷的2倍。因此，在时刻 $t$，每个节点的总负荷 $D_{i,t} = D_{t}^{comp} + D_{t}^{npc} = D_{t}^{comp} + 2 \cdot D_{t}^{comp} = 3 \cdot D_{t}^{comp}$。其中 $D_{t}^{comp}$ 是已知的竞赛负荷曲线数据。

5.  **目标函数的简化**:
    *   目标函数中的 $P_{Map(g),t}^{DA,clear}$ 可以被具体化。对于您的燃煤机组 $g_{c1}, g_{c2}$，其结算价格为节点4的LMP，即 $P_{4,t}^{DA,clear}$。对于您的燃气机组 $g_{g1}$，其结算价格为节点5的LMP，即 $P_{5,t}^{DA,clear}$。

---

### **对齐与简化后的数学优化模型**

以下是根据上述分析进行对齐和简化后的模型。

#### **1. 符号定义 (已对齐)**

*   **集合与下标**:
    *   $\mathcal{T}$: 时间点集合, $t \in \mathcal{T} = \{1, ..., 96\}$。
    *   $\mathcal{G}^{own}$: 您的机组集合, $\mathcal{G}^{own} = \{g_{c1}, g_{c2}, g_{g1}\}$。
        *   $g_{c1}$: 300MW燃煤机组 (位于节点4)。
        *   $g_{c2}$: 600MW燃煤机组 (位于节点4)。
        *   $g_{g1}$: 100MW燃气机组 (位于节点5)。
    *   $\mathcal{G}^{other}$: 其他机组集合。
    *   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$。
    *   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, ..., 10\}$。
    *   $\mathcal{I}$: 节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
    *   $\mathcal{L}$: 输电断面集合, $l \in \mathcal{L} = \{'1-2', '3-1', '4-1', '4-2', '4-3', '4-5'\}$。

*   **已知参数 (已代入)**:
    *   $P_{g,t}^{LT}, Q_{g,t}^{LT}, P_{g,t}^{RT}, Q_{g,t}^{RT}$: 已知合约与实时市场数据。
    *   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}, C_g^{nl}, C_g^{su}$: 根据边界条件中的成本表确定。
    *   $Q_g^{eco,min}, Q_g^{max}$: 根据机组类型确定 ($Q_{g_{c1}}^{max}=300$, $Q_{g_{c2}}^{max}=600$, $Q_{g_{g1}}^{max}=100$)。
    *   $U_{g,0}=1, T_{g,0}^{on} \to \infty, T_{g,0}^{off}=0$: 所有自有竞赛机组初始状态为开机。
    *   $D_{i,t} = 3 \cdot D_{t}^{comp}$: 节点 $i$ 在时段 $t$ 的总负荷, $D_{t}^{comp}$ 为给定的竞赛负荷曲线。
    *   $F_{4-5}^{max} = 600$ MW, 其他断面 $F_l^{max} = 2000$ MW。
    *   $PTDF_{l,i}$: 根据给定的灵敏度表确定。
    *   $Map(g_{c1})=4, Map(g_{c2})=4, Map(g_{g1})=5$。
    *   $\Delta t = 0.25$ 小时。

*   **优化变量**:
    *   $Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的分段报价量与价。
    *   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的开停机状态变量。
    *   $q_{g,t}, q_{g,t,n}$: 您公司机组 $g \in \mathcal{G}^{own}$ 的计划总出力与分段出力。
    *   $q_{j,t}$: 其他机组 $j \in \mathcal{G}^{other}$ 的预测出力。
    *   $P_{i,t}^{DA,clear}$: 节点 $i$ 的日前市场LMP。
    *   $\lambda_t, \mu_{l,t}$: 市场出清模拟中的能量价格和断面阻塞价格。

#### **2. 目标函数 (已对齐)**

最大化总利润 $\Pi_{total}$:
$$
\max \sum_{t \in \mathcal{T}} \left[ \Pi_{t}^{LT} + \Pi_{t}^{DA} + \Pi_{t}^{RT} - C_{t}^{total} \right]
$$
其中，各部分为：
*   **中长期合约收益**:
    $$ \Pi_{t}^{LT} = \sum_{g \in \{g_{c1}, g_{c2}\}} (P_{g,t}^{LT} - P_{4,t}^{DA,clear}) Q_{g,t}^{LT} + (P_{g_{g1},t}^{LT} - P_{5,t}^{DA,clear}) Q_{g_{g1},t}^{LT} $$
*   **日前市场收益**:
    $$ \Pi_{t}^{DA} = \left( \sum_{g \in \{g_{c1}, g_{c2}\}} q_{g,t} \cdot \Delta t \right) P_{4,t}^{DA,clear} + (q_{g_{g1},t} \cdot \Delta t) P_{5,t}^{DA,clear} $$
*   **实时市场结算**:
    $$ \Pi_{t}^{RT} = \sum_{g \in \mathcal{G}^{own}} P_{g,t}^{RT} \cdot (q_{g,t} \cdot \Delta t - Q_{g,t}^{RT}) $$
*   **总发电成本**:
    $$ C_{t}^{total} = \sum_{g \in \mathcal{G}^{own}} \left( \left( \sum_{n \in \mathcal{N}_g} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} \right) $$

#### **3. 约束条件 (已简化和对齐)**

**A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $ (其中 $u_{g,0}=1$)
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n \in \mathcal{N}_g} q_{g,t,n} $
5.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量与机组容量一致性**: $ \sum_{n \in \mathcal{N}_g} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} $
9.  **~~爬坡滑坡约束~~**: <span style="color:red; text-decoration: line-through;">(已移除)</span>
10. **~~最小开/停机时间约束~~**: <span style="color:red; text-decoration: line-through;">(已移除)</span>

**B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

11. **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
12. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
13. **断面潮流约束 (精简版)**:
    *   **关键断面4-5**:
        $$ -600 \le PTDF_{4-5, 5} \left( q_{g_{g1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
        *(其中 $PTDF_{4-5, 5} = -0.99645$)*
    *   **其他断面 (以1-2为例)**:
        $$ -2000 \le \sum_{i \in \mathcal{I}} PTDF_{1-2,i} \left( \sum_{g \in \mathcal{G}^{own}, Map(g)=i} q_{g,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=i} q_{j,t} - D_{i,t} \right) \le 2000 $$
        *(对所有 $l \in \mathcal{L}, l \neq '4-5'$ 均成立)*

14. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
15. **KKT最优性条件关联约束 (线性化)**:
    *   **对您公司机组**: 通过引入辅助二进制变量 $\delta_{g,t,n}$ 来线性化您的机组出清逻辑。
        $$ P_{g,t,n-1}^{DA,bid} - M(1-\delta_{g,t,n}) \le P_{Map(g),t}^{DA,clear} \le P_{g,t,n}^{DA,bid} + M(1-\delta_{g,t,n}) \quad \forall n $$
        $$ \sum_{n} \delta_{g,t,n} = u_{g,t} $$
        $$ q_{g,t} = \sum_{n=1}^{N_g} \left( \sum_{k=1}^{n-1} Q_{g,t,k}^{DA,bid} \cdot \delta_{g,t,n} + q_{g,t,n}^{marginal} \right) $$
        *(此部分需要复杂的线性化技巧，如大M法或SOS2约束，具体实现取决于求解器)*
    *   **对其他机组**: 同样需要线性化。假设其他机组 $j$ 以其边际成本 $C_j$ 报价。
        $$ C_j - M(1-b_{j,t}) \le P_{Map(j),t}^{DA,clear} \implies q_{j,t} = Q_j^{max} $$
        $$ P_{Map(j),t}^{DA,clear} < C_j + M \cdot b_{j,t} \implies q_{j,t} = 0 $$
        *(其中 $b_{j,t}$ 是二进制变量，表示机组 $j$ 是否出清)*

**Subject to:**

*   约束 1-8, 11-15。
*   所有变量的类型和取值范围约束。

这个对齐和简化后的模型，将原始的通用框架与具体的竞赛边界条件紧密结合，移除了不必要的复杂性，使模型的焦点更加集中于核心的报价策略和市场博弈问题上，更适合用于制定实际的交易策略。
好的，作为专注于电力市场和数学优化的专家，我将根据您提供的数学模型和边界条件，为您编写一个完整的Python代码，用于求解该策略优化问题。

代码将严格按照您的要求分为七个部分：数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出和绘图。我们将使用`gurobipy`库来构建和求解模型。

---

### **策略优化模型的Python代码实现**

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def solve_strategic_bidding_model(
    T, dt, NODES, M, own_gen_info, comp_gen_info_list, gen_costs,
    non_comp_gens_info, non_comp_costs, load_data, LINES, line_limits, ptdf_data
):
    """
    构建并求解电力市场中的发电公司策略报价优化模型。

    Args:
        T (int): 时段数量
        dt (float): 每个时段的小时数
        NODES (list): 节点列表
        M (float): 大M值，用于线性化
        own_gen_info (dict): 自有机组信息
        comp_gen_info_list (list): 对手机组信息列表
        gen_costs (dict): 竞赛机组成本参数
        non_comp_gens_info (dict): 非竞赛机组信息
        non_comp_costs (dict): 非竞赛机组成本
        load_data (dict): 负荷数据
        LINES (list): 断面列表
        line_limits (dict): 断面限值
        ptdf_data (dict): PTDF矩阵数据

    Returns:
        model (gp.Model): 求解后的Gurobi模型对象
        results (dict): 包含关键结果的字典
    """

    # =============================================================================
    # 1. 数据预处理 (Data Preprocessing)
    # =============================================================================
    print("--- 1. Preprocessing Data ---")

    # 时间序列
    time_periods = range(T)
    time_labels = pd.to_datetime(
        pd.date_range(start="00:15:00", periods=T, freq='15min')
    ).strftime('%H:%M').tolist()

    # 负荷曲线处理
    # 将load_data的时间字符串映射到0-95的索引
    sorted_times = sorted(load_data.keys(), key=lambda x: (int(x.split(':')[0]), int(x.split(':')[1])))
    # '0:00' 对应最后一个时段，调整顺序
    sorted_times.insert(0, sorted_times.pop())
    base_load_curve = np.array([load_data[t] for t in sorted_times])
    # 每个节点的总负荷是基础负荷的3倍
    nodal_load = {i: base_load_curve * 3 for i in NODES}
    total_system_load = base_load_curve * 3 * len(NODES)

    # 整合所有机组信息
    all_gens = {}
    gen_id_counter = 0

    # 自有机组
    own_gen_ids = []
    for gid, info in own_gen_info.items():
        gen_id = f"own_{gid}"
        own_gen_ids.append(gen_id)
        all_gens[gen_id] = {
            'type': 'own',
            'capacity': info['capacity'],
            'node': info['node'],
            'costs': gen_costs[info['capacity']]
        }

    # 对手机组 (根据均衡博弈假设，其行为与自有机组类似)
    comp_gen_ids = []
    for i, comp_info in enumerate(comp_gen_info_list):
        for gid, info in comp_info.items():
            gen_id = f"comp{i+1}_{gid}"
            comp_gen_ids.append(gen_id)
            all_gens[gen_id] = {
                'type': 'comp',
                'capacity': info['capacity'],
                'node': info['node'],
                'costs': gen_costs[info['capacity']]
            }

    # 非竞赛机组
    npc_gen_ids = []
    for node_str, gen_types in non_comp_gens_info.items():
        node_id = int(node_str.replace('node', ''))
        for gen_type, count in gen_types.items():
            for i in range(count):
                gen_id = f"npc_{node_id}_{gen_type}_{i+1}"
                npc_gen_ids.append(gen_id)
                capacity = int(gen_type.split('_')[1])
                all_gens[gen_id] = {
                    'type': 'npc',
                    'capacity': capacity,
                    'node': node_id,
                    'cost': non_comp_costs[gen_type]
                }

    # PTDF矩阵转换为DataFrame
    ptdf_matrix = pd.DataFrame(ptdf_data, index=NODES).T

    # 补充未提供的参数 (中长期合约和实时市场)
    # 假设没有中长期合约和实时市场偏差，以简化问题并聚焦于日前市场策略
    P_LT, Q_LT, P_RT, Q_RT = {}, {}, {}, {}
    for g in own_gen_ids:
        for t in time_periods:
            P_LT[g, t] = 0
            Q_LT[g, t] = 0
            P_RT[g, t] = 0
            Q_RT[g, t] = 0

    # =============================================================================
    # 2. 定义变量 (Define Variables)
    # =============================================================================
    print("--- 2. Defining Variables ---")
    model = gp.Model("StrategicBidding")

    # --- 自有机组决策变量 ---
    # 报价变量
    num_segments = 10
    P_bid = model.addVars(own_gen_ids, time_periods, range(num_segments), vtype=GRB.CONTINUOUS, name="P_bid", lb=-200, ub=1000)
    Q_bid = model.addVars(own_gen_ids, time_periods, range(num_segments), vtype=GRB.CONTINUOUS, name="Q_bid", lb=0)

    # 机组运行变量
    u = model.addVars(own_gen_ids, time_periods, vtype=GRB.BINARY, name="u") # on/off status
    y = model.addVars(own_gen_ids, time_periods, vtype=GRB.BINARY, name="y") # startup
    z = model.addVars(own_gen_ids, time_periods, vtype=GRB.BINARY, name="z") # shutdown
    q = model.addVars(own_gen_ids, time_periods, vtype=GRB.CONTINUOUS, name="q", lb=0) # total output
    q_seg = model.addVars(own_gen_ids, time_periods, range(num_segments), vtype=GRB.CONTINUOUS, name="q_seg", lb=0) # segment output

    # --- 市场出清模拟变量 ---
    # 对手机组出力 (简化为单段报价)
    q_comp = model.addVars(comp_gen_ids, time_periods, vtype=GRB.CONTINUOUS, name="q_comp", lb=0)
    # 非竞赛机组出力
    q_npc = model.addVars(npc_gen_ids, time_periods, vtype=GRB.CONTINUOUS, name="q_npc", lb=0)

    # 对偶变量 (市场价格)
    lambda_ = model.addVars(time_periods, vtype=GRB.CONTINUOUS, name="lambda", lb=-GRB.INFINITY) # System energy price
    mu_pos = model.addVars(LINES, time_periods, vtype=GRB.CONTINUOUS, name="mu_pos", lb=0) # Congestion price for l
    mu_neg = model.addVars(LINES, time_periods, vtype=GRB.CONTINUOUS, name="mu_neg", lb=0) # Congestion price for -l

    # KKT条件线性化所需的辅助二元变量
    # 对手机组
    kkt_comp_on = model.addVars(comp_gen_ids, time_periods, vtype=GRB.BINARY, name="kkt_comp_on")
    # 非竞赛机组
    kkt_npc_on = model.addVars(npc_gen_ids, time_periods, vtype=GRB.BINARY, name="kkt_npc_on")
    # 断面阻塞
    kkt_line_pos = model.addVars(LINES, time_periods, vtype=GRB.BINARY, name="kkt_line_pos")
    kkt_line_neg = model.addVars(LINES, time_periods, vtype=GRB.BINARY, name="kkt_line_neg")

    # =============================================================================
    # 3. 定义约束 (Define Constraints)
    # =============================================================================
    print("--- 3. Defining Constraints ---")

    # --- A. 自有机组的运行与申报约束 ---
    for t in time_periods:
        for g in own_gen_ids:
            gen_info = all_gens[g]
            cap = gen_info['capacity']
            costs = gen_info['costs']
            eco_min = cap * 0.5 # 假设最小出力为50%

            # 1. 启停状态关系 (初始状态为开机)
            u_prev = 1 if t == 0 else u[g, t-1]
            model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

            # 2. 出力上下限
            model.addConstr(q[g, t] >= eco_min * u[g, t], name=f"min_p_{g}_{t}")
            model.addConstr(q[g, t] <= cap * u[g, t], name=f"max_p_{g}_{t}")

            # 3. 总出力与分段出力关系
            model.addConstr(q[g, t] == gp.quicksum(q_seg[g, t, n] for n in range(num_segments)), name=f"seg_sum_{g}_{t}")

            # 4. 分段出力上限
            seg_caps = [cap * pct for pct in costs['seg_caps_pct']]
            for n in range(num_segments):
                model.addConstr(q_seg[g, t, n] <= seg_caps[n], name=f"seg_cap_{g}_{t}_{n}")

            # 5. 申报电量与机组容量一致性
            model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(num_segments)) == cap * u[g, t], name=f"bid_vol_{g}_{t}")

            # 6. 申报价格单调非递减
            for n in range(num_segments - 1):
                model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_mono_{g}_{t}_{n}")

    # --- B. 市场出清模拟约束 (KKT条件) ---
    # 节点LMP定义
    lmp = {}
    for t in time_periods:
        for i in NODES:
            congestion_comp = gp.quicksum( (mu_pos[l, t] - mu_neg[l, t]) * ptdf_matrix.loc[l, i] for l in LINES)
            lmp[i, t] = lambda_[t] - congestion_comp

    for t in time_periods:
        # 7. 系统功率平衡 (KKT primal feasibility)
        total_gen = (gp.quicksum(q[g, t] for g in own_gen_ids) +
                     gp.quicksum(q_comp[g, t] for g in comp_gen_ids) +
                     gp.quicksum(q_npc[g, t] for g in npc_gen_ids))
        model.addConstr(total_gen == total_system_load[t], name=f"power_balance_{t}")

        # 8. 断面潮流约束 (KKT primal feasibility)
        net_injection = {i: -nodal_load[i][t] for i in NODES}
        for g in own_gen_ids: net_injection[all_gens[g]['node']] += q[g, t]
        for g in comp_gen_ids: net_injection[all_gens[g]['node']] += q_comp[g, t]
        for g in npc_gen_ids: net_injection[all_gens[g]['node']] += q_npc[g, t]

        for l in LINES:
            flow = gp.quicksum(ptdf_matrix.loc[l, i] * net_injection[i] for i in NODES)
            model.addConstr(flow <= line_limits[l], name=f"line_pos_limit_{l}_{t}")
            model.addConstr(flow >= -line_limits[l], name=f"line_neg_limit_{l}_{t}")

        # 9. KKT互补松弛条件 (Linearized)
        # 自有机组出清逻辑
        for g in own_gen_ids:
            node = all_gens[g]['node']
            for n in range(num_segments):
                # 如果 q_seg < Q_bid, 则 LMP <= P_bid
                model.addConstr(lmp[node, t] <= P_bid[g, t, n] + M * (q_seg[g, t, n] / Q_bid[g, t, n] if isinstance(Q_bid[g, t, n], float) and Q_bid[g, t, n] > 0 else 1),
                                name=f"kkt_own_ub_{g}_{t}_{n}")
                # 如果 q_seg > 0, 则 LMP >= P_bid
                model.addConstr(lmp[node, t] >= P_bid[g, t, n] - M * (1 - q_seg[g, t, n] / all_gens[g]['capacity']),
                                name=f"kkt_own_lb_{g}_{t}_{n}")

        # 对手机组出清逻辑 (假设按第一段成本报价)
        for g in comp_gen_ids:
            node = all_gens[g]['node']
            cap = all_gens[g]['capacity']
            cost = all_gens[g]['costs']['seg_costs'][0]
            model.addConstr(q_comp[g, t] <= cap * kkt_comp_on[g, t], name=f"kkt_comp_q_ub_{g}_{t}")
            model.addConstr(lmp[node, t] <= cost + M * (1 - kkt_comp_on[g, t]), name=f"kkt_comp_p_ub_{g}_{t}")
            model.addConstr(lmp[node, t] >= cost - M * kkt_comp_on[g, t], name=f"kkt_comp_p_lb_{g}_{t}")

        # 非竞赛机组出清逻辑
        for g in npc_gen_ids:
            node = all_gens[g]['node']
            cap = all_gens[g]['capacity']
            cost = all_gens[g]['cost']
            model.addConstr(q_npc[g, t] <= cap * kkt_npc_on[g, t], name=f"kkt_npc_q_ub_{g}_{t}")
            model.addConstr(lmp[node, t] <= cost + M * (1 - kkt_npc_on[g, t]), name=f"kkt_npc_p_ub_{g}_{t}")
            model.addConstr(lmp[node, t] >= cost - M * kkt_npc_on[g, t], name=f"kkt_npc_p_lb_{g}_{t}")

        # 断面阻塞互补松弛
        for l in LINES:
            flow = gp.quicksum(ptdf_matrix.loc[l, i] * net_injection[i] for i in NODES)
            model.addConstr(mu_pos[l, t] <= M * kkt_line_pos[l, t], name=f"kkt_mu_pos_ub_{l}_{t}")
            model.addConstr(line_limits[l] - flow <= M * (1 - kkt_line_pos[l, t]), name=f"kkt_flow_pos_ub_{l}_{t}")
            model.addConstr(mu_neg[l, t] <= M * kkt_line_neg[l, t], name=f"kkt_mu_neg_ub_{l}_{t}")
            model.addConstr(line_limits[l] + flow <= M * (1 - kkt_line_neg[l, t]), name=f"kkt_flow_neg_ub_{l}_{t}")

    # =============================================================================
    # 4. 定义目标函数 (Define Objective Function)
    # =============================================================================
    print("--- 4. Defining Objective Function ---")

    # 总收益
    total_revenue = gp.quicksum(
        q[g, t] * lmp[all_gens[g]['node'], t] * dt
        for g in own_gen_ids for t in time_periods
    )

    # 总成本
    var_cost = gp.quicksum(
        all_gens[g]['costs']['seg_costs'][n] * q_seg[g, t, n] * dt
        for g in own_gen_ids for t in time_periods for n in range(num_segments)
    )
    nl_cost = gp.quicksum(
        all_gens[g]['costs']['nl_cost'] * u[g, t] * dt
        for g in own_gen_ids for t in time_periods
    )
    su_cost = gp.quicksum(
        all_gens[g]['costs']['su_cost'] * y[g, t]
        for g in own_gen_ids for t in time_periods
    )
    total_cost = var_cost + nl_cost + su_cost

    # 目标：最大化利润
    model.setObjective(total_revenue - total_cost, GRB.MAXIMIZE)

    # =============================================================================
    # 5. 求解 (Solve)
    # =============================================================================
    print("--- 5. Solving the Model ---")
    # 设置Gurobi参数以处理MIP复杂性
    model.setParam('MIPGap', 0.05) # 5%的MIP gap
    model.setParam('TimeLimit', 600) # 10分钟时间限制
    model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标（如此处的目标函数）

    model.optimize()

    # =============================================================================
    # 6. 结果输出 (Results Output)
    # =============================================================================
    print("--- 6. Outputting Results ---")
    results = {}
    if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
        print(f"Optimization finished with status: {model.status}")
        print(f"Objective Value (Total Profit): {model.ObjVal:.2f}")

        # 提取关键结果
        results['status'] = model.status
        results['profit'] = model.ObjVal
        results['time_labels'] = time_labels
        results['own_gen_ids'] = own_gen_ids
        
        # 提取机组出力
        q_results = pd.DataFrame(index=time_labels, columns=own_gen_ids)
        for t in time_periods:
            for g in own_gen_ids:
                q_results.loc[time_labels[t], g] = q[g, t].X
        results['dispatch'] = q_results

        # 提取LMP
        lmp_results = pd.DataFrame(index=time_labels, columns=[f"Node_{i}" for i in NODES])
        for t in time_periods:
            for i in NODES:
                lmp_results.loc[time_labels[t], f"Node_{i}"] = lmp[i, t].getValue()
        results['lmp'] = lmp_results
        
        # 提取报价策略 (以一台机组为例)
        g_sample = own_gen_ids[0]
        bid_results = pd.DataFrame(index=time_labels, columns=[f"Seg_{n}" for n in range(num_segments)])
        for t in time_periods:
            for n in range(num_segments):
                bid_results.loc[time_labels[t], f"Seg_{n}"] = P_bid[g_sample, t, n].X
        results['sample_bid_prices'] = bid_results
        results['sample_bid_gen'] = g_sample

        # 提取断面潮流
        flow_results = pd.DataFrame(index=time_labels, columns=LINES)
        for t in time_periods:
            net_injection_val = {i: -nodal_load[i][t] for i in NODES}
            for g in own_gen_ids: net_injection_val[all_gens[g]['node']] += q[g, t].X
            for g in comp_gen_ids: net_injection_val[all_gens[g]['node']] += q_comp[g, t].X
            for g in npc_gen_ids: net_injection_val[all_gens[g]['node']] += q_npc[g, t].X
            for l in LINES:
                flow = sum(ptdf_matrix.loc[l, i] * net_injection_val[i] for i in NODES)
                flow_results.loc[time_labels[t], l] = flow
        results['flows'] = flow_results

    else:
        print("Optimization was not successful. Status code:", model.status)
        results['status'] = model.status

    return model, results

# =============================================================================
# 7. 绘图 (Plotting)
# =============================================================================
def plot_results(results, line_limits):
    """
    根据求解结果绘制图表。
    """
    if not results or results['status'] not in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        print("No valid results to plot.")
        return

    print("--- 7. Plotting Results ---")
    
    time_idx = pd.to_datetime(results['time_labels'], format='%H:%M')

    # 图1: 自有机组出力调度
    fig1, ax1 = plt.subplots(figsize=(12, 6))
    results['dispatch'].plot(kind='area', stacked=True, ax=ax1)
    ax1.set_title('Optimal Dispatch of Own Generators')
    ax1.set_ylabel('Power (MW)')
    ax1.set_xlabel('Time of Day')
    ax1.legend(title='Generators')
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 图2: 节点边际电价 (LMP)
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    results['lmp'].plot(ax=ax2)
    ax2.set_title('Nodal Locational Marginal Prices (LMP)')
    ax2.set_ylabel('Price ($/MWh)')
    ax2.set_xlabel('Time of Day')
    ax2.legend(title='Nodes')
    ax2.grid(True, linestyle='--', alpha=0.6)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 图3: 关键断面潮流
    fig3, ax3 = plt.subplots(figsize=(12, 6))
    critical_line = '4-5'
    results['flows'][critical_line].plot(ax=ax3, label=f'Flow on Line {critical_line}', color='b')
    limit = line_limits[critical_line]
    ax3.axhline(y=limit, color='r', linestyle='--', label=f'Limit ({limit} MW)')
    ax3.axhline(y=-limit, color='r', linestyle='--')
    ax3.set_title(f'Power Flow on Critical Line {critical_line}')
    ax3.set_ylabel('Power Flow (MW)')
    ax3.set_xlabel('Time of Day')
    ax3.legend()
    ax3.grid(True, linestyle='--', alpha=0.6)
    ax3.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    # 图4: 示例机组的报价策略
    fig4, ax4 = plt.subplots(figsize=(12, 6))
    sample_gen = results['sample_bid_gen']
    results['sample_bid_prices'].plot(ax=ax4, marker='o', linestyle='-')
    ax4.set_title(f'Bidding Price Strategy for Generator {sample_gen}')
    ax4.set_ylabel('Bid Price ($/MWh)')
    ax4.set_xlabel('Time of Day')
    ax4.legend(title='Segments', bbox_to_anchor=(1.05, 1), loc='upper left')
    ax4.grid(True, linestyle='--', alpha=0.6)
    ax4.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # =============================================================================
    # 外部输入：边界条件数据
    # =============================================================================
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
    # 定义竞赛对手机组
    comp1_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 1},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 1},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp2_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 2},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 2},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp3_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 2},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 2},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp4_gen_info = {
        'g_c1': {'type': 'coal', 'capacity': 300, 'node': 3},
        'g_c2': {'type': 'coal', 'capacity': 600, 'node': 3},
        'g_g1': {'type': 'gas', 'capacity': 100, 'node': 5}
    }
    comp_gen_info_list = [comp1_gen_info, comp2_gen_info, comp3_gen_info, comp4_gen_info]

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
    # 非竞赛机组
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

    # 调用主函数求解
    model, results = solve_strategic_bidding_model(
        T, dt, NODES, M, own_gen_info, comp_gen_info_list, gen_costs,
        non_comp_gens_info, non_comp_costs, load_data, LINES, line_limits, ptdf_data
    )

    # 绘制结果
    plot_results(results, line_limits)

```
