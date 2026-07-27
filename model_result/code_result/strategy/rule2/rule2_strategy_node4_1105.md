好的，作为电力市场和数学优化专家，我将基于您提供的数学模型和详细的边界条件数据，进行对齐、简化，并输出一个更具体、更贴合实际问题的数学优化模型。

核心简化思路如下：
1.  **具体化集合与参数**：将泛化的集合（如$\mathcal{G}^{own}$）和参数（如$F_l^{max}$）替换为边界条件中给出的具体数值和名称。
2.  **移除不适用约束**：根据`<补充信息>`，移除模型中关于爬坡、最小开/停机时间等被忽略的约束。
3.  **明确化模型范围**：明确指出“您”的机组是位于节点4的2台燃煤机组和节点5的1台燃气机组。
4.  **整合数据**：将机组成本、负荷数据、断面参数等直接整合到模型描述中，使其成为一个可以直接求解的、参数化的模型。

以下是对齐和简化后的数学优化模型：

***

### **优化模型：面向特定电力市场的机组报价与运行策略**

该模型旨在为您（拥有节点4的两台燃煤机组和节点5的一台燃气机组的参与者）制定最优的日前市场报价和运行策略，以最大化总利润。模型内嵌了对市场出清过程的模拟，特别是对关键断面4-5阻塞的考量。

---

### **1. 符号定义 (已对齐和简化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$ (代表00:15至24:00的96个15分钟时段)。
*   $\mathcal{G}^{own}$: 您拥有的机组集合, $g \in \mathcal{G}^{own} = \{G_{C1}, G_{C2}, G_{G1}\}$。
    *   $G_{C1}$: 位于节点4的300MW燃煤机组。
    *   $G_{C2}$: 位于节点4的600MW燃煤机组。
    *   $G_{G1}$: 位于节点5的100MW燃气机组。
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合, $j \in \mathcal{G}^{other}$。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统中所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{'1-2', '1-3', '1-4', '2-4', '3-4', '4-5'\}$。

#### **已知参数 (输入数据)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 第 $n$ 段的边际成本与容量上限 (根据边界条件中的成本表确定)。
*   $C_g^{nl}, C_g^{su}$: 您公司机组 $g$ 的空载成本与启动成本 (根据边界条件中的成本表确定)。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的经济出力下限与最大技术出力。
    *   $Q_{G_{C1}}^{max}=300$ MW, $Q_{G_{C2}}^{max}=600$ MW, $Q_{G_{G1}}^{max}=100$ MW。
*   $U_{g,0}=1, T_{g,0}^{on} \gg 0, T_{g,0}^{off}=0$: 所有机组的初始状态均为长时间开机。
*   $C_{j,t}^{bid}$: 其他机组 $j$ 在时段 $t$ 的预测边际报价。
*   $Q_j^{max}$: 其他机组 $j$ 的最大出力。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。$D_{i,t} = D_t^{comp} + 2 \cdot D_t^{comp}$，其中 $D_t^{comp}$ 是给定的竞赛负荷曲线。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限。$F_{4-5}^{max} = 600$ MW, 其他断面为 $1000$ MW。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子 (根据灵敏度表确定)。
*   $Map(g)$: 机组 $g$ 所在的节点编号。$Map(G_{C1})=4, Map(G_{C2})=4, Map(G_{G1})=5$。
*   $\Delta t = 0.25$ 小时。

#### **优化变量 (决策变量)**

*   $Q_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量 (MW)。
*   $P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的价格 (元/MWh)。
*   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机、启动、停机状态 (二进制)。
*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。

#### **中间变量 (辅助表达)**

*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP) (元/MWh)。
*   $Q_{g,t}^{DA,clear}$: 您公司机组 $g$ 在时段 $t$ 的日前市场出清电量 (MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (元/MWh)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (元/MWh)。

---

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

*(注：根据补充信息，爬坡滑坡、最小开停机时间约束已被移除)*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

9.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
10. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
11. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}^{own}, Map(g)=i} q_{g,t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=i} q_{j,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于断面4-5 ($l='4-5'$)：*
    $$ -600 \le -0.99645 \cdot \left( q_{G_{G1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
12. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
13. **KKT最优性条件关联约束 (需线性化)**:
    *   **对您公司机组**: 您的中标量由您的报价和您所在节点的LMP决定。
        $$ \text{if } P_{g,t,n-1}^{DA,bid} < P_{Map(g),t}^{DA,clear} \le P_{g,t,n}^{DA,bid} \text{, then } q_{g,t} = \sum_{k=1}^{n-1} Q_{g,t,k}^{DA,bid} + \alpha \cdot Q_{g,t,n}^{DA,bid} $$
    *   **对其他机组**: 其他机组的出力由其预测报价和其所在节点的LMP决定。
        $$ \text{if } C_{j,t}^{bid} \le P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
        $$ \text{if } C_{j,t}^{bid} > P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = 0 \quad \forall j \in \mathcal{G}^{other} $$

---

### **3. 目标函数**

最大化公司总利润 $\Pi_{total}$，其由日前市场收益、中长期和实时市场的金融结算收益，减去总发电成本构成。

$$
\max_{
\substack{
Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}, \\
u_{g,t}, y_{g,t}, z_{g,t}, q_{g,t}
}
}
\Pi_{total} = \Pi_{DA} + \Pi_{LT} + \Pi_{RT} - C_{total}
$$

其中：

1.  **日前全量结算收益 ($\Pi_{DA}$)**:
    $$ \Pi_{DA} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} P_{Map(g),t}^{DA,clear} \cdot (q_{g,t} \cdot \Delta t) $$

2.  **中长期合约差价结算收益 ($\Pi_{LT}$)**:
    $$ \Pi_{LT} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) \cdot Q_{g,t}^{LT} $$

3.  **实时差量结算 ($\Pi_{RT}$)**:
    $$ \Pi_{RT} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} P_{g,t}^{RT} \cdot ( (q_{g,t} \cdot \Delta t) - Q_{g,t}^{RT}) $$

4.  **总发电成本 ($C_{total}$)**:
    $$ C_{total} = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} \right) $$

**最终目标函数合并形式**:
$$
\max \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}^{own}} \left[
(P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) Q_{g,t}^{LT} + P_{Map(g),t}^{DA,clear} (q_{g,t} \Delta t) + P_{g,t}^{RT} (q_{g,t} \Delta t - Q_{g,t}^{RT})
- \left( \left( \sum_{n=1}^{10} C_{g,n}^{seg} q_{g,t,n} \right) \Delta t + C_g^{nl} u_{g,t} \Delta t + C_g^{su} y_{g,t} \right)
\right]
$$

**Subject to:** 约束 1-13 (其中约束13需进行线性化处理)。
好的，作为电力市场和数学优化专家，我将基于您提供的详细数学模型和边界条件，编写完整的Python代码来求解这个问题。

该问题的核心是一个**双层优化问题**：
1.  **上层问题**：作为市场参与者，最大化自身的利润。决策变量是机组的报价曲线（价格$P_{g,t,n}^{DA,bid}$和容量$Q_{g,t,n}^{DA,bid}$）以及启停计划（$u_{g,t}$）。
2.  **下层问题**：市场出清，即在给定所有机组报价的情况下，最小化系统总购电成本（或最大化社会福利），从而确定市场出清价格（LMP）和所有机组的中标电量。

直接求解双层优化问题非常困难。模型中已经指明，通过将下层市场出清问题的**KKT（Karush-Kuhn-Tucker）条件**作为上层问题的约束，可以将其转化为一个单层的**MPEC（Mathematical Program with Equilibrium Constraints）**问题。进一步，通过使用**强对偶定理**和**大M法**等线性化技巧，可以将MPEC问题转化为一个标准的**混合整数线性规划（MILP）**问题，然后使用Gurobi求解器进行求解。

以下是详细的Python代码实现，包含了数据处理、模型构建和结果解析的全过程。

### 1. 环境准备

首先，请确保您已经安装了 `gurobipy` 和 `pandas`。

```bash
pip install gurobipy pandas
```

### 2. Python求解代码

代码将按照以下步骤组织：
1.  **导入库**：导入`gurobipy`, `pandas`, `numpy`。
2.  **数据定义与预处理**：将边界条件中的所有信息转化为Python数据结构。
3.  **模型构建**：
    *   创建Gurobi模型。
    *   定义所有参数和集合。
    *   定义决策变量（您的报价、启停等）和辅助变量（市场出清结果）。
    *   构建上层约束（您机组的物理约束和报价逻辑）。
    *   构建下层市场出清的KKT条件约束（系统平衡、断面约束、互补松弛条件等），并进行线性化。
    *   设置目标函数（您的总利润）。
4.  **模型求解与结果展示**：调用Gurobi求解，并打印关键的决策结果。

