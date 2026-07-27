# gemini Final result
根据您的要求，我为您构建了基于随机规划（Stochastic Programming）的发电侧日前市场交易策略优化模型。该模型将您视为价格接受者，利用电价的分位数预测构建场景，并引入条件风险价值（CVaR）来管理下行风险。

由于您是价格接受者且已知节点电价预测，电网拓扑的灵敏度信息已隐含在节点电价的差异中（即节点4和节点5会有不同的电价预测序列），因此模型不需要包含全网潮流约束，而是专注于机组在特定节点价格下的最优响应。

以下是完整的数学优化模型：

### 1. 符号定义

#### **集合与下标**
*   $\mathcal{T}$: 调度时段集合，$t \in \mathcal{T} = \{1, 2, ..., 96\}$。
*   $\mathcal{G}$: 参赛者拥有的机组集合，$g \in \mathcal{G}$。
    *   包含：节点4的2台燃煤机组，节点5的1台燃气机组。
*   $\mathcal{N}_g$: 机组 $g$ 的成本分段集合，$n \in \mathcal{N}_g$。
*   $\mathcal{S}$: 电价预测场景集合，$s \in \mathcal{S} = \{1, 2, 3\}$。
    *   对应输入的25%、50%、75%分位数预测结果。

#### **已知参数 (输入数据)**
*   **市场与预测参数**
    *   $\pi_s$: 场景 $s$ 发生的概率（归一化，$\sum \pi_s = 1$）。
    *   $\lambda_{g,t,s}^{DA}$: 场景 $s$ 下，机组 $g$ 所在节点在时段 $t$ 的日前预测电价 (元/MWh)。
        *   注：节点4的机组使用节点4的预测价，节点5的机组使用节点5的预测价。
    *   $P_{g,t}^{LT}$: 机组 $g$ 在时段 $t$ 的中长期合约价格 (元/MWh)。
    *   $Q_{g,t}^{LT}$: 机组 $g$ 在时段 $t$ 的中长期合约电量 (MWh)。
    *   $\Delta t$: 时段长度 (0.25小时)。

*   **机组物理与成本参数**
    *   $C_{g,n}^{seg}$: 机组 $g$ 第 $n$ 段的边际成本 (元/MWh)。
    *   $Q_{g,n}^{seg,max}$: 机组 $g$ 第 $n$ 段的容量上限 (MW)。
    *   $C_g^{nl}$: 空载成本 (元/h)。
    *   $C_g^{su}$: 启动成本 (元/次)。
    *   $Q_g^{eco,min}$: 最小经济出力 (MW)。
    *   $Q_g^{max}$: 最大技术出力 (MW)。
    *   $R_g^{up}, R_g^{down}$: 向上/向下爬坡速率 (MW/15min)。
    *   $T_g^{on,min}, T_g^{off,min}$: 最小开/停机时间 (时段数)。
    *   $U_{g,0}, T_{g,0}^{on}, T_{g,0}^{off}$: 初始状态参数。

*   **风险偏好参数**
    *   $\beta$: 风险厌恶系数 ($\beta \in [0, 1]$)，0为风险中性，1为极度厌恶风险。
    *   $\alpha$: CVaR的置信水平 (例如 0.90 或 0.95)。

#### **优化变量 (决策变量)**
*   **第一阶段变量 (此处决定，不随场景变化)**
    *   $u_{g,t}$: 机组启停状态 (0/1)。
    *   $y_{g,t}$: 机组启动动作 (0/1)。
    *   $z_{g,t}$: 机组停机动作 (0/1)。
*   **第二阶段变量 (随场景变化)**
    *   $q_{g,t,s}$: 场景 $s$ 下机组 $g$ 在时段 $t$ 的中标出力 (MW)。
    *   $q_{g,t,n,s}$: 场景 $s$ 下机组 $g$ 在时段 $t$ 第 $n$ 段的出力 (MW)。
*   **风险计算辅助变量**
    *   $\zeta$: 风险价值 (VaR)，代表在置信水平 $\alpha$ 下的利润阈值。
    *   $\eta_s$: 场景 $s$ 下低于 VaR 的利润差额 (用于计算 CVaR)。

---

### 2. 约束条件

#### **机组运行逻辑约束 (第一阶段，场景无关)**
机组的启停状态必须在日前确定，不能随电价波动而实时改变（基于日前机组组合逻辑）。

1.  **状态逻辑**:
    $$ u_{g,t} - u_{g,t-1} = y_{g,t} - z_{g,t} \quad \forall g, t $$
2.  **启停互斥**:
    $$ y_{g,t} + z_{g,t} \le 1 \quad \forall g, t $$
3.  **最小开机时间**:
    $$ \sum_{\tau=t-T_g^{on,min}+1}^{t} u_{g,\tau} \ge T_g^{on,min} \cdot y_{g,t} \quad \forall g, t $$
4.  **最小停机时间**:
    $$ \sum_{\tau=t-T_g^{off,min}+1}^{t} (1 - u_{g,\tau}) \ge T_g^{off,min} \cdot z_{g,t} \quad \forall g, t $$

#### **机组物理约束 (第二阶段，场景相关)**
实际出力取决于当天的电价场景，因此出力变量带有场景下标 $s$。

5.  **出力上下限**:
    $$ Q_g^{eco,min} \cdot u_{g,t} \le q_{g,t,s} \le Q_g^{max} \cdot u_{g,t} \quad \forall g, t, s $$
6.  **爬坡约束**:
    $$ q_{g,t,s} - q_{g,t-1,s} \le R_g^{up} \cdot u_{g,t-1} + Q_g^{max} \cdot y_{g,t} \quad \forall g, t, s $$
    $$ q_{g,t-1,s} - q_{g,t,s} \le R_g^{down} \cdot u_{g,t} + Q_g^{max} \cdot z_{g,t} \quad \forall g, t, s $$
7.  **分段出力汇总**:
    $$ q_{g,t,s} = \sum_{n \in \mathcal{N}_g} q_{g,t,n,s} \quad \forall g, t, s $$
8.  **分段出力限制**:
    $$ 0 \le q_{g,t,n,s} \le Q_{g,n}^{seg,max} \quad \forall g, t, n, s $$

#### **CVaR 风险约束**
用于计算利润分布的左尾风险（下行风险）。

9.  **利润差额定义**:
    定义 $Profit_s$ 为场景 $s$ 下的总利润（计算公式见目标函数分析）。
    $$ \eta_s \ge \zeta - Profit_s \quad \forall s $$
    $$ \eta_s \ge 0 \quad \forall s $$

---

### 3. 目标函数分析

目标是最大化 **风险调整后的总收益**。这由两部分组成：期望收益和条件风险价值(CVaR)。

#### **3.1 场景 $s$ 下的利润计算 ($Profit_s$)**

$$
Profit_s = \sum_{t \in \mathcal{T}} \sum_{g \in \mathcal{G}} \left( R_{g,t,s}^{Energy} + R_{g,t,s}^{LT} - C_{g,t,s}^{Gen} \right)
$$

1.  **日前现货市场售电收入 ($R_{g,t,s}^{Energy}$)**:
    $$ R_{g,t,s}^{Energy} = \lambda_{g,t,s}^{DA} \cdot (q_{g,t,s} \cdot \Delta t) $$
    *含义：机组在特定价格场景下中标电量的收入。*