```python
import gurobipy as gp
from gurobipy import GRB
import pandas as pd
import numpy as np

# =============================================================================
# 1. 数据定义与预处理
# =============================================================================
print("--- 1. Loading and Preparing Data ---")

# --- 基本集合 ---
T = range(1, 97)  # 96个15分钟时段
NODES = range(1, 6)
DELTA_T = 0.25  # 15分钟 = 0.25小时

# --- 您拥有的机组 ('own') ---
# G_C1: 300MW Coal @ Node 4, G_C2: 600MW Coal @ Node 4, G_G1: 100MW Gas @ Node 5
units_own_info = {
    'G_C1': {'type': 'coal', 'capacity': 300, 'node': 4, 'eco_min': 150},
    'G_C2': {'type': 'coal', 'capacity': 600, 'node': 4, 'eco_min': 300},
    'G_G1': {'type': 'gas',  'capacity': 100, 'node': 5, 'eco_min': 50}
}
UNITS_OWN = list(units_own_info.keys())

# --- 机组成本参数 ---
costs = {
    'coal_300': {
        'seg_cost': [280, 300, 320, 340, 360, 380, 400, 420, 440, 460],
        'seg_cap': [150, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67, 16.67],
        'nl_cost': 80, 'su_cost': 450000
    },
    'coal_600': {
        'seg_cost': [230, 250, 270, 290, 310, 330, 350, 370, 390, 410],
        'seg_cap': [300, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33, 33.33],
        'nl_cost': 100, 'su_cost': 600000
    },
    'gas_100': {
        'seg_cost': [550, 570, 590, 610, 630, 650, 670, 690, 710, 730],
        'seg_cap': [50, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56, 5.56],
        'nl_cost': 50, 'su_cost': 50000
    }
}
# 将成本信息映射到您的机组
for g, info in units_own_info.items():
    if info['type'] == 'coal' and info['capacity'] == 300:
        info.update(costs['coal_300'])
    elif info['type'] == 'coal' and info['capacity'] == 600:
        info.update(costs['coal_600'])
    elif info['type'] == 'gas' and info['capacity'] == 100:
        info.update(costs['gas_100'])
N_SEGMENTS = range(len(costs['coal_300']['seg_cost']))

# --- 其他机组 ('other') ---
# 根据边界条件，系统中有大量其他机组，这里我们将其聚合处理以简化模型
# 假设其他机组以其边际成本报价，这是一个常见的简化
# 我们需要为每个节点创建等效的“其他”机组报价阶梯
# 这是一个高度简化的模型，实际中需要对每个对手进行精细建模
# 这里我们创建一个简化的供给曲线来代表所有其他机组
other_supply_curve = {
    1: [(250, 3910), (550, 210)], # 节点1非竞赛机组 (煤，气)
    2: [(250, 5710), (550, 210)], # 节点2非竞赛+竞赛机组
    3: [(250, 5820), (550, 420)], # 节点3非竞赛+竞赛机组
    4: [(250, 3910), (550, 210)], # 节点4非竞赛机组
    5: [(250, 2000), (550, 400)]  # 节点5非竞赛+竞赛机组
}
UNITS_OTHER = [f"Other_{i}_{k}" for i in NODES for k in range(len(other_supply_curve[i]))]
units_other_info = {}
for i in NODES:
    for k, (price, cap) in enumerate(other_supply_curve[i]):
        unit_name = f"Other_{i}_{k}"
        units_other_info[unit_name] = {'node': i, 'capacity': cap, 'bid_price': price}

# --- 负荷数据 ---
competition_load_raw = {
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
    "6:00": 766.8515, "12:00": 907.3183, "18:00": 975.6211, "24:00": 803.965
}
# 排序并创建时序负荷
load_ts = pd.Series(competition_load_raw).sort_index()
load_ts.index = pd.to_datetime(load_ts.index.str.replace('24:00', '0:00')).sort_values()
load_ts = load_ts.resample('15min').interpolate().iloc[1:] # 确保96个点
load_ts.index = T # 使用 1-96 的索引

# 每个节点的总负荷
node_load = {}
for i in NODES:
    for t in T:
        # 竞赛负荷1000MW + 非竞赛负荷2000MW = 3000MW
        # 竞赛负荷曲线是针对1000MW的，非竞赛是其2倍
        total_node_load = load_ts[t] + 2 * load_ts[t]
        node_load[i, t] = total_node_load

# --- 断面和灵敏度数据 ---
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
ptdf = pd.DataFrame(ptdf_data, index=NODES).T

# --- 合约数据 (边界条件未提供，设为0) ---
P_LT, Q_LT, P_RT, Q_RT = {}, {}, {}, {}
for g in UNITS_OWN:
    for t in T:
        P_LT[g, t], Q_LT[g, t] = 0, 0
        P_RT[g, t], Q_RT[g, t] = 0, 0

# --- 大M值 ---
M = 1e5 # 用于线性化KKT互补松弛条件

print("--- Data preparation complete ---")

# =============================================================================
# 2. 模型构建
# =============================================================================
print("--- 2. Building Optimization Model ---")
model = gp.Model("StrategicBidding_MILP")

# --- A. 您的决策变量 ---
# 报价决策
P_bid = model.addVars(UNITS_OWN, T, N_SEGMENTS, lb=-200, ub=1000, name="P_bid")
Q_bid = model.addVars(UNITS_OWN, T, N_SEGMENTS, lb=0, name="Q_bid")

# 机组运行决策
u = model.addVars(UNITS_OWN, T, vtype=GRB.BINARY, name="u") # on/off status
y = model.addVars(UNITS_OWN, T, vtype=GRB.BINARY, name="y") # startup
z = model.addVars(UNITS_OWN, T, vtype=GRB.BINARY, name="z") # shutdown
q_own = model.addVars(UNITS_OWN, T, lb=0, name="q_own") # total output
q_own_seg = model.addVars(UNITS_OWN, T, N_SEGMENTS, lb=0, name="q_own_seg") # segment output

# --- B. 市场出清模拟变量 (辅助变量) ---
# 其他机组出力
q_other = model.addVars(UNITS_OTHER, T, lb=0, name="q_other")

# 对偶变量 (市场价格)
lmp = model.addVars(NODES, T, lb=-GRB.INFINITY, name="lmp") # 节点电价
lambda_ = model.addVars(T, lb=-GRB.INFINITY, name="lambda") # 系统能量价格
mu_pos = model.addVars(LINES, T, lb=0, name="mu_pos") # 断面阻塞价格 (正向)
mu_neg = model.addVars(LINES, T, lb=0, name="mu_neg") # 断面阻塞价格 (反向)

# KKT线性化所需的二进制辅助变量
b_own = model.addVars(UNITS_OWN, T, N_SEGMENTS, vtype=GRB.BINARY, name="b_own")
b_other = model.addVars(UNITS_OTHER, T, vtype=GRB.BINARY, name="b_other")

# --- C. 约束条件 ---
print("--- Adding constraints ---")

# --- C.1. 您公司机组的运行与申报约束 ---
for t in T:
    for g in UNITS_OWN:
        info = units_own_info[g]
        # 1. 启停状态关系
        u_prev = 1 if t == 1 else u[g, t-1] # 初始状态为开机
        model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"logic_{g}_{t}")
        model.addConstr(y[g, t] + z[g, t] <= 1, name=f"mutex_{g}_{t}")

        # 3. 出力上下限约束
        model.addConstr(q_own[g, t] >= info['eco_min'] * u[g, t], name=f"min_p_{g}_{t}")
        model.addConstr(q_own[g, t] <= info['capacity'] * u[g, t], name=f"max_p_{g}_{t}")

        # 4. 总出力与分段出力关系
        model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in N_SEGMENTS), name=f"seg_sum_{g}_{t}")

        # 5. 分段出力上限约束
        for n in N_SEGMENTS:
            model.addConstr(q_own_seg[g, t, n] <= Q_bid[g, t, n], name=f"seg_cap_{g}_{t}_{n}")

        # 6. 申报电量与机组容量一致性
        model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in N_SEGMENTS) == info['capacity'] * u[g, t], name=f"bid_cap_{g}_{t}")

        # 7. 申报价格单调非递减
        for n in range(len(N_SEGMENTS) - 1):
            model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"bid_mono_{g}_{t}_{n}")

# --- C.2. 市场出清模拟约束 (KKT条件) ---
for t in T:
    # 9. 系统功率平衡约束 (对偶变量: lambda_)
    total_gen = gp.quicksum(q_own[g, t] for g in UNITS_OWN) + gp.quicksum(q_other[j, t] for j in UNITS_OTHER)
    total_load = gp.quicksum(node_load[i, t] for i in NODES)
    model.addConstr(total_gen == total_load, name=f"power_balance_{t}")

    # 11. 断面潮流约束 (对偶变量: mu_pos, mu_neg)
    for l in LINES:
        flow = gp.quicksum(ptdf.loc[l, i] * (
            gp.quicksum(q_own[g, t] for g in UNITS_OWN if units_own_info[g]['node'] == i) +
            gp.quicksum(q_other[j, t] for j in UNITS_OTHER if units_other_info[j]['node'] == i) -
            node_load[i, t]
        ) for i in NODES)
        model.addConstr(flow <= line_limits[l], name=f"flow_pos_{l}_{t}")
        model.addConstr(flow >= -line_limits[l], name=f"flow_neg_{l}_{t}")

    # 12. 节点边际电价(LMP)形成约束
    for i in NODES:
        congestion_comp = gp.quicksum(ptdf.loc[l, i] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
        model.addConstr(lmp[i, t] == lambda_[t] - congestion_comp, name=f"lmp_{i}_{t}")

    # 13. KKT最优性条件关联约束 (线性化)
    # 对您公司机组 (互补松弛条件)
    for g in UNITS_OWN:
        g_node = units_own_info[g]['node']
        for n in N_SEGMENTS:
            # q_own_seg[g,t,n] * (P_bid[g,t,n] - lmp[g_node,t]) >= 0
            # (Q_bid[g,t,n] - q_own_seg[g,t,n]) * (P_bid[g,t,n] - lmp[g_node,t]) >= 0 (This is tricky)
            # Simplified: if lmp < P_bid, q_seg=0; if lmp > P_bid, q_seg=Q_bid
            model.addConstr(P_bid[g, t, n] - lmp[g_node, t] <= M * b_own[g, t, n], name=f"kkt_own_1_{g}_{t}_{n}")
            model.addConstr(q_own_seg[g, t, n] <= M * (1 - b_own[g, t, n]), name=f"kkt_own_2_{g}_{t}_{n}")
            model.addConstr(lmp[g_node, t] - P_bid[g, t, n] <= M * (1 - b_own[g, t, n]), name=f"kkt_own_3_{g}_{t}_{n}")
            model.addConstr(q_own_seg[g, t, n] >= Q_bid[g, t, n] - M * b_own[g, t, n], name=f"kkt_own_4_{g}_{t}_{n}")

    # 对其他机组 (互补松弛条件)
    for j in UNITS_OTHER:
        j_info = units_other_info[j]
        j_node = j_info['node']
        # if lmp < bid_price, q=0; if lmp > bid_price, q=capacity
        model.addConstr(j_info['bid_price'] - lmp[j_node, t] <= M * b_other[j, t], name=f"kkt_other_1_{j}_{t}")
        model.addConstr(q_other[j, t] <= M * (1 - b_other[j, t]), name=f"kkt_other_2_{j}_{t}")
        model.addConstr(lmp[j_node, t] - j_info['bid_price'] <= M * (1 - b_other[j, t]), name=f"kkt_other_3_{j}_{t}")
        model.addConstr(q_other[j, t] >= j_info['capacity'] - M * b_other[j, t], name=f"kkt_other_4_{j}_{t}")
        model.addConstr(q_other[j, t] <= j_info['capacity'], name=f"max_p_other_{j}_{t}")


# --- D. 目标函数 ---
print("--- Setting objective function ---")
# 日前收益
profit_da = gp.quicksum(lmp[units_own_info[g]['node'], t] * q_own[g, t] * DELTA_T
                        for g in UNITS_OWN for t in T)
# 中长期合约结算
profit_lt = gp.quicksum((P_LT[g, t] - lmp[units_own_info[g]['node'], t]) * Q_LT[g, t]
                         for g in UNITS_OWN for t in T)
# 实时合约结算 (模型中q_own是日前计划出力，因此这里用q_own)
profit_rt = gp.quicksum(P_RT[g, t] * (q_own[g, t] * DELTA_T - Q_RT[g, t])
                         for g in UNITS_OWN for t in T)

# 发电成本
cost_fuel = gp.quicksum(units_own_info[g]['seg_cost'][n] * q_own_seg[g, t, n] * DELTA_T
                        for g in UNITS_OWN for t in T for n in N_SEGMENTS)
cost_nl = gp.quicksum(units_own_info[g]['nl_cost'] * u[g, t] * DELTA_T
                      for g in UNITS_OWN for t in T)
cost_su = gp.quicksum(units_own_info[g]['su_cost'] * y[g, t]
                      for g in UNITS_OWN for t in T)

total_profit = profit_da + profit_lt + profit_rt - (cost_fuel + cost_nl + cost_su)
model.setObjective(total_profit, GRB.MAXIMIZE)

# =============================================================================
# 3. 模型求解与结果展示
# =============================================================================
print("--- 3. Solving the Model ---")
# 设置Gurobi参数
model.setParam('MIPGap', 0.05) # 设置5%的MIP gap
model.setParam('TimeLimit', 3600) # 设置1小时的求解时间限制
model.setParam('NonConvex', 2) # 允许求解非凸二次约束（如果模型中有）
model.setParam('IntFeasTol', 1e-5)

model.optimize()

# --- 结果分析 ---
if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
    print("\n--- Optimal/Feasible Solution Found ---")
    print(f"Total Profit: {model.ObjVal:.2f}")

    print("\n--- Optimal Bidding Strategy (Sample for t=40, peak hour) ---")
    t_sample = 40 # 选择一个高峰时段来展示
    for g in UNITS_OWN:
        print(f"\nUnit: {g} at t={t_sample}")
        if u[g, t_sample].X > 0.5:
            print(f"  Status: ON, Planned Output: {q_own[g, t_sample].X:.2f} MW")
            print("  Bidding Curve (Price, Quantity):")
            total_q = 0
            for n in N_SEGMENTS:
                price = P_bid[g, t_sample, n].X
                quantity = Q_bid[g, t_sample, n].X
                total_q += quantity
                if quantity > 1e-3: # 只显示有意义的段
                    print(f"    - Segment {n+1}: Price={price:.2f}, Cum. Qty={total_q:.2f}")
            g_node = units_own_info[g]['node']
            print(f"  Node {g_node} LMP: {lmp[g_node, t_sample].X:.2f}")
        else:
            print("  Status: OFF")

    print("\n--- Market Clearing Prices (LMP) at Sample Time t=40 ---")
    for i in NODES:
        print(f"Node {i} LMP: {lmp[i, t_sample].X:.2f}")

    print("\n--- Congestion Information at Sample Time t=40 ---")
    for l in LINES:
        if mu_pos[l, t_sample].X > 1e-3 or mu_neg[l, t_sample].X > 1e-3:
            shadow_price = mu_pos[l, t_sample].X - mu_neg[l, t_sample].X
            print(f"Line {l} is CONGESTED. Shadow Price: {shadow_price:.2f}")

elif model.status == GRB.INFEASIBLE:
    print("\n--- Model is INFEASIBLE ---")
    print("Computing IIS to find the cause...")
    model.computeIIS()
    model.write("model.ilp")
    print("IIS written to model.ilp")

else:
    print(f"\n--- Optimization ended with status: {model.status} ---")

```