2.  **中长期合约差价结算 ($R_{g,t,s}^{LT}$)**:
    $$ R_{g,t,s}^{LT} = (P_{g,t}^{LT} - \lambda_{g,t,s}^{DA}) \cdot Q_{g,t}^{LT} $$
    *含义：合约电量按合约价与日前价之差进行结算（差价合约机制）。*

3.  **发电成本 ($C_{g,t,s}^{Gen}$)**:
    $$ C_{g,t,s}^{Gen} = \left( \sum_{n \in \mathcal{N}_g} C_{g,n}^{seg} \cdot q_{g,t,n,s} \right) \cdot \Delta t + C_g^{nl} \cdot u_{g,t} \cdot \Delta t + C_g^{su} \cdot y_{g,t} $$
    *含义：包含煤耗/气耗变动成本、空载成本和启动成本。注意启动成本和空载成本由第一阶段变量决定，但在所有场景中都会发生。*

#### **3.2 目标函数构成**

我们采用均值-CVaR模型：
$$ \max \quad (1 - \beta) \cdot \mathbb{E}[Profit] + \beta \cdot CVaR_\alpha $$

其中：
*   **期望利润 ($\mathbb{E}[Profit]$)**:
    $$ \mathbb{E}[Profit] = \sum_{s \in \mathcal{S}} \pi_s \cdot Profit_s $$
*   **条件风险价值 ($CVaR_\alpha$)**:
    $$ CVaR_\alpha = \zeta - \frac{1}{1-\alpha} \sum_{s \in \mathcal{S}} \pi_s \cdot \eta_s $$
    *含义：在最坏的 $(1-\alpha)$ 概率情况下，预期的平均利润值。最大化此项意味着提升最差情况下的收益底线。*

#### **3.3 最终优化模型**

$$
\max_{u, y, z, q, \zeta, \eta} \quad (1 - \beta) \sum_{s \in \mathcal{S}} \pi_s Profit_s + \beta \left( \zeta - \frac{1}{1-\alpha} \sum_{s \in \mathcal{S}} \pi_s \eta_s \right)
$$

**Subject to:**
Constraints (1) - (9) defined above.

---
**模型输出说明：**
求解此模型后，您将获得：
1.  **最优机组组合 ($u_{g,t}$)**: 无论电价如何波动，机组在哪些时段必须开机。
2.  **最优预期出力 ($q_{g,t,s}$)**: 在不同电价预测场景下的理想出力。
3.  **报价策略指导**: 根据 $q_{g,t,s}$ 与 $\lambda_{g,t,s}^{DA}$ 的对应关系，您可以构建阶梯报价曲线。例如，如果模型显示在价格为300元时出力300MW，在价格为400元时出力600MW，则您的报价策略应在300-400元区间增加出力申报。
# gpt Final result
1. 符号定义

- 集合与下标
  - 时间集合：$\mathcal{T}=\{1,\dots,96\}$（15分钟时段，$\Delta t=0.25$小时）
  - 机组集合（本队资产）：$\mathcal{G}$，包含节点4两台燃煤机组与节点5一台燃气机组
  - 分段集合：$\mathcal{N}_g=\{1,\dots,N^{seg}_g\}$，机组$g$的成本分段（最多10段）
  - 情景集合（电价不确定性）：$\mathcal{S}=\{\text{p25},\text{p50},\text{p75}\}$
  - 节点集合（本队节点）：$\mathcal{N}=\{4,5\}$
  - 下标：$g\in\mathcal{G}$，$t\in\mathcal{T}$，$n\in\mathcal{N}_g$，$s\in\mathcal{S}$

- 已知参数（输入数据）
  - 市场与风险参数
    - $P^{DA}_{n,t,s}$：节点$n$在时段$t$、情景$s$的日前节点电价（元/MWh），取自25%、50%、75%分位预测
    - $\pi_s$：情景$s$的概率，$\sum_{s\in\mathcal{S}}\pi_s=1$
    - $\alpha$：CVaR置信水平（如0.9或0.95）
    - $\rho\ge 0$：风险厌恶系数（对下行风险的惩罚权重）
  - 中长期合约参数
    - $P^{LT}_{g,t}$：机组$g$在$t$的合约价格（元/MWh）
    - $Q^{LT}_{g,t}$：机组$g$在$t$的合约电量（MW，结算按$\Delta t$计）
  - 成本与能力参数（单位为小时或MW一致）
    - $C^{seg}_{g,n}$：机组$g$第$n$段的边际成本（元/MWh）
    - $Q^{seg,max}_{g,n}$：机组$g$第$n$段的最大可供出力（MW）
    - $C^{nl}_g$：机组$g$空载成本（元/h）
    - $C^{su}_g$：机组$g$启动成本（元/次）
    - $Q^{eco,min}_g$：机组$g$经济最小出力（MW）
    - $Q^{max}_g$：机组$g$最大技术出力（MW）
    - $R^{up}_g,R^{down}_g$：机组$g$爬坡/下坡约束（MW/时段）
    - $T^{on,min}_g,T^{off,min}_g$：机组$g$最小开/停机时间（时段）
    - $U_{g,0}\in\{0,1\}$：机组$g$在$t=0$的开机状态
    - $T^{on}_{g,0},T^{off}_{g,0}$：机组$g$在$t=0$的已连续开机/停机时长（时段）
    - $q_{g,0}$：机组$g$在$t=0$的初始出力（MW）
  - 机组-节点映射
    - $\text{node}(g)\in\{4,5\}$：机组$g$所在节点（本队燃煤机组位于节点4，燃气机组位于节点5）
  - 其它
    - $\Delta t=0.25$ 小时
    - 价格下界常数：$\underline{P}=-200$ 元/MWh，用于分段边界

- 优化变量（决策变量）
  - 一阶段（此时点做出的投标与开停机决策，跨情景非预期性）
    - $u_{g,t}\in\{0,1\}$：机组$g$在$t$的开机状态
    - $y_{g,t}\in\{0,1\}$：机组$g$在$t$的启动决策
    - $z_{g,t}\in\{0,1\}$：机组$g$在$t$的停机决策
    - $Q^{DA,bid}_{g,t,n}\ge 0$：机组$g$在$t$第$n$段的申报电量（MW）
    - $P^{DA,bid}_{g,t,n}$：机组$g$在$t$第$n$段的申报价格（元/MWh）
  - 二阶段（电价实现后与出清结果相关的变量，随情景$s$变化）
    - $\delta_{g,t,n,s}\in\{0,1\}$：若情景$s$下$t$时段的节点电价落在第$n$段边界内，则为1
    - $Q^{DA,clear}_{g,t,s}\ge 0$：情景$s$下机组$g$在$t$的日前出清电量（MW）
    - $q_{g,t,s}\ge 0$：情景$s$下机组$g$在$t$的实际出力（MW）
    - $q_{g,t,n,s}\ge 0$：情景$s$下机组$g$在$t$第$n$段的实际出力（MW）
    - $\Pi_s$：情景$s$下的总利润（元）
    - $\eta$：CVaR辅助变量（VaR近似，元）
    - $\xi_s\ge 0$：CVaR超额损失变量（元）

- 中间变量（辅助表达）
  - $P^{DA,bid}_{g,t,0}=\underline{P}$（用于分段下界）
  - 损失定义：$L_s=-\Pi_s$（元），在约束中以内嵌形式体现

2. 约束条件

- 机组运行逻辑与物理约束（跨情景非预期性约束：$u,y,z$对所有$s$通用）
  1) 启停状态关系（$\forall g,t$）
     $$
     u_{g,t}-u_{g,t-1}=y_{g,t}-z_{g,t}
     $$
     并结合初值$u_{g,0}=U_{g,0}$。
  2) 启停互斥（$\forall g,t$）
     $$
     y_{g,t}+z_{g,t}\le 1
     $$
  3) 最小开机/停机时间（$\forall g,t$）
     $$
     \sum_{\tau=t-T^{on,min}_g+1}^{t} u_{g,\tau}\ge T^{on,min}_g\,y_{g,t},\quad
     \sum_{\tau=t-T^{off,min}_g+1}^{t} (1-u_{g,\tau})\ge T^{off,min}_g\,z_{g,t}
     $$
     并结合初值$T^{on}_{g,0},T^{off}_{g,0}$进行边界处理。
  4) 出力上下限（对每个情景，$\forall g,t,s$）
     $$
     Q^{eco,min}_g\,u_{g,t}\le q_{g,t,s}\le Q^{max}_g\,u_{g,t}
     $$
  5) 爬坡/下坡（对每个情景，$\forall g,t\ge 2,s$；对$t=1$用$q_{g,0}$）
     $$
     q_{g,t,s}-q_{g,t-1,s}\le R^{up}_g\,u_{g,t-1}+Q^{max}_g\,y_{g,t}
     $$
     $$
     q_{g,t-1,s}-q_{g,t,s}\le R^{down}_g\,u_{g,t}+Q^{max}_g\,z_{g,t}
     $$

- 分段出力与成本分段（对每个情景）
  6) 总出力与分段出力（$\forall g,t,s$）
     $$
     q_{g,t,s}=\sum_{n\in\mathcal{N}_g} q_{g,t,n,s}
     $$
  7) 分段出力上限（$\forall g,t,n,s$）
     $$
     0\le q_{g,t,n,s}\le Q^{seg,max}_{g,n}
     $$

- 日前市场申报（投标）约束（跨情景非预期性）
  8) 申报电量与机组容量一致性（$\forall g,t$）
     $$
     \sum_{n\in\mathcal{N}_g} Q^{DA,bid}_{g,t,n}=Q^{max}_g\,u_{g,t}
     $$
  9) 申报电量分段上限（$\forall g,t,n$）
     $$
     0\le Q^{DA,bid}_{g,t,n}\le Q^{seg,max}_{g,n}
     $$
  10) 申报价格边界与单调性（$\forall g,t,n$）
      $$
      -200\le P^{DA,bid}_{g,t,n}\le 1000,\qquad
      P^{DA,bid}_{g,t,n}\le P^{DA,bid}_{g,t,n+1}
      $$
  11) 成本曲线一致（成本导向投标，$\forall g,t,n$）
      $$
      P^{DA,bid}_{g,t,n}=C^{seg}_{g,n}
      $$

- 出清结果与投标的关系（电价外生、随情景变化）
  12) 分段选择唯一性（$\forall g,t,s$）
      $$
      \sum_{n\in\mathcal{N}_g}\delta_{g,t,n,s}=1,\qquad \delta_{g,t,n,s}\in\{0,1\}
      $$
  13) 出清价格落入所选分段边界（$\forall g,t,s,n$；令$P^{DA,bid}_{g,t,0}=\underline{P}$）
      $$
      P^{DA,bid}_{g,t,n-1}\cdot \delta_{g,t,n,s}\le P^{DA}_{\text{node}(g),t,s}\cdot \delta_{g,t,n,s}\le P^{DA,bid}_{g,t,n}\cdot \delta_{g,t,n,s}
      $$
  14) 出清电量的台阶函数（$\forall g,t,s$）
      $$
      Q^{DA,clear}_{g,t,s}=\sum_{n=1}^{|\mathcal{N}_g|}\delta_{g,t,n,s}\left(\sum_{k=1}^n Q^{DA,bid}_{g,t,k}\right)
      $$
  15) 出清电量与实际出力一致（无实时市场，$\forall g,t,s$）
      $$
      q_{g,t,s}=Q^{DA,clear}_{g,t,s}
      $$

- 情景利润与CVaR下行风险建模
  16) 情景利润定义（$\forall s$；收入按$\Delta t$结算）
      $$
      \Pi_s=\sum_{t\in\mathcal{T}}\sum_{g\in\mathcal{G}}
      \Big[
        (P^{LT}_{g,t}-P^{DA}_{\text{node}(g),t,s})\,Q^{LT}_{g,t}\,\Delta t
        + P^{DA}_{\text{node}(g),t,s}\,Q^{DA,clear}_{g,t,s}\,\Delta t
        - \big( \sum_{n\in\mathcal{N}_g} C^{seg}_{g,n}\,q_{g,t,n,s}\,\Delta t + C^{nl}_g\,u_{g,t}\,\Delta t + C^{su}_g\,y_{g,t} \big)
      \Big]
      $$
  17) CVaR（下行风险，对损失$L_s=-\Pi_s$，$\forall s$）
      $$
      \xi_s\ge -\Pi_s-\eta,\quad \xi_s\ge 0
      $$

- 变量取值域
  18) $u_{g,t},y_{g,t},z_{g,t},\delta_{g,t,n,s}\in\{0,1\}$
  19) $Q^{DA,bid}_{g,t,n},Q^{DA,clear}_{g,t,s},q_{g,t,s},q_{g,t,n,s}\ge 0$；$P^{DA,bid}_{g,t,n}$自由变量（由约束11确定）

说明：
- 节点电价$P^{DA}_{n,t,s}$为外生输入，已体现电网拓扑（如4-5支路600MW易阻塞）对节点4与节点5价格分化的影响；本策略作为价格接受者不内生化市场出清与潮流。
- 若担心因$u_{g,t}=1$而在某些情景下$Q^{eco,min}_g$无法出清导致不可行，模型会在一阶段通过$u_{g,t}$选择避免该风险；也可在投标中将经济最小出力对应分段报告较低价格以提高必中性（此处由约束11固定为成本，可在实务中通过分段结构实现）。

3. 目标函数分析

- 目标：在考虑下行风险（CVaR）的前提下最大化风险调整后的期望利润
  $$
  \max \;\; \sum_{s\in\mathcal{S}}\pi_s\,\Pi_s \;-\; \rho\left( \eta+\frac{1}{1-\alpha}\sum_{s\in\mathcal{S}}\pi_s\,\xi_s \right)
  $$

- 构成项与经济含义（对应情景$s$下的$\Pi_s$逐时累计）：
  - 中长期合约差价结算收益：
    $$
    \sum_{t,g} (P^{LT}_{g,t}-P^{DA}_{\text{node}(g),t,s})\,Q^{LT}_{g,t}\,\Delta t
    $$
    反映合约价与节点日前价的差额对约定电量的金融结算。
  - 日前电能量销售收入（全量按节点价结算）：
    $$
    \sum_{t,g} P^{DA}_{\text{node}(g),t,s}\,Q^{DA,clear}_{g,t,s}\,\Delta t
    $$
  - 发电成本（变动成本+空载成本+启动成本）：
    $$
    \sum_{t,g}\left( \sum_{n} C^{seg}_{g,n}\,q_{g,t,n,s}\,\Delta t + C^{nl}_g\,u_{g,t}\,\Delta t + C^{su}_g\,y_{g,t} \right)
    $$
  - 下行风险（CVaR）项：
    $$
    \eta+\frac{1}{1-\alpha}\sum_{s}\pi_s\,\xi_s
    $$
    表示利润分布最坏$1-\alpha$尾部的期望损失；$\rho$越大越保守。