### 3. 代码解读与关键点

1.  **数据处理**：代码首先将所有边界条件（机组参数、负荷曲线、断面数据等）加载到Pandas和字典等Python数据结构中。对于“其他机组”，我做了一个关键的简化：将每个节点的非我方机组聚合成一个等效的阶梯供给曲线，并假设他们按预测的边际成本报价。这是一个为了让模型可解的必要简化，在实际应用中，对竞争对手的报价预测是策略的核心和难点。
2.  **变量定义**：
    *   `P_bid`, `Q_bid`: 核心决策变量，决定了您如何向市场报价。
    *   `u`, `y`, `z`, `q_own`, `q_own_seg`: 您机组的内部运行变量。
    *   `q_other`, `lmp`, `lambda_`, `mu_pos`, `mu_neg`: 这些是市场出清的模拟变量，它们的值由您的报价和其他市场参数共同决定。
3.  **约束构建**：
    *   **C.1部分**是您自己的约束，确保您的报价和机组运行计划是物理可行且逻辑一致的。
    *   **C.2部分**是模型的精髓，它通过KKT条件将市场出清过程内嵌到您的优化问题中。
        *   `power_balance` 和 `flow` 约束是市场出清的原始约束（Primal Constraints）。
        *   `lmp` 约束定义了节点电价，它来自于对偶问题的公式。
        *   **KKT互补松弛条件**是最难处理的部分。例如，对于您的机组，如果某个报价段的价格`P_bid`高于该节点的`LMP`，那么该段的中标电量`q_own_seg`必须为0。反之，如果`P_bid`低于`LMP`，则该段应全部中标。这种`if-then`逻辑是非线性的，代码中使用**大M法**和二进制变量`b_own`将其线性化为标准的MILP约束。对其他机组的出力决策也做了同样的处理。
4.  **目标函数**：目标函数严格按照数学模型构建，最大化（日前收益 + 合约结算收益 - 总成本）。注意，所有收益和成本都与`lmp`和`q_own`等变量相关，这些变量的值又受到KKT约束的限制，从而将您的报价决策与最终的利润紧密联系起来。
5.  **求解与分析**：设置合理的求解参数（如MIPGap和TimeLimit）后调用Gurobi求解。求解完成后，代码会打印出关键时段的报价策略、机组出力、市场价格和断面阻塞情况，帮助您理解优化结果。

这个模型非常复杂，求解时间可能会较长。如果遇到性能问题，可以考虑减少时间段（例如，只优化一天中的几个关键小时），或者进一步简化对其他市场参与者的建模。
好的，作为电力市场和数学优化专家，我将遵照您的指示，基于您提供的数学优化模型和边界条件数据，进行对齐和简化，并输出一个更加具体、清晰且符合当前问题设定的数学优化模型。

---

### **模型对齐与简化分析**

在整合边界条件前，我们首先根据`<boundary_condition>`中的信息对通用模型进行简化：

1.  **机组简化**:
    *   **您的机组**: 您拥有3台机组，我们将明确其编号和所在节点。
        *   `g_c1` (燃煤, 300MW) @ 节点4
        *   `g_c2` (燃煤, 600MW) @ 节点4
        *   `g_g1` (燃气, 100MW) @ 节点5
    *   **其他机组**: 市场中的其他机组分为两类：
        *   **竞赛机组**: 4个对手，每个对手拥有与您完全相同的3台机组。他们的报价行为需要被预测（边界条件假设其与自身相同）。
        *   **非竞赛机组**: 35台机组，由机器人按成本加扰动报价。为简化模型，我们可以将其聚合为每个节点的等效供电曲线。

2.  **约束简化**:
    *   **爬坡/滑坡约束 (约束4)**: `<补充信息>`明确指出“不考虑机组爬坡率”，因此该约束可以移除。
    *   **最小开/停机时间约束 (约束5)**: `<补充信息>`明确指出“不考虑机组最小停机时间”、“不考虑机组最小连续运行时间”。同时，初始条件为“所有参赛机组都是初始开机、已开机时间很长”，这意味着在日前24小时的优化周期内，启动决策`y_{g,t}`和相关的最小开机时间约束基本不会被触发。为简化模型，我们可以移除此约束，但保留启停状态的基本逻辑关系。
    *   **断面约束 (约束13)**: 边界条件明确了6个断面，特别是断面4-5是关键。模型将明确包含这6个断面的潮流约束，并使用给定的PTDF值。

3.  **参数具体化**:
    *   **集合**: 集合$\mathcal{G}^{own}$, $\mathcal{I}$, $\mathcal{L}$等将被具体化。
    *   **参数**: 机组成本$C_{g,n}^{seg}$, 容量$Q_g^{max}$, 负荷$D_{i,t}$, 断面限值$F_l^{max}$, PTDF因子$PTDF_{l,i}$等都将使用边界条件中给出的具体数值。

---

### **对齐和简化后的数学优化模型**

以下是为您量身定制的、经过对齐和简化的交易策略数学优化模型：

### **1. 符号定义 (具体化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您公司拥有的机组集合, $g \in \mathcal{G}^{own} = \{g_{c1}, g_{c2}, g_{g1}\}$。
    *   $g_{c1}$: 您的300MW燃煤机组 (节点4)
    *   $g_{c2}$: 您的600MW燃煤机组 (节点4)
    *   $g_{g1}$: 您的100MW燃气机组 (节点5)
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合, $j \in \mathcal{G}^{other}$。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统中所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{'1-2', '3-1', '4-1', '4-2', '4-3', '4-5'\}$。

#### **已知参数 (具体化)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量 (若无则为0)。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量 (若无则为0)。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 第 $n$ 段的边际成本与容量上限 (根据`<机组信息>`表格确定)。
*   $C_g^{nl}, C_g^{su}$: 您公司机组 $g$ 的空载成本与启动成本 (根据`<机组信息>`表格确定)。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的经济出力下限与最大技术出力。
    *   $Q_{g_{c1}}^{max}=300, Q_{g_{c2}}^{max}=600, Q_{g_{g1}}^{max}=100$。
*   $U_{g,0}=1, T_{g,0}^{on} \gg 0, T_{g,0}^{off}=0$: 所有机组的初始状态为长时间开机。
*   $C_{j,t}^{bid}$: 其他机组 $j$ 在时段 $t$ 的预测边际报价 (根据`<竞赛对手信息>`和`<机组信息>`确定)。
*   $Q_j^{max}$: 其他机组 $j$ 的最大出力。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。$D_{i,t} = D_t^{comp} + 2 \cdot D_t^{comp}$，其中$D_t^{comp}$是`<负荷信息>`中给出的竞赛负荷值。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限。$F_{4-5}^{max} = 600$ MW，其余断面为 $1000$ MW。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子 (根据`<灵敏度信息>`表格确定)。
*   $Map(g)$: 机组 $g$ 所在的节点编号。$Map(g_{c1})=4, Map(g_{c2})=4, Map(g_{g1})=5$。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。

#### **优化变量**

*   $Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量与价格。
*   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机、启动、停机状态 (二进制)。
*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。

#### **中间变量**