该模型是两阶段（投标与开停机为一阶段、出清与发电为二阶段）、情景驱动（节点电价外生）的混合整数线性规划（MILP）。它在严格执行成本曲线投标与机组物理约束的同时，通过CVaR对电价不确定性导致的利润下行风险进行量化与内生权衡，适用于本队（节点4两台燃煤、节点5一台燃气）的利润最大化风险对冲策略设计。
```json
{
    "input_structure": {
        "time_periods": {
            "type": "int",
            "desc": "调度时段总数 T (例如 96)",
            "is_nested": False
        },
        "time_step": {
            "type": "float",
            "desc": "时段长度 Δt (例如 0.25 小时)",
            "is_nested": False
        },
        "scenarios": {
            "type": "list[str]",
            "desc": "电价预测场景集合 S (例如 ['s1', 's2', 's3'])",
            "is_nested": False
        },
        "scenario_probabilities": {
            "type": "dict[str, float]",
            "desc": "场景发生的概率 π_s，key为场景ID，value为概率",
            "is_nested": False
        },
        "risk_parameters": {
            "type": "dict[str, float]",
            "desc": "风险偏好参数",
            "is_nested": True,
            "nested_structure": {
                "beta": {"type": "float", "desc": "风险厌恶系数 β (0-1)", "is_nested": False},
                "alpha": {"type": "float", "desc": "CVaR置信水平 α (例如 0.95)", "is_nested": False}
            }
        },
        "unit_ids": {
            "type": "list[str]",
            "desc": "机组编号集合 G",
            "is_nested": False
        },
        "unit_parameters": {
            "type": "dict[str, dict]",
            "desc": "机组物理与成本参数，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "node_id": {"type": "str", "desc": "机组所在节点编号 (用于索引电价)", "is_nested": False},
                "eco_min_output": {"type": "float", "desc": "最小经济出力 Q_g^{eco,min} (MW)", "is_nested": False},
                "max_output": {"type": "float", "desc": "最大技术出力 Q_g^{max} (MW)", "is_nested": False},
                "ramp_up_rate": {"type": "float", "desc": "向上爬坡速率 R_g^{up} (MW/dt)", "is_nested": False},
                "ramp_down_rate": {"type": "float", "desc": "向下爬坡速率 R_g^{down} (MW/dt)", "is_nested": False},
                "min_on_time": {"type": "int", "desc": "最小开机时间 T_g^{on,min} (时段数)", "is_nested": False},
                "min_off_time": {"type": "int", "desc": "最小停机时间 T_g^{off,min} (时段数)", "is_nested": False},
                "no_load_cost": {"type": "float", "desc": "空载成本 C_g^{nl} (元/h)", "is_nested": False},
                "startup_cost": {"type": "float", "desc": "启动成本 C_g^{su} (元/次)", "is_nested": False},
                "initial_status": {"type": "int", "desc": "初始开停状态 U_{g,0} (0/1)", "is_nested": False},
                "initial_on_time": {"type": "int", "desc": "初始已连续开机时间 T_{g,0}^{on}", "is_nested": False},
                "initial_off_time": {"type": "int", "desc": "初始已连续停机时间 T_{g,0}^{off}", "is_nested": False},
                "cost_segments": {
                    "type": "list[dict]",
                    "desc": "分段边际成本数据",
                    "is_nested": True,
                    "nested_structure": {
                        "segment_max_capacity": {"type": "float", "desc": "该段容量上限 Q_{g,n}^{seg,max}", "is_nested": False},
                        "marginal_cost": {"type": "float", "desc": "该段边际成本 C_{g,n}^{seg}", "is_nested": False}
                    }
                }
            }
        },
        "contract_data": {
            "type": "dict[str, dict]",
            "desc": "中长期合约数据，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "price_LT": {"type": "list[float]", "desc": "中长期合约价格序列 P_{g,t}^{LT} (长度为T)", "is_nested": False},
                "quantity_LT": {"type": "list[float]", "desc": "中长期合约电量序列 Q_{g,t}^{LT} (长度为T)", "is_nested": False}
            }
        },
        "node_price_forecasts": {
            "type": "dict[str, dict[str, list[float]]]",
            "desc": "节点电价预测 λ_{g,t,s}^{DA}。第一层key为场景ID，第二层key为节点ID，value为电价列表(长度T)",
            "is_nested": False
        }
    },
    "output_structure": {
        "unit_commitment_plan": {
            "type": "dict[str, dict]",
            "desc": "第一阶段决策：机组启停计划 (场景无关)，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "status": {"type": "list[int]", "desc": "机组状态 u_{g,t} (0/1)", "is_nested": False},
                "startup": {"type": "list[int]", "desc": "启动动作 y_{g,t} (0/1)", "is_nested": False},
                "shutdown": {"type": "list[int]", "desc": "停机动作 z_{g,t} (0/1)", "is_nested": False}
            }
        },
        "scenario_dispatch_results": {
            "type": "dict[str, dict[str, list[float]]]",
            "desc": "第二阶段决策：各场景下的机组出力 q_{g,t,s}。第一层key为场景ID，第二层key为机组ID，value为出力序列(MW)",
            "is_nested": False
        },
        "risk_metrics": {
            "type": "dict[str, float]",
            "desc": "风险相关计算结果",
            "is_nested": True,
            "nested_structure": {
                "VaR": {"type": "float", "desc": "风险价值 ζ (Value at Risk)", "is_nested": False},
                "CVaR_value": {"type": "float", "desc": "条件风险价值 (目标函数中的CVaR项)", "is_nested": False}
            }
        },
        "financial_summary": {
            "type": "dict[str, float]",
            "desc": "财务指标汇总",
            "is_nested": True,
            "nested_structure": {
                "objective_value": {"type": "float", "desc": "目标函数最优值 (风险调整后收益)", "is_nested": False},
                "expected_profit": {"type": "float", "desc": "期望总利润 E[Profit]", "is_nested": False}
            }
        },
        "scenario_details": {
            "type": "dict[str, dict]",
            "desc": "各场景详细财务数据，key为场景ID",
            "is_nested": True,
            "nested_structure": {
                "total_profit": {"type": "float", "desc": "该场景下的总利润 Profit_s", "is_nested": False},
                "profit_shortfall": {"type": "float", "desc": "低于VaR的差额 η_s", "is_nested": False}
            }
        }
    }
}
```
```json
{
    "input_structure": {
        "time_periods": {
            "type": "int",
            "desc": "调度时段总数 T (例如 96)",
            "is_nested": False
        },
        "time_step": {
            "type": "float",
            "desc": "时段长度 Δt (例如 0.25 小时)",
            "is_nested": False
        },
        "scenarios": {
            "type": "list[str]",
            "desc": "电价预测场景集合 S (例如 ['s1', 's2', 's3'])",
            "is_nested": False
        },
        "scenario_probabilities": {
            "type": "dict[str, float]",
            "desc": "场景发生的概率 π_s，key为场景ID，value为概率",
            "is_nested": False
        },
        "risk_parameters": {
            "type": "dict[str, float]",
            "desc": "风险偏好参数",
            "is_nested": True,
            "nested_structure": {
                "beta": {"type": "float", "desc": "风险厌恶系数 β (0-1)", "is_nested": False},
                "alpha": {"type": "float", "desc": "CVaR置信水平 α (例如 0.95)", "is_nested": False}
            }
        },
        "unit_ids": {
            "type": "list[str]",
            "desc": "机组编号集合 G",
            "is_nested": False
        },
        "unit_parameters": {
            "type": "dict[str, dict]",
            "desc": "机组物理与成本参数，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "node_id": {"type": "str", "desc": "机组所在节点编号 (用于索引电价)", "is_nested": False},
                "eco_min_output": {"type": "float", "desc": "最小经济出力 Q_g^{eco,min} (MW)", "is_nested": False},
                "max_output": {"type": "float", "desc": "最大技术出力 Q_g^{max} (MW)", "is_nested": False},
                "ramp_up_rate": {"type": "float", "desc": "向上爬坡速率 R_g^{up} (MW/dt)", "is_nested": False},
                "ramp_down_rate": {"type": "float", "desc": "向下爬坡速率 R_g^{down} (MW/dt)", "is_nested": False},
                "min_on_time": {"type": "int", "desc": "最小开机时间 T_g^{on,min} (时段数)", "is_nested": False},
                "min_off_time": {"type": "int", "desc": "最小停机时间 T_g^{off,min} (时段数)", "is_nested": False},
                "no_load_cost": {"type": "float", "desc": "空载成本 C_g^{nl} (元/h)", "is_nested": False},
                "startup_cost": {"type": "float", "desc": "启动成本 C_g^{su} (元/次)", "is_nested": False},
                "initial_status": {"type": "int", "desc": "初始开停状态 U_{g,0} (0/1)", "is_nested": False},
                "initial_on_time": {"type": "int", "desc": "初始已连续开机时间 T_{g,0}^{on}", "is_nested": False},
                "initial_off_time": {"type": "int", "desc": "初始已连续停机时间 T_{g,0}^{off}", "is_nested": False},
                "cost_segments": {
                    "type": "list[dict]",
                    "desc": "分段边际成本数据",
                    "is_nested": True,
                    "nested_structure": {
                        "segment_max_capacity": {"type": "float", "desc": "该段容量上限 Q_{g,n}^{seg,max}", "is_nested": False},
                        "marginal_cost": {"type": "float", "desc": "该段边际成本 C_{g,n}^{seg}", "is_nested": False}
                    }
                }
            }
        },
        "contract_data": {
            "type": "dict[str, dict]",
            "desc": "中长期合约数据，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "price_LT": {"type": "list[float]", "desc": "中长期合约价格序列 P_{g,t}^{LT} (长度为T)", "is_nested": False},
                "quantity_LT": {"type": "list[float]", "desc": "中长期合约电量序列 Q_{g,t}^{LT} (长度为T)", "is_nested": False}
            }
        },
        "node_price_forecasts": {
            "type": "dict[str, dict[str, list[float]]]",
            "desc": "节点电价预测 λ_{g,t,s}^{DA}。第一层key为场景ID，第二层key为节点ID，value为电价列表(长度T)",
            "is_nested": False
        }
    },
    "output_structure": {
        "unit_commitment_plan": {
            "type": "dict[str, dict]",
            "desc": "第一阶段决策：机组启停计划 (场景无关)，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "status": {"type": "list[int]", "desc": "机组状态 u_{g,t} (0/1)", "is_nested": False},
                "startup": {"type": "list[int]", "desc": "启动动作 y_{g,t} (0/1)", "is_nested": False},
                "shutdown": {"type": "list[int]", "desc": "停机动作 z_{g,t} (0/1)", "is_nested": False}
            }
        },
        "scenario_dispatch_results": {
            "type": "dict[str, dict[str, list[float]]]",
            "desc": "第二阶段决策：各场景下的机组出力 q_{g,t,s}。第一层key为场景ID，第二层key为机组ID，value为出力序列(MW)",
            "is_nested": False
        },
        "risk_metrics": {
            "type": "dict[str, float]",
            "desc": "风险相关计算结果",
            "is_nested": True,
            "nested_structure": {
                "VaR": {"type": "float", "desc": "风险价值 ζ (Value at Risk)", "is_nested": False},
                "CVaR_value": {"type": "float", "desc": "条件风险价值 (目标函数中的CVaR项)", "is_nested": False}
            }
        },
        "financial_summary": {
            "type": "dict[str, float]",
            "desc": "财务指标汇总",
            "is_nested": True,
            "nested_structure": {
                "objective_value": {"type": "float", "desc": "目标函数最优值 (风险调整后收益)", "is_nested": False},
                "expected_profit": {"type": "float", "desc": "期望总利润 E[Profit]", "is_nested": False}
            }
        },
        "scenario_details": {
            "type": "dict[str, dict]",
            "desc": "各场景详细财务数据，key为场景ID",
            "is_nested": True,
            "nested_structure": {
                "total_profit": {"type": "float", "desc": "该场景下的总利润 Profit_s", "is_nested": False},
                "profit_shortfall": {"type": "float", "desc": "低于VaR的差额 η_s", "is_nested": False}
            }
        }
    }
}
```
```json
{
    "input_structure": {
        "time_periods": {
            "type": "int",
            "desc": "调度时段总数 T (例如 96)",
            "is_nested": False
        },
        "time_step": {
            "type": "float",
            "desc": "时段长度 Δt (例如 0.25 小时)",
            "is_nested": False
        },
        "scenarios": {
            "type": "list[str]",
            "desc": "电价预测场景集合 S (例如 ['s1', 's2', 's3'])",
            "is_nested": False
        },
        "scenario_probabilities": {
            "type": "dict[str, float]",
            "desc": "场景发生的概率 π_s，key为场景ID，value为概率",
            "is_nested": False
        },
        "risk_parameters": {
            "type": "dict[str, float]",
            "desc": "风险偏好参数",
            "is_nested": True,
            "nested_structure": {
                "beta": {"type": "float", "desc": "风险厌恶系数 β (0-1)", "is_nested": False},
                "alpha": {"type": "float", "desc": "CVaR置信水平 α (例如 0.95)", "is_nested": False}
            }
        },
        "unit_ids": {
            "type": "list[str]",
            "desc": "机组编号集合 G",
            "is_nested": False
        },
        "unit_parameters": {
            "type": "dict[str, dict]",
            "desc": "机组物理与成本参数，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "node_id": {"type": "str", "desc": "机组所在节点编号 (用于索引电价)", "is_nested": False},
                "eco_min_output": {"type": "float", "desc": "最小经济出力 Q_g^{eco,min} (MW)", "is_nested": False},
                "max_output": {"type": "float", "desc": "最大技术出力 Q_g^{max} (MW)", "is_nested": False},
                "ramp_up_rate": {"type": "float", "desc": "向上爬坡速率 R_g^{up} (MW/dt)", "is_nested": False},
                "ramp_down_rate": {"type": "float", "desc": "向下爬坡速率 R_g^{down} (MW/dt)", "is_nested": False},
                "min_on_time": {"type": "int", "desc": "最小开机时间 T_g^{on,min} (时段数)", "is_nested": False},
                "min_off_time": {"type": "int", "desc": "最小停机时间 T_g^{off,min} (时段数)", "is_nested": False},
                "no_load_cost": {"type": "float", "desc": "空载成本 C_g^{nl} (元/h)", "is_nested": False},
                "startup_cost": {"type": "float", "desc": "启动成本 C_g^{su} (元/次)", "is_nested": False},
                "initial_status": {"type": "int", "desc": "初始开停状态 U_{g,0} (0/1)", "is_nested": False},
                "initial_on_time": {"type": "int", "desc": "初始已连续开机时间 T_{g,0}^{on}", "is_nested": False},
                "initial_off_time": {"type": "int", "desc": "初始已连续停机时间 T_{g,0}^{off}", "is_nested": False},
                "cost_segments": {
                    "type": "list[dict]",
                    "desc": "分段边际成本数据",
                    "is_nested": True,
                    "nested_structure": {
                        "segment_max_capacity": {"type": "float", "desc": "该段容量上限 Q_{g,n}^{seg,max}", "is_nested": False},
                        "marginal_cost": {"type": "float", "desc": "该段边际成本 C_{g,n}^{seg}", "is_nested": False}
                    }
                }
            }
        },
        "contract_data": {
            "type": "dict[str, dict]",
            "desc": "中长期合约数据，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "price_LT": {"type": "list[float]", "desc": "中长期合约价格序列 P_{g,t}^{LT} (长度为T)", "is_nested": False},
                "quantity_LT": {"type": "list[float]", "desc": "中长期合约电量序列 Q_{g,t}^{LT} (长度为T)", "is_nested": False}
            }
        },
        "node_price_forecasts": {
            "type": "dict[str, dict[str, list[float]]]",
            "desc": "节点电价预测 λ_{g,t,s}^{DA}。第一层key为场景ID，第二层key为节点ID，value为电价列表(长度T)",
            "is_nested": False
        }
    },
    "output_structure": {
        "unit_commitment_plan": {
            "type": "dict[str, dict]",
            "desc": "第一阶段决策：机组启停计划 (场景无关)，key为机组ID",
            "is_nested": True,
            "nested_structure": {
                "status": {"type": "list[int]", "desc": "机组状态 u_{g,t} (0/1)", "is_nested": False},
                "startup": {"type": "list[int]", "desc": "启动动作 y_{g,t} (0/1)", "is_nested": False},
                "shutdown": {"type": "list[int]", "desc": "停机动作 z_{g,t} (0/1)", "is_nested": False}
            }
        },
        "scenario_dispatch_results": {
            "type": "dict[str, dict[str, list[float]]]",
            "desc": "第二阶段决策：各场景下的机组出力 q_{g,t,s}。第一层key为场景ID，第二层key为机组ID，value为出力序列(MW)",
            "is_nested": False
        },
        "risk_metrics": {
            "type": "dict[str, float]",
            "desc": "风险相关计算结果",
            "is_nested": True,
            "nested_structure": {
                "VaR": {"type": "float", "desc": "风险价值 ζ (Value at Risk)", "is_nested": False},
                "CVaR_value": {"type": "float", "desc": "条件风险价值 (目标函数中的CVaR项)", "is_nested": False}
            }
        },
        "financial_summary": {
            "type": "dict[str, float]",
            "desc": "财务指标汇总",
            "is_nested": True,
            "nested_structure": {
                "objective_value": {"type": "float", "desc": "目标函数最优值 (风险调整后收益)", "is_nested": False},
                "expected_profit": {"type": "float", "desc": "期望总利润 E[Profit]", "is_nested": False}
            }
        },
        "scenario_details": {
            "type": "dict[str, dict]",
            "desc": "各场景详细财务数据，key为场景ID",
            "is_nested": True,
            "nested_structure": {
                "total_profit": {"type": "float", "desc": "该场景下的总利润 Profit_s", "is_nested": False},
                "profit_shortfall": {"type": "float", "desc": "低于VaR的差额 η_s", "is_nested": False}
            }
        }
    }
}
```