*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP)。
*   $Q_{g,t}^{DA,clear}$: 您公司机组 $g$ 在时段 $t$ 的日前市场出清电量 (MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (系统边际价格)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (影子价格)。

### **2. 约束条件 (简化后)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
5.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量与机组容量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall n \in \{1, ..., 9\} $

*(注：原约束4-爬坡滑坡 和 约束5-最小开停机时间 已根据补充信息移除)*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

9.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
10. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
11. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}, Map(g)=i} q_{g,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于断面4-5 ($l='4-5'$)：*
    $$ -600 \le -0.99645 \times \left( q_{g_{g1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
12. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
13. **KKT最优性条件关联约束 (需线性化)**:
    *   **对您公司机组**:
        $$ Q_{g,t}^{DA,clear} = q_{g,t} \cdot \Delta t $$
        $$ \text{if } P_{g,t,n-1}^{DA,bid} < P_{Map(g),t}^{DA,clear} \le P_{g,t,n}^{DA,bid} \text{, then } q_{g,t} = \sum_{k=1}^{n-1} Q_{g,t,k}^{DA,bid} + \alpha \cdot Q_{g,t,n}^{DA,bid} $$
    *   **对其他机组**:
        $$ \text{if } C_{j,t}^{bid} \le P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
        $$ \text{if } C_{j,t}^{bid} > P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = 0 \quad \forall j \in \mathcal{G}^{other} $$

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
\Pi_{g,t}^{LT} + \Pi_{g,t}^{DA} + \Pi_{g,t}^{RT} - C_{g,t}^{prod}
\right]
$$

其中，各部分利润和成本定义如下：

*   **中长期合约差价结算收益 ($\Pi_{g,t}^{LT}$)**:
    $$ \Pi_{g,t}^{LT} = (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) \cdot Q_{g,t}^{LT} $$
*   **日前全量结算收益 ($\Pi_{g,t}^{DA}$)**:
    $$ \Pi_{g,t}^{DA} = P_{Map(g),t}^{DA,clear} \cdot (q_{g,t} \cdot \Delta t) $$
*   **实时差量结算 ($\Pi_{g,t}^{RT}$)**:
    $$ \Pi_{g,t}^{RT} = P_{g,t}^{RT} \cdot (q_{g,t} \cdot \Delta t - Q_{g,t}^{RT}) $$
*   **总发电成本 ($C_{g,t}^{prod}$)**:
    $$ C_{g,t}^{prod} = \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} $$

**Subject to:**

*   **约束 1-8**: 您公司机组的运行与申报约束。
*   **约束 9-13**: 市场出清模拟约束 (经过线性化处理)。
*   所有变量的类型和取值范围约束。

这个经过对齐和简化的模型现在更加贴合您所面临的具体问题，移除了不必要的复杂性，并用实际数据替换了通用符号，为后续的求解计算提供了清晰的框架。
好的，作为电力市场和数学优化专家，我将根据您提供的详细数学模型和边界条件，编写相应的Python代码。

该问题是一个典型的双层优化问题（Bi-level Optimization），上层是发电公司最大化自身利润，下层是市场出清。我们将下层的市场出清问题用其KKT（Karush-Kuhn-Tucker）条件来代替，从而将双层问题转化为单层的MPEC（Mathematical Program with Equilibrium Constraints）问题。对于KKT条件中的互补松弛约束（complementarity constraints），我们将使用Big-M方法进行线性化，使其能够被Gurobi等混合整数线性规划（MILP）求解器求解。

以下是完整的Python代码实现，严格遵循您要求的六个部分结构。

---

### **优化模型的Python代码实现**

```python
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
    print("SimHei font not found, using default font. Chinese characters may not display correctly.")


# =============================================================================
# Part 1: 数据定义与预处理 (Data Definition & Pre-processing)
# =============================================================================
print("--- Part 1: Defining and Pre-processing Data ---")

# --- 基本参数 ---
T = 96  # 96个15分钟时段
dt = 0.25  # 时间段长度（小时）
M = 1e5  # Big-M值，用于线性化KKT互补松弛条件

# --- 集合定义 ---
TIMESTEPS = range(T)
NODES = ['N1', 'N2', 'N3', 'N4', 'N5']
LINES = ['L12', 'L31', 'L41', 'L42', 'L43', 'L45']

# --- 您的机组 (Own Generators) ---
# 定义您的机组及其参数
own_gens_info = {
    'g_c1': {'type': 'coal', 'node': 'N4', 'p_max': 300, 'p_min': 0, 'no_load_cost': 80, 'su_cost': 450000},
    'g_c2': {'type': 'coal', 'node': 'N4', 'p_max': 600, 'p_min': 0, 'no_load_cost': 100, 'su_cost': 600000},
    'g_g1': {'type': 'gas',  'node': 'N5', 'p_max': 100, 'p_min': 0, 'no_load_cost': 50,  'su_cost': 50000}
}
OWN_GENS = list(own_gens_info.keys())

# 定义机组成本分段数据
cost_segments = {
    300: pd.DataFrame([
        {'limit': 150, 'cost': 280}, {'limit': 16.67, 'cost': 300}, {'limit': 16.66, 'cost': 320},
        {'limit': 16.67, 'cost': 340}, {'limit': 16.66, 'cost': 360}, {'limit': 16.67, 'cost': 380},
        {'limit': 16.66, 'cost': 400}, {'limit': 16.67, 'cost': 420}, {'limit': 16.66, 'cost': 440},
        {'limit': 16.67, 'cost': 460}
    ]),
    600: pd.DataFrame([
        {'limit': 300, 'cost': 230}, {'limit': 33.33, 'cost': 250}, {'limit': 33.34, 'cost': 270},
        {'limit': 33.33, 'cost': 290}, {'limit': 33.34, 'cost': 310}, {'limit': 33.33, 'cost': 330},
        {'limit': 33.34, 'cost': 350}, {'limit': 33.33, 'cost': 370}, {'limit': 33.34, 'cost': 390},
        {'limit': 33.33, 'cost': 410}
    ]),
    100: pd.DataFrame([
        {'limit': 50, 'cost': 550}, {'limit': 5.56, 'cost': 570}, {'limit': 5.55, 'cost': 590},
        {'limit': 5.56, 'cost': 610}, {'limit': 5.55, 'cost': 630}, {'limit': 5.56, 'cost': 650},
        {'limit': 5.55, 'cost': 670}, {'limit': 5.56, 'cost': 690}, {'limit': 5.55, 'cost': 710},
        {'limit': 5.56, 'cost': 730}
    ])
}
# 为您的机组分配成本数据
own_gens_cost = {}
for g, info in own_gens_info.items():
    own_gens_cost[g] = cost_segments[info['p_max']].copy()
    
NUM_SEGMENTS = 10

# --- 对手机组 (Rival Generators) ---
# 4个对手，每个对手拥有与您相同的3台机组
rival_gens_info = {}
for i in range(1, 5):
    rival_gens_info[f'r{i}_c1'] = {'type': 'coal', 'node': 'N4', 'p_max': 300}
    rival_gens_info[f'r{i}_c2'] = {'type': 'coal', 'node': 'N4', 'p_max': 600}
    rival_gens_info[f'r{i}_g1'] = {'type': 'gas',  'node': 'N5', 'p_max': 100}
# 假设对手报价策略与您相同，这里我们用您的成本作为他们的预测报价
rival_gens_bid_cost = {}
for g, info in rival_gens_info.items():
    rival_gens_bid_cost[g] = cost_segments[info['p_max']]['cost'].mean() # 简化为平均成本报价
RIVAL_GENS = list(rival_gens_info.keys())

# --- 非竞赛机组 (Fringe Generators) ---
# 简化处理：将非竞赛机组聚合为每个节点的等效供应曲线
fringe_gens_info = {
    'N1': {'capacity': 3010, 'cost': 350}, # 假设平均成本
    'N2': {'capacity': 3910, 'cost': 350},
    'N3': {'capacity': 3120, 'cost': 350},
    'N4': {'capacity': 3010, 'cost': 350},
    'N5': {'capacity': 2000, 'cost': 400}  # 节点5主要是燃煤，成本可能高一些
}
FRINGE_GENS = [f'fringe_{n}' for n in NODES]

# --- 负荷信息 (Load Data) ---
# 竞赛负荷数据
comp_load_raw = {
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
# 排序并转换为列表
time_keys = sorted(comp_load_raw.keys(), key=lambda x: (int(x.split(':')[0]), int(x.split(':')[1])) if x != "0:00" else (24,0))
comp_load_ts = [comp_load_raw[k] for k in time_keys]

# 每个节点的总负荷
total_load = {}
for n in NODES:
    total_load[n] = [comp + 2 * comp for comp in comp_load_ts] # 竞赛负荷 + 2*竞赛负荷(非竞赛)

# --- 断面和灵敏度信息 ---
line_limits = {'L12': 1000, 'L31': 1000, 'L41': 1000, 'L42': 1000, 'L43': 1000, 'L45': 600}
ptdf_data = {
    'L12': {'N1': 0.365435, 'N2': -0.17845, 'N3': 0.114856, 'N4': 0.002083, 'N5': 0},
    'L31': {'N1': -0.48744, 'N2': -0.16137, 'N3': 0.134451, 'N4': -0.00255, 'N5': 0.003625},
    'L41': {'N1': -0.14419, 'N2': -0.01784, 'N3': -0.02017, 'N4': 0.00474, 'N5': -0.00288},
    'L42': {'N1': -0.36583, 'N2': -0.81848, 'N3': -0.11501, 'N4': -0.00211, 'N5': 0},
    'L43': {'N1': -0.48757, 'N2': -0.1616, 'N3': -0.86251, 'N4': -0.00274, 'N5': 0.003655},
    'L45': {'N1': 0, 'N2': 0, 'N3': 0, 'N4': 0, 'N5': -0.99645}
}
PTDF = pd.DataFrame(ptdf_data).T

# --- 假设的中长期和实时市场数据 (未提供，作0处理) ---
P_LT, Q_LT = {(g, t): 0 for g in OWN_GENS for t in TIMESTEPS}, {(g, t): 0 for g in OWN_GENS for t in TIMESTEPS}
P_RT, Q_RT = {(g, t): 0 for g in OWN_GENS for t in TIMESTEPS}, {(g, t): 0 for g in OWN_GENS for t in TIMESTEPS}

print("Data pre-processing complete.")

# =============================================================================
# Part 2: 定义变量 (Define Variables)
# =============================================================================
print("--- Part 2: Defining Optimization Variables ---")

model = gp.Model("BiddingStrategy")

# --- 上层：您的决策变量 ---
# 申报价格和电量 (核心决策)
P_bid = model.addVars(OWN_GENS, TIMESTEPS, NUM_SEGMENTS, lb=-200, ub=1000, name="P_bid")
Q_bid = model.addVars(OWN_GENS, TIMESTEPS, NUM_SEGMENTS, lb=0, name="Q_bid")

# 机组运行状态
u = model.addVars(OWN_GENS, TIMESTEPS, vtype=GRB.BINARY, name="u") # on/off status
y = model.addVars(OWN_GENS, TIMESTEPS, vtype=GRB.BINARY, name="y") # startup status
z = model.addVars(OWN_GENS, TIMESTEPS, vtype=GRB.BINARY, name="z") # shutdown status

# 您的机组计划出力
q_own = model.addVars(OWN_GENS, TIMESTEPS, lb=0, name="q_own")
q_own_seg = model.addVars(OWN_GENS, TIMESTEPS, NUM_SEGMENTS, lb=0, name="q_own_seg")

# --- 下层：市场出清变量 ---
# 其他机组的预测出力
q_rival = model.addVars(RIVAL_GENS, TIMESTEPS, lb=0, name="q_rival")
q_fringe = model.addVars(FRINGE_GENS, TIMESTEPS, lb=0, name="q_fringe")

# 市场出清价格 (LMP)
lmp = model.addVars(NODES, TIMESTEPS, lb=-GRB.INFINITY, name="lmp")

# --- 下层：对偶变量 (用于KKT条件) ---
lambda_ = model.addVars(TIMESTEPS, lb=-GRB.INFINITY, name="lambda") # 能量价格
mu_pos = model.addVars(LINES, TIMESTEPS, lb=0, name="mu_pos") # 断面正向阻塞价格
mu_neg = model.addVars(LINES, TIMESTEPS, lb=0, name="mu_neg") # 断面负向阻塞价格
# KKT条件中与机组出力上限相关的对偶变量
nu_own = model.addVars(OWN_GENS, TIMESTEPS, lb=0, name="nu_own")
nu_rival = model.addVars(RIVAL_GENS, TIMESTEPS, lb=0, name="nu_rival")
nu_fringe = model.addVars(FRINGE_GENS, TIMESTEPS, lb=0, name="nu_fringe")

print("Variables defined.")

# =============================================================================
# Part 3: 定义约束 (Define Constraints)
# =============================================================================
print("--- Part 3: Defining Constraints ---")

# --- A. 您公司机组的运行与申报约束 ---
print("  - Defining agent's operational and bidding constraints...")
for t in TIMESTEPS:
    for g in OWN_GENS:
        # 1. 启停状态关系
        u_prev = 1 if t == 0 else u[g, t-1] # 初始状态为开机
        model.addConstr(u[g, t] - u_prev == y[g, t] - z[g, t], name=f"uc_logic_{g}_{t}")
        # 2. 启停互斥
        model.addConstr(y[g, t] + z[g, t] <= 1, name=f"su_sd_mutex_{g}_{t}")
        
        # 3. 出力上下限 (经济下限简化为0)
        p_max = own_gens_info[g]['p_max']
        model.addConstr(q_own[g, t] <= p_max * u[g, t], name=f"pmax_{g}_{t}")
        model.addConstr(q_own[g, t] >= 0 * u[g, t], name=f"pmin_{g}_{t}")

        # 4. 总出力与分段出力关系
        model.addConstr(q_own[g, t] == gp.quicksum(q_own_seg[g, t, n] for n in range(NUM_SEGMENTS)), name=f"q_seg_sum_{g}_{t}")
        
        # 5. 分段出力上限约束
        for n in range(NUM_SEGMENTS):
            seg_cap = own_gens_cost[g].loc[n, 'limit']
            model.addConstr(q_own_seg[g, t, n] <= seg_cap, name=f"q_seg_cap_{g}_{t}_{n}")

        # 6. 申报电量与机组容量一致性
        model.addConstr(gp.quicksum(Q_bid[g, t, n] for n in range(NUM_SEGMENTS)) == p_max * u[g, t], name=f"q_bid_sum_{g}_{t}")
        
        # 7. 申报价格单调非递减
        for n in range(NUM_SEGMENTS - 1):
            model.addConstr(P_bid[g, t, n] <= P_bid[g, t, n+1], name=f"p_bid_mono_{g}_{t}_{n}")

# --- B. 市场出清模拟约束 (KKT条件) ---
print("  - Defining market clearing constraints (KKT conditions)...")
for t in TIMESTEPS:
    # --- Primal Feasibility ---
    # 9. 系统功率平衡约束
    power_balance_expr = (
        gp.quicksum(q_own[g, t] for g in OWN_GENS) +
        gp.quicksum(q_rival[g, t] for g in RIVAL_GENS) +
        gp.quicksum(q_fringe[f'fringe_{n}', t] for n in NODES) -
        gp.quicksum(total_load[n][t] for n in NODES)
    )
    model.addConstr(power_balance_expr == 0, name=f"power_balance_{t}")

    # 10. 其他机组出力约束
    for g in RIVAL_GENS:
        model.addConstr(q_rival[g, t] <= rival_gens_info[g]['p_max'], name=f"q_rival_max_{g}_{t}")
    for n in NODES:
        g = f'fringe_{n}'
        model.addConstr(q_fringe[g, t] <= fringe_gens_info[n]['capacity'], name=f"q_fringe_max_{g}_{t}")

    # 11. 断面潮流约束
    for l in LINES:
        flow_expr = gp.quicksum(
            PTDF.loc[l, n] * (
                gp.quicksum(q_own[g, t] for g in OWN_GENS if own_gens_info[g]['node'] == n) +
                gp.quicksum(q_rival[g, t] for g in RIVAL_GENS if rival_gens_info[g]['node'] == n) +
                q_fringe[f'fringe_{n}', t] -
                total_load[n][t]
            ) for n in NODES
        )
        model.addConstr(flow_expr <= line_limits[l], name=f"flow_pos_{l}_{t}")
        model.addConstr(flow_expr >= -line_limits[l], name=f"flow_neg_{l}_{t}")

    # --- Dual Feasibility & Stationarity (Lagrangian derivative = 0) ---
    # 12. 节点边际电价(LMP)形成
    for n in NODES:
        congestion_comp = gp.quicksum(PTDF.loc[l, n] * (mu_pos[l, t] - mu_neg[l, t]) for l in LINES)
        model.addConstr(lmp[n, t] == lambda_[t] - congestion_comp, name=f"lmp_def_{n}_{t}")

    # Stationarity for your generators (q_own)
    for g in OWN_GENS:
        g_node = own_gens_info[g]['node']
        # This is tricky. The KKT condition for q_own is related to the bid price P_bid.
        # We model this via complementarity constraints below.
        # The stationarity condition is: P_bid - LMP - nu <= 0
        # We will linearize this.
        pass # Handled by complementarity

    # Stationarity for rival generators (q_rival)
    for g in RIVAL_GENS:
        g_node = rival_gens_info[g]['node']
        cost = rival_gens_bid_cost[g]
        model.addConstr(cost - lmp[g_node, t] + nu_rival[g, t] >= 0, name=f"stat_rival_{g}_{t}")

    # Stationarity for fringe generators (q_fringe)
    for n in NODES:
        g = f'fringe_{n}'
        cost = fringe_gens_info[n]['cost']
        model.addConstr(cost - lmp[n, t] + nu_fringe[g, t] >= 0, name=f"stat_fringe_{g}_{t}")

    # --- Complementary Slackness (Linearized with Big-M) ---
    # For your generators: This is the core of the bi-level problem.
    # If q_own > 0, then LMP must be equal to the marginal bid price.
    # This is complex with piecewise bids. We use indicator variables.
    for g in OWN_GENS:
        g_node = own_gens_info[g]['node']
        for n in range(NUM_SEGMENTS):
            # if q_own_seg > 0, then P_bid >= LMP
            # if q_own_seg < seg_capacity, then P_bid <= LMP
            # This is a standard KKT for piecewise linear bids.
            # We use binary variables to select the marginal segment.
            b_marginal = model.addVars([g], [t], [n], vtype=GRB.BINARY, name=f"b_marginal_{g}_{t}_{n}")[g,t,n]
            
            # Link q_own to marginal segment
            model.addConstr(q_own[g,t] <= gp.quicksum(own_gens_cost[g].loc[k,'limit'] for k in range(n+1)) + M * (1-b_marginal), name=f"marginal_link_up_{g}_{t}_{n}")
            model.addConstr(q_own[g,t] >= gp.quicksum(own_gens_cost[g].loc[k,'limit'] for k in range(n)) - M * (1-b_marginal), name=f"marginal_link_low_{g}_{t}_{n}")

            # Price setting constraint
            model.addConstr(lmp[g_node, t] <= P_bid[g,t,n] + M * (1-b_marginal), name=f"price_set_up_{g}_{t}_{n}")
            if n > 0:
                model.addConstr(lmp[g_node, t] >= P_bid[g,t,n-1] - M * (1-b_marginal), name=f"price_set_low_{g}_{t}_{n}")
            else: # First segment
                model.addConstr(lmp[g_node, t] >= -200 - M * (1-b_marginal), name=f"price_set_low_{g}_{t}_{n}")


    # For rival generators
    for g in RIVAL_GENS:
        g_node = rival_gens_info[g]['node']
        cost = rival_gens_bid_cost[g]
        p_max = rival_gens_info[g]['p_max']
        # (cost - lmp + nu_rival) * q_rival = 0  -> not needed as q_rival is continuous
        # nu_rival * (p_max - q_rival) = 0
        model.addConstr(nu_rival[g, t] <= M * (p_max - q_rival[g, t]), name=f"cs_nu_rival_up_{g}_{t}")
        model.addConstr(nu_rival[g, t] >= 0, name=f"cs_nu_rival_low_{g}_{t}") # Already enforced by var definition
        # if cost > lmp, q_rival = 0. if cost < lmp, q_rival = p_max. if cost = lmp, 0 <= q_rival <= p_max
        # This logic is implicitly handled by the stationarity and complementarity constraints.

    # For fringe generators
    for n in NODES:
        g = f'fringe_{n}'
        p_max = fringe_gens_info[n]['capacity']
        model.addConstr(nu_fringe[g, t] <= M * (p_max - q_fringe[g, t]), name=f"cs_nu_fringe_up_{g}_{t}")

    # For transmission lines
    for l in LINES:
        limit = line_limits[l]
        flow_expr = gp.quicksum(PTDF.loc[l, n] * (
                gp.quicksum(q_own[g, t] for g in OWN_GENS if own_gens_info[g]['node'] == n) +
                gp.quicksum(q_rival[g, t] for g in RIVAL_GENS if rival_gens_info[g]['node'] == n) +
                q_fringe[f'fringe_{n}', t] -
                total_load[n][t]
            ) for n in NODES)
        model.addConstr(mu_pos[l, t] <= M * (limit - flow_expr), name=f"cs_mu_pos_{l}_{t}")
        model.addConstr(mu_neg[l, t] <= M * (limit + flow_expr), name=f"cs_mu_neg_{l}_{t}")

print("Constraints defined.")

# =============================================================================
# Part 4: 定义目标函数 (Define Objective Function)
# =============================================================================
print("--- Part 4: Defining the Objective Function ---")

# Total Profit = Revenue - Cost
total_profit = gp.LinExpr()

for t in TIMESTEPS:
    for g in OWN_GENS:
        g_node = own_gens_info[g]['node']
        
        # 日前市场全量结算收益
        revenue_da = lmp[g_node, t] * q_own[g, t] * dt
        
        # 中长期合约差价结算 (假设为0)
        revenue_lt = (P_LT[g, t] - lmp[g_node, t]) * Q_LT[g, t]
        
        # 实时市场差量结算 (假设为0)
        revenue_rt = P_RT[g, t] * (q_own[g, t] * dt - Q_RT[g, t])
        
        # 发电成本
        prod_cost = gp.quicksum(own_gens_cost[g].loc[n, 'cost'] * q_own_seg[g, t, n] for n in range(NUM_SEGMENTS)) * dt
        no_load_cost = own_gens_info[g]['no_load_cost'] * u[g, t] * dt
        startup_cost = own_gens_info[g]['su_cost'] * y[g, t]
        
        total_cost = prod_cost + no_load_cost + startup_cost
        
        profit_gt = revenue_da + revenue_lt + revenue_rt - total_cost
        total_profit += profit_gt

model.setObjective(total_profit, GRB.MAXIMIZE)
print("Objective function defined.")

# =============================================================================
# Part 5: 求解 (Solve)
# =============================================================================
print("--- Part 5: Solving the Model ---")

# 设置Gurobi参数
model.setParam('MIPGap', 0.05) # 设置5%的MIP gap
model.setParam('TimeLimit', 3600) # 设置1小时的求解时间限制
model.setParam('NonConvex', 2) # 允许求解非凸二次约束/目标（虽然我们已经线性化了）
model.setParam('FeasibilityTol', 1e-4) # 容忍度

model.optimize()

# =============================================================================
# Part 6: 结果输出与绘图 (Results Output & Plotting)
# =============================================================================
print("--- Part 6: Outputting and Plotting Results ---")

if model.status == GRB.OPTIMAL or model.status == GRB.TIME_LIMIT:
    print(f"\nOptimization finished with status: {model.status}")
    print(f"Total Profit: {model.ObjVal:.2f}")

    # --- 提取结果 ---
    results = {
        'time': [f"{t//4:02d}:{(t%4)*15:02d}" for t in TIMESTEPS],
        'total_profit': [],
    }
    for g in OWN_GENS:
        results[f'q_{g}'] = []
        results[f'u_{g}'] = []
        results[f'p_bid_avg_{g}'] = []
    for n in NODES:
        results[f'lmp_{n}'] = []

    for t in TIMESTEPS:
        profit_t = 0
        for g in OWN_GENS:
            g_node = own_gens_info[g]['node']
            q_val = q_own[g, t].X
            u_val = u[g, t].X
            y_val = y[g, t].X
            lmp_val = lmp[g_node, t].X
            
            # 计算成本
            prod_cost_val = sum(own_gens_cost[g].loc[n, 'cost'] * q_own_seg[g, t, n].X for n in range(NUM_SEGMENTS)) * dt
            nl_cost_val = own_gens_info[g]['no_load_cost'] * u_val * dt
            su_cost_val = own_gens_info[g]['su_cost'] * y_val
            
            profit_t += (lmp_val * q_val * dt) - (prod_cost_val + nl_cost_val + su_cost_val)
            
            results[f'q_{g}'].append(q_val)
            results[f'u_{g}'].append(u_val)
            
            # 计算加权平均报价
            total_q_bid = sum(Q_bid[g, t, n].X for n in range(NUM_SEGMENTS))
            if total_q_bid > 1e-6:
                avg_p_bid = sum(P_bid[g, t, n].X * Q_bid[g, t, n].X for n in range(NUM_SEGMENTS)) / total_q_bid
            else:
                avg_p_bid = 0
            results[f'p_bid_avg_{g}'].append(avg_p_bid)

        results['total_profit'].append(profit_t)
        for n in NODES:
            results[f'lmp_{n}'].append(lmp[n, t].X)

    df_results = pd.DataFrame(results)
    print("\n--- Results Summary (first 5 timesteps) ---")
    print(df_results.head())

    # --- 绘图 ---
    print("\nPlotting results...")
    
    # 1. 您的机组出力计划
    fig1, ax1 = plt.subplots(figsize=(15, 7))
    for g in OWN_GENS:
        ax1.plot(df_results['time'], df_results[f'q_{g}'], label=f'机组 {g} 出力')
    ax1.set_title('您公司机组的日前市场中标出力计划', fontsize=16)
    ax1.set_xlabel('时间')
    ax1.set_ylabel('出力 (MW)')
    ax1.legend()
    ax1.grid(True)
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()

    # 2. 节点电价 (LMP)
    fig2, ax2 = plt.subplots(figsize=(15, 7))
    for n in NODES:
        ax2.plot(df_results['time'], df_results[f'lmp_{n}'], label=f'节点 {n} LMP')
    ax2.set_title('各节点日前市场出清电价 (LMP)', fontsize=16)
    ax2.set_xlabel('时间')
    ax2.set_ylabel('价格 (元/MWh)')
    ax2.legend()
    ax2.grid(True)
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()
    
    # 3. 报价与LMP对比 (以节点4为例)
    fig3, ax3 = plt.subplots(figsize=(15, 7))
    ax3.plot(df_results['time'], df_results['lmp_N4'], label='节点4 LMP', color='black', linewidth=2, linestyle='--')
    for g in ['g_c1', 'g_c2']: # 节点4的机组
        ax3.plot(df_results['time'], df_results[f'p_bid_avg_{g}'], label=f'机组 {g} 平均报价')
    ax3.set_title('节点4机组平均报价 vs. 节点4 LMP', fontsize=16)
    ax3.set_xlabel('时间')
    ax3.set_ylabel('价格 (元/MWh)')
    ax3.legend()
    ax3.grid(True)
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()

else:
    print(f"\nOptimization failed with status: {model.status}")
    print("Model might be infeasible or unbounded. Computing IIS to find issues...")
    model.computeIIS()
    model.write("model_iis.ilp")
    print("IIS written to model_iis.ilp")

```
好的，作为电力市场和数学优化专家，我将遵照您的指示，基于您提供的数学优化模型和边界条件数据，进行对齐和简化，并输出一个更加具体、清晰且符合当前问题设定的数学优化模型。

---

### **模型对齐与简化分析**

在整合边界条件前，我们首先根据`<boundary_condition>`中的信息对通用模型进行简化：

1.  **机组简化**:
    *   **您的机组**: 您拥有3台机组，我们将明确其编号和所在节点。
        *   `g_c1` (燃煤, 300MW) @ 节点4
        *   `g_c2` (燃煤, 600MW) @ 节点4
        *   `g_g1` (燃气, 100MW) @ 节点5
    *   **其他机组**: 市场中的其他机组分为两类：
        *   **竞赛机组**: 4个对手，每个对手拥有与您完全相同的3台机组。他们的报价行为需要被预测（边界条件假设其与自身相同）。
        *   **非竞赛机组**: 35台机组，由机器人按成本加扰动报价。为简化模型，我们可以将其聚合为每个节点的等效供电曲线。

2.  **约束简化**:
    *   **爬坡/滑坡约束 (约束4)**: `<补充信息>`明确指出“不考虑机组爬坡率”，因此该约束可以移除。
    *   **最小开/停机时间约束 (约束5)**: `<补充信息>`明确指出“不考虑机组最小停机时间”、“不考虑机组最小连续运行时间”。同时，初始条件为“所有参赛机组都是初始开机、已开机时间很长”，这意味着在日前24小时的优化周期内，启动决策`y_{g,t}`和相关的最小开机时间约束基本不会被触发。为简化模型，我们可以移除此约束，但保留启停状态的基本逻辑关系。
    *   **断面约束 (约束13)**: 边界条件明确了6个断面，特别是断面4-5是关键。模型将明确包含这6个断面的潮流约束，并使用给定的PTDF值。

3.  **参数具体化**:
    *   **集合**: 集合$\mathcal{G}^{own}$, $\mathcal{I}$, $\mathcal{L}$等将被具体化。
    *   **参数**: 机组成本$C_{g,n}^{seg}$, 容量$Q_g^{max}$, 负荷$D_{i,t}$, 断面限值$F_l^{max}$, PTDF因子$PTDF_{l,i}$等都将使用边界条件中给出的具体数值。

---

### **对齐和简化后的数学优化模型**

以下是为您量身定制的、经过对齐和简化的交易策略数学优化模型：

### **1. 符号定义 (具体化)**

#### **集合与下标**

*   $\mathcal{T}$: 日前市场的时间点集合, $t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}^{own}$: 您公司拥有的机组集合, $g \in \mathcal{G}^{own} = \{g_{c1}, g_{c2}, g_{g1}\}$。
    *   $g_{c1}$: 您的300MW燃煤机组 (节点4)
    *   $g_{c2}$: 您的600MW燃煤机组 (节点4)
    *   $g_{g1}$: 您的100MW燃气机组 (节点5)
*   $\mathcal{G}^{other}$: 市场中其他所有机组的集合, $j \in \mathcal{G}^{other}$。
*   $\mathcal{G} = \mathcal{G}^{own} \cup \mathcal{G}^{other}$: 系统中所有机组的集合。
*   $\mathcal{N}_g$: 机组 $g$ 的出力成本分段集合, $n \in \mathcal{N}_g = \{1, 2, ..., 10\}$。
*   $\mathcal{I}$: 系统中的节点集合, $i \in \mathcal{I} = \{1, 2, 3, 4, 5\}$。
*   $\mathcal{L}$: 系统中的输电断面集合, $l \in \mathcal{L} = \{'1-2', '3-1', '4-1', '4-2', '4-3', '4-5'\}$。

#### **已知参数 (具体化)**

*   $P_{g,t}^{LT}, Q_{g,t}^{LT}$: 您公司机组 $g$ 在时段 $t$ 的中长期合约价格与电量 (若无则为0)。
*   $P_{g,t}^{RT}, Q_{g,t}^{RT}$: 您公司机组 $g$ 在时段 $t$ 的模拟实时市场价格与中标电量 (若无则为0)。
*   $C_{g,n}^{seg}, Q_{g,n}^{seg,max}$: 您公司机组 $g$ 第 $n$ 段的边际成本与容量上限 (根据`<机组信息>`表格确定)。
*   $C_g^{nl}, C_g^{su}$: 您公司机组 $g$ 的空载成本与启动成本 (根据`<机组信息>`表格确定)。
*   $Q_g^{eco,min}, Q_g^{max}$: 您公司机组 $g$ 的经济出力下限与最大技术出力。
    *   $Q_{g_{c1}}^{max}=300, Q_{g_{c2}}^{max}=600, Q_{g_{g1}}^{max}=100$。
*   $U_{g,0}=1, T_{g,0}^{on} \gg 0, T_{g,0}^{off}=0$: 所有机组的初始状态为长时间开机。
*   $C_{j,t}^{bid}$: 其他机组 $j$ 在时段 $t$ 的预测边际报价 (根据`<竞赛对手信息>`和`<机组信息>`确定)。（**多余**）
*   $Q_j^{max}$: 其他机组 $j$ 的最大出力。
*   $D_{i,t}$: 节点 $i$ 在时段 $t$ 的总负荷预测。$D_{i,t} = D_t^{comp} + 2 \cdot D_t^{comp}$，其中$D_t^{comp}$是`<负荷信息>`中给出的竞赛负荷值。
*   $F_l^{max}$: 断面 $l$ 的最大输电极限。$F_{4-5}^{max} = 600$ MW，其余断面为 $1000$ MW。
*   $PTDF_{l,i}$: 断面 $l$ 对节点 $i$ 的功率传输分布因子 (根据`<灵敏度信息>`表格确定)。
*   $Map(g)$: 机组 $g$ 所在的节点编号。$Map(g_{c1})=4, Map(g_{c2})=4, Map(g_{g1})=5$。
*   $\Delta t$: 每个时段的持续时间 (0.25小时)。

#### **优化变量**

*   $Q_{g,t,n}^{DA,bid}, P_{g,t,n}^{DA,bid}$: **(核心决策)** 您公司机组 $g$ 在时段 $t$ 为第 $n$ 段申报的电量与价格。
*   $u_{g,t}, y_{g,t}, z_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的开机、启动、停机状态 (二进制)。
*   $q_{g,t}$: 您公司机组 $g$ 在时段 $t$ 的计划出力 (MW)。

#### **中间变量**

*   $q_{g,t,n}$: 您公司机组 $g$ 在时段 $t$ 在第 $n$ 段的计划出力 (MW)。
*   $q_{j,t}$: 其他机组 $j$ 在时段 $t$ 的预测出力 (MW)。
*   $P_{i,t}^{DA,clear}$: 节点 $i$ 在时段 $t$ 的日前市场出清价格 (LMP)。
*   $Q_{g,t}^{DA,clear}$: 您公司机组 $g$ 在时段 $t$ 的日前市场出清电量 (MWh)。
*   $\lambda_t$: 系统在时段 $t$ 的能量价格 (系统边际价格)。
*   $\mu_{l,t}$: 断面 $l$ 在时段 $t$ 的阻塞价格 (影子价格)。

### **2. 约束条件 (简化后)**

#### **A. 您公司机组的运行与申报约束 (针对 $\forall g \in \mathcal{G}^{own}, \forall t \in \mathcal{T}$)**

1.  **启停状态关系**: $ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} $
2.  **启停互斥约束**: $ y_{g,t} + z_{g,t} \le 1 $
3.  **出力上下限约束**: $ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t} \le Q_g^{max} \cdot u_{g,t} $
4.  **总出力与分段出力关系**: $ q_{g,t} = \sum_{n=1}^{10} q_{g,t,n} $
5.  **分段出力上限约束**: $ 0 \le q_{g,t,n} \le Q_{g,n}^{seg,max} $
6.  **申报电量与机组容量一致性**: $ \sum_{n=1}^{10} Q_{g,t,n}^{DA,bid} = Q_g^{max} \cdot u_{g,t} $
7.  **申报价格限制**: $ -200 \le P_{g,t,n}^{DA,bid} \le 1000 $
8.  **申报价格单调非递减**: $ P_{g,t,n}^{DA,bid} \le P_{g,t,n+1}^{DA,bid} \quad \forall n \in \{1, ..., 9\} $

*(注：原约束4-爬坡滑坡 和 约束5-最小开停机时间 已根据补充信息移除)*

#### **B. 市场出清模拟约束 (针对 $\forall t \in \mathcal{T}$)**

9.  **系统功率平衡约束**:
    $$ \sum_{g \in \mathcal{G}^{own}} q_{g,t} + \sum_{j \in \mathcal{G}^{other}} q_{j,t} = \sum_{i \in \mathcal{I}} D_{i,t} $$
10. **其他机组出力约束**:
    $$ 0 \le q_{j,t} \le Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
11. **断面潮流约束**:
    $$ -F_l^{max} \le \sum_{i \in \mathcal{I}} PTDF_{l,i} \left( \sum_{g \in \mathcal{G}, Map(g)=i} q_{g,t} - D_{i,t} \right) \le F_l^{max} \quad \forall l \in \mathcal{L} $$
    *特别地，对于断面4-5 ($l='4-5'$)：*
    $$ -600 \le -0.99645 \times \left( q_{g_{g1},t} + \sum_{j \in \mathcal{G}^{other}, Map(j)=5} q_{j,t} - D_{5,t} \right) \le 600 $$
12. **节点边际电价(LMP)形成约束**:
    $$ P_{i,t}^{DA,clear} = \lambda_t - \sum_{l \in \mathcal{L}} \mu_{l,t} \cdot PTDF_{l,i} \quad \forall i \in \mathcal{I} $$