提取的JSON字符串:
{
    "input_structure": {
        "time_periods": {
            "type": "int",
            "desc": "调度时段总数 T (例如 96)",
            "is_nested": False
        },
        "time_step": {
            "type": "float",
            "desc": "时段长度 Δt (例如 0.25 小时)",
            "is_nested": False
        },
        "scenarios": {
            "type": "list[str]",
            "desc": "电价预测场景集合 S (例如 ['s1', 's2', 's3'])",
            "is_nested": False
        },
        "scenario_probabilities": {
        ...

JSON字符串长度: 5656 字符
JSON解析错误: Expecting value: line 6 column 26 (char 145)
错误位置: line 6, column 26, char 145

错误所在行 (第 6 行):
            "is_nested": False
                         ^ (column 26)

错误附近的上下文:
        "is_nested": False
                     ^
```json
{
    "input_structure": {
        "T": {
            "type": "int",
            "desc": "调度时段总数 (例如 96)",
            "is_nested": false
        },
        "dt": {
            "type": "float",
            "desc": "时段长度 (例如 0.25 小时)",
            "is_nested": false
        },
        "risk_params": {
            "type": "dict",
            "desc": "风险偏好参数",
            "is_nested": true,
            "nested_structure": {
                "beta": {"type": "float", "desc": "风险厌恶系数 (0-1)", "is_nested": false},
                "alpha": {"type": "float", "desc": "CVaR 置信水平 (例如 0.95)", "is_nested": false}
            }
        },
        "scenarios": {
            "type": "list[str]",
            "desc": "场景名称集合 (例如 ['s1', 's2', 's3'])",
            "is_nested": false
        },
        "scenario_probabilities": {
            "type": "dict[str, float]",
            "desc": "场景发生概率 (pi_s), key为场景名称, value为概率",
            "is_nested": false
        },
        "unit_ids": {
            "type": "list[str]",
            "desc": "机组编号集合",
            "is_nested": false
        },
        "unit_parameters": {
            "type": "dict[str, dict]",
            "desc": "机组物理与成本参数, key为机组编号",
            "is_nested": true,
            "nested_structure": {
                "node_id": {"type": "str", "desc": "机组所在节点编号 (用于索引电价)", "is_nested": false},
                "no_load_cost": {"type": "float", "desc": "空载成本 (C_nl)", "is_nested": false},
                "startup_cost": {"type": "float", "desc": "启动成本 (C_su)", "is_nested": false},
                "min_eco_output": {"type": "float", "desc": "最小经济出力 (Q_eco_min)", "is_nested": false},
                "max_output": {"type": "float", "desc": "最大技术出力 (Q_max)", "is_nested": false},
                "ramp_up_rate": {"type": "float", "desc": "向上爬坡速率 (R_up)", "is_nested": false},
                "ramp_down_rate": {"type": "float", "desc": "向下爬坡速率 (R_down)", "is_nested": false},
                "min_on_time": {"type": "int", "desc": "最小开机时间 (T_on_min)", "is_nested": false},
                "min_off_time": {"type": "int", "desc": "最小停机时间 (T_off_min)", "is_nested": false},
                "initial_status": {"type": "int", "desc": "初始开停状态 (U_0)", "is_nested": false},
                "initial_on_time": {"type": "int", "desc": "初始已连续开机时间 (T_on_0)", "is_nested": false},
                "initial_off_time": {"type": "int", "desc": "初始已连续停机时间 (T_off_0)", "is_nested": false},
                "cost_segments": {
                    "type": "list[dict]",
                    "desc": "成本分段数据",
                    "is_nested": true,
                    "nested_structure": {
                        "marginal_cost": {"type": "float", "desc": "分段边际成本 (C_seg)", "is_nested": false},
                        "max_capacity": {"type": "float", "desc": "分段容量上限 (Q_seg_max)", "is_nested": false}
                    }
                }
            }
        },
        "long_term_contracts": {
            "type": "dict[str, dict]",
            "desc": "中长期合约数据, key为机组编号",
            "is_nested": true,
            "nested_structure": {
                "price": {"type": "list[float]", "desc": "合约价格序列 (P_LT), 长度为T", "is_nested": false},
                "quantity": {"type": "list[float]", "desc": "合约电量序列 (Q_LT), 长度为T", "is_nested": false}
            }
        },
        "price_forecasts": {
            "type": "dict[str, dict]",
            "desc": "节点电价预测数据, key为节点编号 (Node ID)",
            "is_nested": true,
            "nested_structure": {
                "scenarios": {
                    "type": "dict[str, list[float]]",
                    "desc": "各场景下的电价序列 (lambda_DA), key为场景名称, value为长度为T的价格列表",
                    "is_nested": false
                }
            }
        }
    },
    "output_structure": {
        "unit_commitment_plan": {
            "type": "dict[str, dict]",
            "desc": "第一阶段决策：机组启停计划 (场景无关), key为机组编号",
            "is_nested": true,
            "nested_structure": {
                "status": {"type": "list[int]", "desc": "机组状态 u (0/1)", "is_nested": false},
                "startup": {"type": "list[int]", "desc": "启动动作 y (0/1)", "is_nested": false},
                "shutdown": {"type": "list[int]", "desc": "停机动作 z (0/1)", "is_nested": false}
            }
        },
        "scenario_dispatch_plan": {
            "type": "dict[str, dict]",
            "desc": "第二阶段决策：各场景下的机组出力, key为机组编号",
            "is_nested": true,
            "nested_structure": {
                "output_mw": {
                    "type": "dict[str, list[float]]",
                    "desc": "各场景下的中标出力 q, key为场景名称, value为出力序列",
                    "is_nested": false
                },
                "segment_output_mw": {
                    "type": "dict[str, list[list[float]]]",
                    "desc": "各场景下的分段出力详情 q_n (可选), key为场景名称, value为[时段][分段]的二维列表",
                    "is_nested": false
                }
            }
        },
        "financial_metrics": {
            "type": "dict",
            "desc": "经济与风险指标",
            "is_nested": true,
            "nested_structure": {
                "objective_value": {"type": "float", "desc": "目标函数值 (风险调整后收益)", "is_nested": false},
                "expected_profit": {"type": "float", "desc": "期望利润 E[Profit]", "is_nested": false},
                "VaR": {"type": "float", "desc": "风险价值 zeta", "is_nested": false},
                "CVaR": {"type": "float", "desc": "条件风险价值", "is_nested": false},
                "scenario_profits": {
                    "type": "dict[str, float]",
                    "desc": "各场景下的总利润 Profit_s",
                    "is_nested": false
                }
            }
        }
    }
}
```

提取的JSON字符串:
{
    "input_structure": {
        "T": {
            "type": "int",
            "desc": "调度时段总数 (例如 96)",
            "is_nested": false
        },
        "dt": {
            "type": "float",
            "desc": "时段长度 (例如 0.25 小时)",
            "is_nested": false
        },
        "risk_params": {
            "type": "dict",
            "desc": "风险偏好参数",
            "is_nested": true,
            "nested_structure": {
                "beta": {"type": "float", "desc": "风险厌恶系数 (0-1)", "is_neste...

JSON字符串长度: 5682 字符
这是一份基于您提供的数学模型和接口定义编写的 Gurobi 优化代码。

### 代码说明
1.  **严格遵循接口**：输入参数解析和结果字典构建完全对应 `solve_generator_bidding_strategy` 的定义。
2.  **数学模型实现**：
    *   **机组逻辑**：实现了状态转移、启停互斥。
    *   **时间约束**：针对最小开/停机时间，采用了前向约束逻辑（Forward-looking），以确保当 $y_{g,t}=1$ 时，后续 $T_{min}$ 个时段保持开机（修正了原公式中可能导致与 $u_{t-1}=0$ 冲突的下标逻辑，确保模型可行性）。
    *   **物理约束**：包含出力上下限、爬坡约束（考虑了 $t=0$ 时的初始状态）、分段出力约束。
    *   **随机规划与风险**：构建了场景集，计算了每个场景的 $Profit_s$，并引入 $\zeta$ 和 $\eta_s$ 实现了 CVaR 约束。
3.  **求解器**：使用 `gurobipy`。

### Python 代码

```python
import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于随机规划和CVaR的发电侧日前市场交易策略优化求解器。
    """
    
    # ==========================================
    # 1. 数据解包与预处理
    # ==========================================
    
    # 基础参数
    T = boundary_conditions['T']
    dt = boundary_conditions['dt']
    
    # 风险参数
    beta = boundary_conditions['risk_params']['beta']
    alpha = boundary_conditions['risk_params']['alpha']
    
    # 场景数据
    scenarios = boundary_conditions['scenarios']
    probs = boundary_conditions['scenario_probabilities'] # dict: {s_name: prob}
    
    # 机组与合约数据
    unit_ids = boundary_conditions['unit_ids']
    unit_params = boundary_conditions['unit_parameters']
    lt_contracts = boundary_conditions['long_term_contracts']
    
    # 电价预测数据
    price_forecasts = boundary_conditions['price_forecasts']
    
    # 创建模型
    model = gp.Model("Generator_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出，如需调试可设为1
    
    # ==========================================
    # 2. 定义决策变量
    # ==========================================
    
    # --- 第一阶段变量 (场景无关) ---
    # u: 状态 (0/1), y: 启动 (0/1), z: 停机 (0/1)
    u = model.addVars(unit_ids, range(T), vtype=GRB.BINARY, name="u")
    y = model.addVars(unit_ids, range(T), vtype=GRB.BINARY, name="y")
    z = model.addVars(unit_ids, range(T), vtype=GRB.BINARY, name="z")
    
    # --- 第二阶段变量 (场景相关) ---
    # q: 总出力, q_seg: 分段出力
    # 索引: (unit, t, scenario)
    q = model.addVars(unit_ids, range(T), scenarios, vtype=GRB.CONTINUOUS, name="q")
    
    # 为了方便处理分段，先构建分段索引列表
    # q_seg 索引: (unit, t, segment_index, scenario)
    q_seg = {}
    for g in unit_ids:
        n_segments = len(unit_params[g]['cost_segments'])
        for t in range(T):
            for s in scenarios:
                for n in range(n_segments):
                    q_seg[g, t, n, s] = model.addVar(lb=0, name=f"q_seg_{g}_{t}_{n}_{s}")

    # --- 风险计算变量 ---
    zeta = model.addVar(lb=-GRB.INFINITY, name="zeta_VaR") # VaR 可以是负数（亏损）
    eta = model.addVars(scenarios, lb=0, name="eta_CVaR_aux") # eta >= 0
    
    # ==========================================
    # 3. 定义约束条件
    # ==========================================
    
    for g in unit_ids:
        # 提取机组参数
        p = unit_params[g]
        node_id = p['node_id']
        
        # 初始状态
        u0 = p['initial_status']
        # 初始出力假设：如果开机则为最小经济出力，关机则为0 (用于t=0的爬坡)
        q0_val = p['min_eco_output'] * u0 
        
        # 遍历时段
        for t in range(T):
            
            # --- 3.1 机组运行逻辑约束 (第一阶段) ---
            
            # (1) 状态逻辑: u_t - u_{t-1} = y_t - z_t
            if t == 0:
                model.addConstr(u[g, t] - u0 == y[g, t] - z[g, t], name=f"Logic_0_{g}")
            else:
                model.addConstr(u[g, t] - u[g, t-1] == y[g, t] - z[g, t], name=f"Logic_{t}_{g}")
            
            # (2) 启停互斥
            model.addConstr(y[g, t] + z[g, t] <= 1, name=f"Excl_{t}_{g}")
            
            # (3) 最小开机时间 (Forward-looking formulation to ensure feasibility)
            # 原始公式在 y_t=1 时要求过去 u=1，这与 y_t=1 意味着 u_{t-1}=0 矛盾。
            # 采用标准逻辑：如果 t 时刻启动 (y_t=1)，则从 t 到 t + T_on_min - 1 必须保持开机 (u=1)。
            T_on_min = p['min_on_time']
            if T_on_min > 0:
                # 能够维持 T_on_min 的最后时刻
                end_tau = min(t + T_on_min, T)
                # 约束：在未来窗口内的 u 之和 >= 窗口长度 * y_t
                # 实际上更强的约束是：对于窗口内每个 k，u_k >= y_t
                for k in range(t, end_tau):
                    model.addConstr(u[g, k] >= y[g, t], name=f"MinUp_{g}_{t}_{k}")

            # (4) 最小停机时间 (Forward-looking)
            # 如果 t 时刻停机 (z_t=1)，则从 t 到 t + T_off_min - 1 必须保持停机 (u=0 => 1-u=1)。
            T_off_min = p['min_off_time']
            if T_off_min > 0:
                end_tau = min(t + T_off_min, T)
                for k in range(t, end_tau):
                    model.addConstr(1 - u[g, k] >= z[g, t], name=f"MinDown_{g}_{t}_{k}")

            # --- 3.2 机组物理约束 (第二阶段) ---
            
            for s in scenarios:
                # (5) 出力上下限
                model.addConstr(q[g, t, s] >= p['min_eco_output'] * u[g, t], name=f"Qmin_{g}_{t}_{s}")
                model.addConstr(q[g, t, s] <= p['max_output'] * u[g, t], name=f"Qmax_{g}_{t}_{s}")
                
                # (6) 爬坡约束
                # 获取上一时刻出力变量或值
                if t == 0:
                    q_prev = q0_val
                    u_prev = u0
                else:
                    q_prev = q[g, t-1, s]
                    u_prev = u[g, t-1]
                
                # 向上爬坡
                model.addConstr(
                    q[g, t, s] - q_prev <= p['ramp_up_rate'] * u_prev + p['max_output'] * y[g, t],
                    name=f"RampUp_{g}_{t}_{s}"
                )
                # 向下爬坡
                model.addConstr(
                    q_prev - q[g, t, s] <= p['ramp_down_rate'] * u[g, t] + p['max_output'] * z[g, t],
                    name=f"RampDown_{g}_{t}_{s}"
                )
                
                # (7) 分段出力汇总
                # sum(q_seg) == q
                seg_sum = gp.quicksum(q_seg[g, t, n, s] for n in range(len(p['cost_segments'])))
                model.addConstr(q[g, t, s] == seg_sum, name=f"SegSum_{g}_{t}_{s}")
                
                # (8) 分段出力限制
                for n, seg_info in enumerate(p['cost_segments']):
                    model.addConstr(q_seg[g, t, n, s] <= seg_info['max_capacity'], name=f"SegCap_{g}_{t}_{n}_{s}")

    # ==========================================
    # 4. 目标函数与风险约束
    # ==========================================
    
    # 存储每个场景的总利润表达式
    profit_exprs = {s: 0 for s in scenarios}
    
    for s in scenarios:
        total_profit_s = 0
        for t in range(T):
            for g in unit_ids:
                p = unit_params[g]
                node_id = p['node_id']
                
                # 获取价格
                lambda_da = price_forecasts[node_id]['scenarios'][s][t]
                P_lt = lt_contracts[g]['price'][t]
                Q_lt = lt_contracts[g]['quantity'][t]
                
                # 1. 现货收入
                rev_da = lambda_da * q[g, t, s] * dt
                
                # 2. 中长期合约差价结算
                rev_lt = (P_lt - lambda_da) * Q_lt
                
                # 3. 发电成本
                # 变动成本 (分段)
                cost_var = gp.quicksum(
                    seg['marginal_cost'] * q_seg[g, t, n, s] 
                    for n, seg in enumerate(p['cost_segments'])
                ) * dt
                # 空载成本
                cost_nl = p['no_load_cost'] * u[g, t] * dt
                # 启动成本
                cost_su = p['startup_cost'] * y[g, t]
                
                total_cost = cost_var + cost_nl + cost_su
                
                # 累加利润
                total_profit_s += (rev_da + rev_lt - total_cost)
        
        profit_exprs[s] = total_profit_s
        
        # (9) CVaR 约束: eta_s >= zeta - Profit_s
        model.addConstr(eta[s] >= zeta - profit_exprs[s], name=f"CVaR_Con_{s}")
    
    # 构建目标函数
    # E[Profit]
    expected_profit = gp.quicksum(probs[s] * profit_exprs[s] for s in scenarios)
    
    # CVaR term: zeta - (1/(1-alpha)) * sum(pi_s * eta_s)
    cvar_term = zeta - (1 / (1 - alpha)) * gp.quicksum(probs[s] * eta[s] for s in scenarios)
    
    # Maximize (1-beta)*E[P] + beta*CVaR
    objective = (1 - beta) * expected_profit + beta * cvar_term
    
    model.setObjective(objective, GRB.MAXIMIZE)
    
    # ==========================================
    # 5. 求解与结果提取
    # ==========================================
    
    model.optimize()
    
    results = {}
    
    if model.status == GRB.OPTIMAL:
        # --- 1. 机组组合计划 (第一阶段) ---
        uc_plan = {}
        for g in unit_ids:
            uc_plan[g] = {
                'status': [int(round(u[g, t].X)) for t in range(T)],
                'startup': [int(round(y[g, t].X)) for t in range(T)],
                'shutdown': [int(round(z[g, t].X)) for t in range(T)]
            }
        
        # --- 2. 场景出力计划 (第二阶段) ---
        dispatch_plan = {}
        for g in unit_ids:
            g_out = {'output_mw': {}, 'segment_output_mw': {}}
            for s in scenarios:
                # 总出力序列
                g_out['output_mw'][s] = [q[g, t, s].X for t in range(T)]
                
                # 分段出力详情 [t][n]
                seg_out_list = []
                for t in range(T):
                    t_segs = []
                    for n in range(len(unit_params[g]['cost_segments'])):
                        t_segs.append(q_seg[g, t, n, s].X)
                    seg_out_list.append(t_segs)
                g_out['segment_output_mw'][s] = seg_out_list
            
            dispatch_plan[g] = g_out
            
        # --- 3. 经济与风险指标 ---
        # 计算具体数值
        exp_profit_val = expected_profit.getValue()
        zeta_val = zeta.X
        # CVaR = zeta - 1/(1-alpha) * E[eta]
        cvar_val = cvar_term.getValue()
        
        scenario_profits_val = {s: profit_exprs[s].getValue() for s in scenarios}
        
        fin_metrics = {
            'objective_value': model.ObjVal,
            'expected_profit': exp_profit_val,
            'VaR': zeta_val,
            'CVaR': cvar_val,
            'scenario_profits': scenario_profits_val
        }
        
        results = {
            'unit_commitment_plan': uc_plan,
            'scenario_dispatch_plan': dispatch_plan,
            'financial_metrics': fin_metrics
        }
        
    else:
        print("Optimization failed or infeasible.")
        results = {
            'status': 'Infeasible', 
            'unit_commitment_plan': {}, 
            'scenario_dispatch_plan': {}, 
            'financial_metrics': {}
        }
        
    return results
```