13. **KKT最优性条件关联约束 (需线性化)**:
    *   **对您公司机组**:
        $$ Q_{g,t}^{DA,clear} = q_{g,t} \cdot \Delta t $$
        $$ \text{if } P_{g,t,n-1}^{DA,bid} < P_{Map(g),t}^{DA,clear} \le P_{g,t,n}^{DA,bid} \text{, then } q_{g,t} = \sum_{k=1}^{n-1} Q_{g,t,k}^{DA,bid} + \alpha \cdot Q_{g,t,n}^{DA,bid} $$
    *   **对其他机组**:
        $$ \text{if } C_{j,t}^{bid} \le P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = Q_j^{max} \quad \forall j \in \mathcal{G}^{other} $$
        $$ \text{if } C_{j,t}^{bid} > P_{Map(j),t}^{DA,clear} \text{, then } q_{j,t} = 0 \quad \forall j \in \mathcal{G}^{other} $$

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
\Pi_{g,t}^{LT} + \Pi_{g,t}^{DA} + \Pi_{g,t}^{RT} - C_{g,t}^{prod}
\right]
$$

其中，各部分利润和成本定义如下：

*   **中长期合约差价结算收益 ($\Pi_{g,t}^{LT}$)**:
    $$ \Pi_{g,t}^{LT} = (P_{g,t}^{LT} - P_{Map(g),t}^{DA,clear}) \cdot Q_{g,t}^{LT} $$
*   **日前全量结算收益 ($\Pi_{g,t}^{DA}$)**:
    $$ \Pi_{g,t}^{DA} = P_{Map(g),t}^{DA,clear} \cdot (q_{g,t} \cdot \Delta t) $$
*   **实时差量结算 ($\Pi_{g,t}^{RT}$)**:
    $$ \Pi_{g,t}^{RT} = P_{g,t}^{RT} \cdot (q_{g,t} \cdot \Delta t - Q_{g,t}^{RT}) $$
*   **总发电成本 ($C_{g,t}^{prod}$)**:
    $$ C_{g,t}^{prod} = \left( \sum_{n=1}^{10} C_{g,n}^{seg} \cdot q_{g,t,n} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} $$

**Subject to:**

*   **约束 1-8**: 您公司机组的运行与申报约束。
*   **约束 9-13**: 市场出清模拟约束 (经过线性化处理)。
*   所有变量的类型和取值范围约束。

这个经过对齐和简化的模型现在更加贴合您所面临的具体问题，移除了不必要的复杂性，并用实际数据替换了通用符号，为后续的求解计算提供了清晰的框架。
好的，作为专注于电力市场和数学优化的专家，我将基于您提供的数学优化模型和详细的边界条件，为您编写一份完整、可执行的Python代码。

该代码将使用`gurobipy`库来构建和求解这个复杂的双层优化问题。我们将通过KKT条件和Big-M方法将市场出清的子问题线性化，并嵌入到发电公司的利润最大化主问题中。

---

### **优化模型的Python代码实现**

```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置绘图字体以支持中文
try:
    plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows/Linux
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
        node_map = {1:1, 2:2, 3:3, 4:1}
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
model.setParam('TimeLimit', 600) # 10分钟时间限制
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
    ax.stackplot(df_results['Time'], [df_results[f'q_{g}'] for g in OWN_GENS], labels=[f'机组 {g}' for g in OWN_GENS], alpha=0.8)
    ax.plot(df_results['Time'], df_results['Total_Generation'], color='k', linestyle='--', label='总出力')
    ax.set_ylabel('出力 (MW)')
    ax.set_title('您公司机组的最优计划出力')
    ax.legend()
    ax.grid(True)

    # 2. 节点电价图
    ax = axes[1]
    for i in NODES:
        ax.plot(df_results['Time'], df_results[f'lmp_{i}'], label=f'节点 {i} LMP')
    ax.set_ylabel('价格 (元/MWh)')
    ax.set_title('市场出清节点电价 (LMP)')
    ax.legend()
    ax.grid(True)

    # 3. 利润与成本图
    ax = axes[2]
    ax.plot(df_results['Time'], df_results['Total_Revenue'], label='总收入', color='green')
    ax.plot(df_results['Time'], df_results['Total_Cost'], label='总成本', color='red')
    ax.bar(df_results['Time'], df_results['Total_Profit'], label='时段利润', color='blue', alpha=0.5, width=0.8)
    ax.set_ylabel('金额 (元)')
    ax.set_title('公司整体收益情况')
    ax.legend()
    ax.grid(True)

    # 4. 申报价格 vs LMP (以g_c1为例)
    ax = axes[3]
    g_example = 'g_c1'
    node_example = own_gen_info[g_example]['node']
    
    avg_bid_price = [sum(own_gen_info[g_example]['seg_costs'][n] + markup[g_example, t, n].X for n in range(10))/10 for t in range(T)]
    min_bid_price = [own_gen_info[g_example]['seg_costs'][0] + markup[g_example, t, 0].X for t in range(T)]
    max_bid_price = [own_gen_info[g_example]['seg_costs'][9] + markup[g_example, t, 9].X for t in range(T)]
    
    ax.plot(df_results['Time'], df_results[f'lmp_{node_example}'], label=f'节点 {node_example} LMP', color='k', linestyle='--')
    ax.plot(df_results['Time'], min_bid_price, label=f'{g_example} 最低申报价格', color='cyan')
    ax.plot(df_results['Time'], max_bid_price, label=f'{g_example} 最高申报价格', color='magenta')
    ax.fill_between(df_results['Time'], min_bid_price, max_bid_price, color='purple', alpha=0.2, label='申报价格区间')
    ax.set_ylabel('价格 (元/MWh)')
    ax.set_title(f'机组 {g_example} 申报价格 vs 节点电价')
    ax.legend()
    ax.grid(True)

    # 设置X轴
    plt.xlabel('时间 (时:分)')
    xticks = range(0, T, T//8)
    xticklabels = [df_results['Time_str'][t] for t in xticks]
    plt.xticks(xticks, xticklabels, rotation=45)
    
    plt.tight_layout()
    plt.show()

elif model.status == GRB.INFEASIBLE:
    print("\n模型无解。请检查约束条件是否存在冲突。")
else:
    print(f"\n优化未成功，状态码: {model.status}")

```
