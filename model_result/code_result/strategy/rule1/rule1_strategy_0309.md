# gemini Final result
作为一名专业的电力市场交易员，针对您提出的考虑日前现货市场价格不确定性的需求，我将原有的确定性模型改进为**随机规划（Stochastic Programming）模型**。

由于日前现货价格存在服从正态分布的偏差，目标函数中的非线性惩罚项（如 $\max$ 函数）在期望算子下可以转化为基于正态分布概率密度函数（PDF）和累积分布函数（CDF）的解析表达式。

以下是改进后的考虑不确定性的数学优化模型：

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $P^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格均值，单位：元/MWh。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。

#### 1.3 随机变量与统计参数
*   $\varepsilon_{d,t}$: 日前现货市场价格的预测偏差，服从标准正态分布 $\varepsilon_{d,t} \sim N(0, 1)$。
*   $\tilde{P}^{DA}_{d,t}$: 实际日前现货市场价格，$\tilde{P}^{DA}_{d,t} = P^{DA}_{d,t} + \varepsilon_{d,t}$。
*   $\mu_{d,t}$: 中长期与现货预测价差均值，$\mu_{d,t} = P^{LT}_{d,t} - P^{DA}_{d,t}$。
*   $\phi(\cdot)$: 标准正态分布的概率密度函数 (PDF)。
*   $\Phi(\cdot)$: 标准正态分布的累积分布函数 (CDF)。

#### 1.4 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s}$: 第 $s$ 段是否成交的二进制决策变量，$x_{d,t,s} \in \{0, 1\}$。

#### 1.5 中间变量（辅助表达）
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束
已知出清价格 $P^{LT}_{d,t}$，通过报价控制成交状态：
1.  **成交电量计算**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T$$
2.  **报价与成交状态的逻辑一致性**（$\epsilon$ 为极小正数）：
    $$P^{bid}_{d,t,s} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,s}, \quad \forall t \in T, s \in S$$
    *(注：$M$ 为足够大的常数)*

#### 2.3 考核电量计算约束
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

目标是**最小化期望总成本** $\mathbb{E}[Z]$。由于现货价格 $\tilde{P}^{DA}_{d,t}$ 是随机变量，我们需要计算各项成本的期望值。

令随机价差 $\Delta \tilde{P}_{d,t} = P^{LT}_{d,t} - \tilde{P}^{DA}_{d,t} = \mu_{d,t} - \varepsilon_{d,t}$。因为 $\varepsilon_{d,t} \sim N(0, 1)$，所以 $\Delta \tilde{P}_{d,t} \sim N(\mu_{d,t}, 1)$。
根据正态分布的性质，对于 $X \sim N(\mu, \sigma^2)$，有 $\mathbb{E}[\max(0, X)] = \mu \Phi(\frac{\mu}{\sigma}) + \sigma \phi(\frac{\mu}{\sigma})$。

目标函数各项期望分解如下：

1.  **期望套利成本**：
    $$E_{spread} = \sum_{t \in T} \mathbb{E}[\Delta \tilde{P}_{d,t}] \cdot Q^{LT,clear}_{d,t} = \sum_{t \in T} \mu_{d,t} \cdot Q^{LT,clear}_{d,t}$$

2.  **期望缺额回收成本**（仅当 $P^{LT} > \tilde{P}^{DA}$ 时罚款）：
    $$E_{deficit} = \sum_{t \in T} 1.5 \cdot \mathbb{E}[\max(0, \Delta \tilde{P}_{d,t})] \cdot Q^{deficit}_{d,t} = \sum_{t \in T} 1.5 \cdot \left[ \mu_{d,t} \Phi(\mu_{d,t}) + \phi(\mu_{d,t}) \right] \cdot Q^{deficit}_{d,t}$$

3.  **期望超额回收成本**（仅当 $\tilde{P}^{DA} > P^{LT}$ 时罚款，即 $-\Delta \tilde{P}_{d,t} > 0$）：
    $$E_{excess} = \sum_{t \in T} 1.2 \cdot \mathbb{E}[\max(0, -\Delta \tilde{P}_{d,t})] \cdot Q^{excess}_{d,t} = \sum_{t \in T} 1.2 \cdot \left[ -\mu_{d,t} \Phi(-\mu_{d,t}) + \phi(-\mu_{d,t}) \right] \cdot Q^{excess}_{d,t}$$

4.  **期望低偏差回收成本**：
    $$E_{dev,low} = \sum_{t \in T} 1.1 \cdot \mathbb{E}[\max(0, \Delta \tilde{P}_{d,t})] \cdot Q^{dev,low}_{d,t} = \sum_{t \in T} 1.1 \cdot \left[ \mu_{d,t} \Phi(\mu_{d,t}) + \phi(\mu_{d,t}) \right] \cdot Q^{dev,low}_{d,t}$$

5.  **期望高偏差回收成本**：
    $$E_{dev,high} = \sum_{t \in T} 0.9 \cdot \mathbb{E}[\max(0, -\Delta \tilde{P}_{d,t})] \cdot Q^{dev,high}_{d,t} = \sum_{t \in T} 0.9 \cdot \left[ -\mu_{d,t} \Phi(-\mu_{d,t}) + \phi(-\mu_{d,t}) \right] \cdot Q^{dev,high}_{d,t}$$

#### 综合目标函数
将上述期望成本加总，得到最终的确定性等价目标函数：

$$
\min \quad \mathbb{E}[Z] = E_{spread} + E_{deficit} + E_{excess} + E_{dev,low} + E_{dev,high}
$$

展开为：
$$
\begin{aligned}
\min \sum_{t \in T} \Bigg\{ & \mu_{d,t} \cdot Q^{LT,clear}_{d,t} \\
& + 1.5 \left[ \mu_{d,t} \Phi(\mu_{d,t}) + \phi(\mu_{d,t}) \right] \cdot Q^{deficit}_{d,t} \\
& + 1.2 \left[ -\mu_{d,t} \Phi(-\mu_{d,t}) + \phi(-\mu_{d,t}) \right] \cdot Q^{excess}_{d,t} \\
& + 1.1 \left[ \mu_{d,t} \Phi(\mu_{d,t}) + \phi(\mu_{d,t}) \right] \cdot Q^{dev,low}_{d,t} \\
& + 0.9 \left[ -\mu_{d,t} \Phi(-\mu_{d,t}) + \phi(-\mu_{d,t}) \right] \cdot Q^{dev,high}_{d,t} \Bigg\}
\end{aligned}
$$

*注：由于 $\mu_{d,t}$ 是已知参数，方括号内的概率项在优化前即可作为常数系数计算得出，从而将原本复杂的随机规划转化为易于求解的线性规划（LP）或混合整数线性规划（MILP）模型。*
# gpt Final result
1. 符号定义

- 集合与下标
  - d ∈ D：日期集合（本模型针对给定日期 d，亦可视作 D={d}）
  - t ∈ T：时间点集合，T={1,…,96}
  - s ∈ S：旬度中长期市场的申报分段集合，S={1,2}

- 已知参数（输入数据）
  - P^{LT}_{d,t}：旬度中长期市场出清价格，元/MWh
  - \hat P^{DA}_{d,t}：日前现货市场预测价格（期望/均值），元/MWh
  - σ^{DA}_{d,t} ≥ 0：日前价格预测误差的标准差（价格尺度），元/MWh
  - ε^{N}_{d,t} ∼ N(0,1)：标准正态不确定性偏差（用于表征P^{DA}的不确定性）
  - Q^{actual}_{d,t}：实际用电量，MWh
  - Q^{above}_{d,t}：旬度以上中长期合约电量，MWh（如无特殊说明，取 Q^{above}_{d,t}=0.6·Q^{actual}_{d,t}）
  - P^{bid,min}_{d,t}, P^{bid,max}_{d,t}：分段申报价格下/上限，元/MWh
  - Q^{bid,max}_{d,t}：当日当时段在旬度中长期市场的总申报电量上限，MWh
  - ε^{price} > 0：价格断点的最小价差（确保“高于/低于出清价”的严格性），元/MWh
  - M^{p}_{d,t} ≥ P^{bid,max}_{d,t} - P^{bid,min}_{d,t}：价格逻辑的大M常数
  - M^{q}_{d,t} ≥ 0.5·Q^{bid,max}_{d,t}：电量逻辑的大M常数（单段最大电量的上界）

- 不确定性设定（派生的价格随机变量）
  - P^{DA}_{d,t} = \hat P^{DA}_{d,t} + σ^{DA}_{d,t}·ε^{N}_{d,t}
  - 价差随机变量 S_{d,t} := P^{DA}_{d,t} - P^{LT}_{d,t} ∼ N(μ_{d,t}, (σ^{DA}_{d,t})^2)，其中 μ_{d,t} := \hat P^{DA}_{d,t} - P^{LT}_{d,t}

- 期望运算所需的常数系数（由 μ_{d,t}, σ^{DA}_{d,t} 闭式计算，优化前可预先计算）
  - 定义标准正态密度/分布：φ(·), Φ(·)
  - 若 σ^{DA}_{d,t} > 0，令 k_{d,t} = μ_{d,t}/σ^{DA}_{d,t}：
    - c^{+}_{d,t} := E[(S_{d,t})^{+}] = σ^{DA}_{d,t}·φ(k_{d,t}) + μ_{d,t}·Φ(k_{d,t})
    - c^{-}_{d,t} := E[(-S_{d,t})^{+}] = σ^{DA}_{d,t}·φ(k_{d,t}) - μ_{d,t}·(1-Φ(k_{d,t}))
  - 若 σ^{DA}_{d,t} = 0：
    - c^{+}_{d,t} = max(0, μ_{d,t}), c^{-}_{d,t} = max(0, -μ_{d,t})
  - 价差期望系数：c^{spread}_{d,t} := E[P^{LT}_{d,t} - P^{DA}_{d,t}] = P^{LT}_{d,t} - \hat P^{DA}_{d,t}

- 决策变量（优化变量）
  - Q^{bid}_{d,t,s} ≥ 0：第 s 段申报电量，MWh
  - P^{bid}_{d,t,s}：第 s 段申报价格，元/MWh
  - x_{d,t,s} ∈ {0,1}：第 s 段是否成交的指示变量（买入方向：x=1 表示以高于出清价申报从而成交）
  - Q^{clear}_{d,t,s} ≥ 0：第 s 段成交电量，MWh

- 中间变量（由决策变量与参数确定）
  - Q^{LT,bid}_{d,t}：旬度中长期市场总申报电量，MWh
  - Q^{LT,clear}_{d,t}：旬度中长期市场总成交电量，MWh
  - Q^{net}_{d,t}：中长期净合约电量（含既有上合约+本次成交），MWh
  - Q^{deficit}_{d,t} ≥ 0：旬度集中竞价缺额电量，MWh
  - Q^{excess}_{d,t} ≥ 0：旬度集中竞价超额电量，MWh
  - Q^{dev,low}_{d,t} ≥ 0：中长期曲线低偏差电量，MWh
  - Q^{dev,high}_{d,t} ≥ 0：中长期曲线高偏差电量，MWh


2. 约束条件

- 申报结构与边界
  - 分段等量约束（两段电量相等）
    - $Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \ \forall t \in T$
  - 总申报电量定义与上限
    - $Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s} = 2\cdot Q^{bid}_{d,t,1}, \ \forall t$
    - $0 \le Q^{LT,bid}_{d,t} \le Q^{bid,max}_{d,t}, \ \forall t$
    - 等价地对单段给出上界：$0 \le Q^{bid}_{d,t,s} \le 0.5\cdot Q^{bid,max}_{d,t}, \ \forall t,s$
  - 分段申报价格限价
    - $P^{bid,min}_{d,t} \le P^{bid}_{d,t,s} \le P^{bid,max}_{d,t}, \ \forall t,s$

- 出清逻辑与电量联动（线性化）
  - 成交电量与申报电量的耦合（避免双线性，用大M）
    - $0 \le Q^{clear}_{d,t,s} \le Q^{bid}_{d,t,s}, \ \forall t,s$
    - $Q^{clear}_{d,t,s} \le M^{q}_{d,t}\cdot x_{d,t,s}, \ \forall t,s$
    - $Q^{clear}_{d,t,s} \ge Q^{bid}_{d,t,s} - M^{q}_{d,t}\cdot(1 - x_{d,t,s}), \ \forall t,s$
      （当 $x_{d,t,s}=1$ 时强制 $Q^{clear}_{d,t,s}=Q^{bid}_{d,t,s}$；当 $x_{d,t,s}=0$ 时强制 $Q^{clear}_{d,t,s}=0$）
  - 成交状态与报价相容（买入：高于出清价才成交）
    - $P^{bid}_{d,t,s} \ge P^{LT}_{d,t} + \varepsilon^{price} - M^{p}_{d,t}\cdot(1 - x_{d,t,s}), \ \forall t,s$
    - $P^{bid}_{d,t,s} \le P^{LT}_{d,t} - \varepsilon^{price} + M^{p}_{d,t}\cdot x_{d,t,s}, \ \forall t,s$
  - 总成交电量
    - $Q^{LT,clear}_{d,t} = \sum_{s \in S} Q^{clear}_{d,t,s}, \ \forall t$

- 申报量与曲线考核（以“已知的实际用电量”计）
  - 缺额与超额（针对总申报量）
    - $Q^{deficit}_{d,t} \ge 0.3\cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \ \forall t$
    - $Q^{deficit}_{d,t} \ge 0, \ \forall t$
    - $Q^{excess}_{d,t} \ge Q^{LT,bid}_{d,t} - 1.08\cdot Q^{actual}_{d,t}, \ \forall t$
    - $Q^{excess}_{d,t} \ge 0, \ \forall t$
  - 净合约电量与曲线偏差（针对净合约=既有+成交）
    - $Q^{net}_{d,t} = Q^{above}_{d,t} + Q^{LT,clear}_{d,t}, \ \forall t$
    - $Q^{dev,low}_{d,t} \ge 0.8\cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \ \forall t$
    - $Q^{dev,low}_{d,t} \ge 0, \ \forall t$
    - $Q^{dev,high}_{d,t} \ge Q^{net}_{d,t} - 1.15\cdot Q^{actual}_{d,t}, \ \forall t$
    - $Q^{dev,high}_{d,t} \ge 0, \ \forall t$


3. 目标函数分析（最小化期望总成本）

- 不确定性建模与期望闭式
  - 设 $S_{d,t}=P^{DA}_{d,t}-P^{LT}_{d,t}$，则 $S_{d,t} \sim N(\mu_{d,t}, (\sigma^{DA}_{d,t})^2)$，其中 $\mu_{d,t}=\hat P^{DA}_{d,t}-P^{LT}_{d,t}$。
  - 现货-中长期的相对强弱通过 $S_{d,t}$ 的正/负区间驱动不同考核项；将原“示性函数/取正部分”用其期望替代，得到确定性的线性系数：
    - $E[(P^{DA}_{d,t}-P^{LT}_{d,t})^{+}]=c^{+}_{d,t}$
    - $E[(P^{LT}_{d,t}-P^{DA}_{d,t})^{+}]=c^{-}_{d,t}$
  - 价差套利成本的期望为 $E[P^{LT}_{d,t}-P^{DA}_{d,t}] = c^{spread}_{d,t}$。

- 经济含义与数学表达
  1) 中长期与现货价差损益（套利成本，买入中长期相对现货的期望额外成本）
     - $C_{spread} = \sum_{t \in T} c^{spread}_{d,t} \cdot Q^{LT,clear}_{d,t}$
  2) 旬度集中竞价缺额回收成本（申报不足在“中长期强于现货”情形的期望罚金）
     - $C_{deficit} = \sum_{t \in T} 1.5 \cdot c^{-}_{d,t} \cdot Q^{deficit}_{d,t}$
  3) 旬度集中竞价超额回收成本（申报过量在“现货强于中长期”情形的期望罚金）
     - $C_{excess} = \sum_{t \in T} 1.2 \cdot c^{+}_{d,t} \cdot Q^{excess}_{d,t}$
  4) 中长期曲线偏差回收成本（低偏差，净合约不足且中长期强于现货的期望罚金）
     - $C_{dev,low} = \sum_{t \in T} 1.1 \cdot c^{-}_{d,t} \cdot Q^{dev,low}_{d,t}$
  5) 中长期曲线偏差回收成本（高偏差，净合约过高且现货强于中长期的期望罚金）
     - $C_{dev,high} = \sum_{t \in T} 0.9 \cdot c^{+}_{d,t} \cdot Q^{dev,high}_{d,t}$

- 目标函数（最小化期望总成本）
  - $
    \min \ Z \ = \ C_{spread} + C_{deficit} + C_{excess} + C_{dev,low} + C_{dev,high}
    $
  - 展开为
    - $
      \min \sum_{t \in T} \Big[
        c^{spread}_{d,t}\cdot Q^{LT,clear}_{d,t}
        + 1.5\cdot c^{-}_{d,t}\cdot Q^{deficit}_{d,t}
        + 1.2\cdot c^{+}_{d,t}\cdot Q^{excess}_{d,t}
        + 1.1\cdot c^{-}_{d,t}\cdot Q^{dev,low}_{d,t}
        + 0.9\cdot c^{+}_{d,t}\cdot Q^{dev,high}_{d,t}
      \Big]
      $

- 备注
  - 上述 $c^{spread}_{d,t}, c^{+}_{d,t}, c^{-}_{d,t}$ 在优化前即可由 $(P^{LT}_{d,t}, \hat P^{DA}_{d,t}, \sigma^{DA}_{d,t})$ 计算得到，使目标函数线性化（关于决策变量）。
  - 本模型输出的优化结果直接给出：
    - 各时段各段申报电量 $Q^{bid}_{d,t,s}$（两段等量）
    - 各时段各段申报价格 $P^{bid}_{d,t,s}$（由 $x_{d,t,s}$ 与出清价逻辑决定应报高/低于 $P^{LT}_{d,t}$）
    - 各时段各段出清电量 $Q^{clear}_{d,t,s}$ 以及总出清 $Q^{LT,clear}_{d,t}$
  - 若需要避免 $x_{d,t,s}$ 带来的整数求解，可在业务上固定两段的成交策略（如“一段必成交、另一段不成交/可选成交”）并直接将 $Q^{LT,clear}_{d,t}$ 作为连续决策变量，配合两段等量规则构造等价的分段电量与价格；但为严格反映“按价高于出清即成交”的市场逻辑，本文采用了显式的 $x_{d,t,s}$ 与价格-成交一致性约束。
# gemini Final result
以下是考虑不确定性的电力市场交易策略的数学优化模型。该模型采用随机规划（Stochastic Programming）中的场景法（Scenario-based Approach），将连续的正态分布不确定性离散化为有限个场景，以实现期望成本的最小化。

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。
*   $w \in W$: 离散化抽样生成的场景集合，$W = \{1, 2, ..., N\}$。

#### 1.2 已知参数（输入数据）
*   $P^{LT,pred}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场预测出清价格，单位：元/MWh。
*   $P^{DA,pred}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格，单位：元/MWh。
*   $\epsilon^{LT}_{d,t,w}, \epsilon^{DA}_{d,t,w}$: 场景 $w$ 下，中长期出清价格和日前现货价格的随机误差抽样值，服从 $N(0, 1)$ 分布。
*   $P^{LT}_{d,t,w}$: 场景 $w$ 下的中长期市场出清价格，$P^{LT}_{d,t,w} = P^{LT,pred}_{d,t} + \epsilon^{LT}_{d,t,w}$，单位：元/MWh。
*   $P^{DA}_{d,t,w}$: 场景 $w$ 下的日前现货市场价格，$P^{DA}_{d,t,w} = P^{DA,pred}_{d,t} + \epsilon^{DA}_{d,t,w}$，单位：元/MWh。
*   $\pi_w$: 场景 $w$ 发生的概率（若为均匀蒙特卡洛抽样，则 $\pi_w = 1/N$），满足 $\sum_{w \in W} \pi_w = 1$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量（已知），单位：MWh。
*   $Q^{above}_{d,t}$: 旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。
*   $M$: 足够大的正数（用于大M法线性化）。

#### 1.3 优化变量（决策变量 - Here and Now）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。

#### 1.4 中间变量（辅助表达 - Wait and See）
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量（不随场景变化），单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量（仅与申报量有关，不随场景变化），单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量（仅与申报量有关，不随场景变化），单位：MWh。
*   $x_{d,t,s,w} \in \{0, 1\}$: 场景 $w$ 下，第 $s$ 段是否成交的指示变量（1为成交，0为不成交）。
*   $Q^{clear}_{d,t,s,w}$: 场景 $w$ 下，第 $s$ 段的成交电量，单位：MWh。
*   $Q^{LT,clear}_{d,t,w}$: 场景 $w$ 下，旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t,w}$: 场景 $w$ 下，中长期净合约电量，单位：MWh。
*   $Q^{dev,low}_{d,t,w}$: 场景 $w$ 下，中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t,w}$: 场景 $w$ 下，中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 确定性申报约束（不随场景变化）
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 场景依赖的市场出清逻辑约束
在买入方向下，只有当申报价格大于等于市场出清价格时才能成交。使用大M法构建逻辑约束：
1.  **成交状态判定**：
    $$P^{bid}_{d,t,s} - P^{LT}_{d,t,w} \leq M \cdot x_{d,t,s,w}, \quad \forall t \in T, s \in S, w \in W$$
    $$P^{LT}_{d,t,w} - P^{bid}_{d,t,s} \leq M \cdot (1 - x_{d,t,s,w}) - \epsilon, \quad \forall t \in T, s \in S, w \in W$$
    *(注：$\epsilon$ 为极小正数，防止价格相等时的边界模糊)*
2.  **分段成交电量**：
    $$Q^{clear}_{d,t,s,w} = x_{d,t,s,w} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T, s \in S, w \in W$$
    *(注：此非线性项可通过引入辅助变量和标准大M法线性化)*
3.  **总成交电量**：
    $$Q^{LT,clear}_{d,t,w} = \sum_{s \in S} Q^{clear}_{d,t,s,w}, \quad \forall t \in T, w \in W$$

#### 2.3 考核电量计算约束
1.  **缺额与超额电量（仅依赖申报量，确定性）**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad Q^{deficit}_{d,t} \geq 0, \quad \forall t \in T$$
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad Q^{excess}_{d,t} \geq 0, \quad \forall t \in T$$
2.  **净合约电量（依赖场景）**：
    $$Q^{net}_{d,t,w} = Q^{above}_{d,t} + Q^{LT,clear}_{d,t,w}, \quad \forall t \in T, w \in W$$
3.  **低偏差与高偏差电量（依赖场景）**：
    $$Q^{dev,low}_{d,t,w} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t,w}, \quad Q^{dev,low}_{d,t,w} \geq 0, \quad \forall t \in T, w \in W$$
    $$Q^{dev,high}_{d,t,w} \geq Q^{net}_{d,t,w} - 1.15 \cdot Q^{actual}_{d,t}, \quad Q^{dev,high}_{d,t,w} \geq 0, \quad \forall t \in T, w \in W$$

---

### 3. 目标函数分析

目标是**最小化期望总成本**。通过离散化抽样，期望值转化为各场景下总成本的概率加权求和。

对于任意场景 $w$，其总成本 $C_{total,w}$ 由以下部分构成：
1.  **套利成本**：$C_{spread,w} = \sum_{t \in T} (P^{LT}_{d,t,w} - P^{DA}_{d,t,w}) \cdot Q^{LT,clear}_{d,t,w}$
2.  **缺额回收成本**：$C_{deficit,w} = \sum_{t \in T} \max(0, 1.5 \cdot (P^{LT}_{d,t,w} - P^{DA}_{d,t,w})) \cdot Q^{deficit}_{d,t}$
3.  **超额回收成本**：$C_{excess,w} = \sum_{t \in T} \max(0, 1.2 \cdot (P^{DA}_{d,t,w} - P^{LT}_{d,t,w})) \cdot Q^{excess}_{d,t}$
4.  **低偏差回收成本**：$C_{dev,low,w} = \sum_{t \in T} \max(0, 1.1 \cdot (P^{LT}_{d,t,w} - P^{DA}_{d,t,w})) \cdot Q^{dev,low}_{d,t,w}$
5.  **高偏差回收成本**：$C_{dev,high,w} = \sum_{t \in T} \max(0, 0.9 \cdot (P^{DA}_{d,t,w} - P^{LT}_{d,t,w})) \cdot Q^{dev,high}_{d,t,w}$

由于在特定场景 $w$ 下，$P^{LT}_{d,t,w}$ 和 $P^{DA}_{d,t,w}$ 均为已知常数，我们可以定义惩罚系数参数：
*   $\lambda^{deficit}_{d,t,w} = \max(0, 1.5 \cdot (P^{LT}_{d,t,w} - P^{DA}_{d,t,w}))$
*   $\lambda^{excess}_{d,t,w} = \max(0, 1.2 \cdot (P^{DA}_{d,t,w} - P^{LT}_{d,t,w}))$
*   $\lambda^{low}_{d,t,w} = \max(0, 1.1 \cdot (P^{LT}_{d,t,w} - P^{DA}_{d,t,w}))$
*   $\lambda^{high}_{d,t,w} = \max(0, 0.9 \cdot (P^{DA}_{d,t,w} - P^{LT}_{d,t,w}))$

#### 综合目标函数
$$
\min \quad \mathbb{E}[Z] \approx \sum_{w \in W} \pi_w \cdot C_{total,w}
$$

展开形式为：
$$
\begin{aligned}
\min \sum_{w \in W} \pi_w \sum_{t \in T} \Bigg[ & (P^{LT}_{d,t,w} - P^{DA}_{d,t,w}) \cdot Q^{LT,clear}_{d,t,w} \\
& + \lambda^{deficit}_{d,t,w} \cdot Q^{deficit}_{d,t} \\
& + \lambda^{excess}_{d,t,w} \cdot Q^{excess}_{d,t} \\
& + \lambda^{low}_{d,t,w} \cdot Q^{dev,low}_{d,t,w} \\
& + \lambda^{high}_{d,t,w} \cdot Q^{dev,high}_{d,t,w} \Bigg]
\end{aligned}
$$
# gpt Final result
以下给出在“不确定性偏差已知服从正态分布 $N(0,1)$、旬度中长期市场各时点出清价格已知、日前现货市场预测价格已知、实际用电量已知”的条件下，基于**场景离散化**构建的、以**期望成本最小**为目标的旬度中长期交易数学优化模型。模型将明确给出各时间点各分段的**申报电量、申报电价以及出清电量**。

---

# 1. **符号定义**

## 1.1 集合与下标

- 日期与时间：
  - $d \in D$：日期集合。本文针对特定日期 $d$ 建模。
  - $t \in T$：时间点集合，通常 $T=\{1,2,\dots,96\}$。

- 申报分段：
  - $k \in K$：旬度中长期市场申报分段集合。若采用两段申报，则 $K=\{1,2\}$。

- 不确定性场景：
  - $s \in S$：不确定性场景集合，$S=\{1,2,\dots,N\}$。
  - 每个场景 $s$ 对应一组由随机偏差生成的日前现货价格实现。

---

## 1.2 已知参数（输入数据）

### （1）市场价格与负荷参数

- $P^{LT}_{d,t}$：日期 $d$、时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
- $\hat P^{DA}_{d,t}$：日期 $d$、时间点 $t$ 的日前现货市场预测价格，单位：元/MWh。
- $Q^{act}_{d,t}$：日期 $d$、时间点 $t$ 的实际用电量，单位：MWh。

### （2）不确定性参数

- $\xi_{d,t,s}$：日期 $d$、时间点 $t$、场景 $s$ 下的标准正态扰动样本，满足
  $$
  \xi_{d,t,s}\sim N(0,1)
  $$
- $\sigma_{d,t}$：日期 $d$、时间点 $t$ 的日前现货价格预测误差标准差，单位：元/MWh。
- $P^{DA}_{d,t,s}$：场景 $s$ 下日期 $d$、时间点 $t$ 的日前现货价格实现值，定义为
  $$
  P^{DA}_{d,t,s}=\hat P^{DA}_{d,t}+\sigma_{d,t}\xi_{d,t,s}
  $$
- $p_s$：场景 $s$ 的发生概率，满足
  $$
  p_s\ge 0,\quad \sum_{s\in S}p_s=1
  $$
  若采用等概率抽样，则 $p_s=\frac1N$。

### （3）规则参数

- $Q^{above}_{d,t}$：旬度以上中长期合约电量，已知为
  $$
  Q^{above}_{d,t}=0.6\,Q^{act}_{d,t}
  $$
- $P^{bid,\min}_{d,t}$：日期 $d$、时间点 $t$ 的申报电价下限，单位：元/MWh。
- $P^{bid,\max}_{d,t}$：日期 $d$、时间点 $t$ 的申报电价上限，单位：元/MWh。
- $Q^{bid,\max}_{d,t}$：日期 $d$、时间点 $t$ 的总申报电量上限，单位：MWh。
- $\varepsilon$：一个足够小的正数，用于严格表示“报价高于出清价则成交、低于出清价则不成交”。
- $M^P$：足够大的正常数，用于价格与成交状态逻辑联立的 Big-$M$ 常数。

### （4）由已知价格预处理得到的场景系数

为保持模型线性，对各场景预先计算以下非负参数：

- 中长期相对现货价差正部：
  $$
  \alpha^{+}_{d,t,s}=\max\{P^{LT}_{d,t}-P^{DA}_{d,t,s},\,0\}
  $$
- 中长期相对现货价差负部：
  $$
  \alpha^{-}_{d,t,s}=\max\{P^{DA}_{d,t,s}-P^{LT}_{d,t},\,0\}
  $$

则有
$$
P^{LT}_{d,t}-P^{DA}_{d,t,s}=\alpha^{+}_{d,t,s}-\alpha^{-}_{d,t,s}
$$

---

## 1.3 优化变量（决策变量）

### （1）申报决策变量

- $Q^{bid}_{d,t,k}$：日期 $d$、时间点 $t$、第 $k$ 段的申报电量，单位：MWh。
- $P^{bid}_{d,t,k}$：日期 $d$、时间点 $t$、第 $k$ 段的申报电价，单位：元/MWh。

### （2）出清状态决策变量

- $x_{d,t,k}\in\{0,1\}$：日期 $d$、时间点 $t$、第 $k$ 段是否成交的二元变量。
  - $x_{d,t,k}=1$ 表示该段成交；
  - $x_{d,t,k}=0$ 表示该段不成交。

### （3）场景相关辅助决策变量

- $Q^{clr}_{d,t,k}$：日期 $d$、时间点 $t$、第 $k$ 段出清电量，单位：MWh。
- $Q^{LT,clr}_{d,t}$：日期 $d$、时间点 $t$ 的旬度中长期市场总出清电量，单位：MWh。
- $Q^{LT,bid}_{d,t}$：日期 $d$、时间点 $t$ 的旬度中长期市场总申报电量，单位：MWh。

- $Q^{def}_{d,t}$：日期 $d$、时间点 $t$ 的旬度集中竞价缺额电量，单位：MWh。
- $Q^{exc}_{d,t}$：日期 $d$、时间点 $t$ 的旬度集中竞价超额电量，单位：MWh。
- $Q^{net}_{d,t}$：日期 $d$、时间点 $t$ 的中长期净合约电量，单位：MWh。
- $Q^{dev,L}_{d,t}$：日期 $d$、时间点 $t$ 的中长期曲线低偏差电量，单位：MWh。
- $Q^{dev,H}_{d,t}$：日期 $d$、时间点 $t$ 的中长期曲线高偏差电量，单位：MWh。

> 说明：由于题目给定“实际用电量已知”，因此考核电量只由申报量与出清量决定，不再随场景变化；不确定性仅体现在场景化的日前现货价格 $P^{DA}_{d,t,s}$ 中，从而影响各项成本的场景值。

---

## 1.4 中间变量（辅助表达）

- 场景 $s$ 下的价差成本：
  $$
  C^{spread}_{d,t,s}
  $$
- 场景 $s$ 下的缺额回收成本：
  $$
  C^{def}_{d,t,s}
  $$
- 场景 $s$ 下的超额回收成本：
  $$
  C^{exc}_{d,t,s}
  $$
- 场景 $s$ 下的低偏差回收成本：
  $$
  C^{dev,L}_{d,t,s}
  $$
- 场景 $s$ 下的高偏差回收成本：
  $$
  C^{dev,H}_{d,t,s}
  $$

- 场景 $s$ 下总成本：
  $$
  C_{d,s}
  $$

- 期望总成本：
  $$
  \mathbb E[C_d]\approx \sum_{s\in S}p_s C_{d,s}
  $$

---

# 2. **约束条件**

## 2.1 申报分段与总量约束

### （1）两段申报电量相等约束
若规则要求两段电量相等，则
$$
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2},\qquad \forall t\in T
$$

### （2）总申报电量定义
$$
Q^{LT,bid}_{d,t}=\sum_{k\in K}Q^{bid}_{d,t,k},\qquad \forall t\in T
$$

### （3）申报电量上下限约束
$$
0\le Q^{bid}_{d,t,k},\qquad \forall t\in T,\ k\in K
$$
$$
0\le Q^{LT,bid}_{d,t}\le Q^{bid,\max}_{d,t},\qquad \forall t\in T
$$

### （4）申报电价上下限约束
$$
P^{bid,\min}_{d,t}\le P^{bid}_{d,t,k}\le P^{bid,\max}_{d,t},\qquad \forall t\in T,\ k\in K
$$

---

## 2.2 出清逻辑约束

由于旬度中长期市场出清价格 $P^{LT}_{d,t}$ 已知，买入侧可通过申报价格控制某段是否成交。用二元变量 $x_{d,t,k}$ 表示是否成交，并用 Big-$M$ 约束联立。

### （1）价格与成交状态逻辑一致性

当 $x_{d,t,k}=1$ 时，报价必须不低于出清价；当 $x_{d,t,k}=0$ 时，报价必须不高于出清价。可写为：
$$
P^{bid}_{d,t,k}\ge P^{LT}_{d,t}+\varepsilon-M^P(1-x_{d,t,k}),\qquad \forall t\in T,\ k\in K
$$
$$
P^{bid}_{d,t,k}\le P^{LT}_{d,t}-\varepsilon+M^P x_{d,t,k},\qquad \forall t\in T,\ k\in K
$$

### （2）分段出清电量定义

由于成交则该段申报电量全部出清，不成交则为零，因此：
$$
Q^{clr}_{d,t,k}\le Q^{bid}_{d,t,k},\qquad \forall t\in T,\ k\in K
$$
$$
Q^{clr}_{d,t,k}\le Q^{bid,\max}_{d,t}\,x_{d,t,k},\qquad \forall t\in T,\ k\in K
$$
$$
Q^{clr}_{d,t,k}\ge Q^{bid}_{d,t,k}-Q^{bid,\max}_{d,t}(1-x_{d,t,k}),\qquad \forall t\in T,\ k\in K
$$
$$
Q^{clr}_{d,t,k}\ge 0,\qquad \forall t\in T,\ k\in K
$$

于是得到
- 若 $x_{d,t,k}=1$，则 $Q^{clr}_{d,t,k}=Q^{bid}_{d,t,k}$；
- 若 $x_{d,t,k}=0$，则 $Q^{clr}_{d,t,k}=0$。

### （3）总出清电量定义
$$
Q^{LT,clr}_{d,t}=\sum_{k\in K}Q^{clr}_{d,t,k},\qquad \forall t\in T
$$

---

## 2.3 考核电量定义约束

### （1）旬度集中竞价缺额电量
根据规则，“申报量低于实际用电量的 $30\%$”产生缺额：
$$
Q^{def}_{d,t}\ge 0.3\,Q^{act}_{d,t}-Q^{LT,bid}_{d,t},\qquad \forall t\in T
$$
$$
Q^{def}_{d,t}\ge 0,\qquad \forall t\in T
$$

该组约束等价表示
$$
Q^{def}_{d,t}=\max\{0,\ 0.3\,Q^{act}_{d,t}-Q^{LT,bid}_{d,t}\}
$$

### （2）旬度集中竞价超额电量
根据规则，“申报量高于实际用电量的 $108\%$”产生超额：
$$
Q^{exc}_{d,t}\ge Q^{LT,bid}_{d,t}-1.08\,Q^{act}_{d,t},\qquad \forall t\in T
$$
$$
Q^{exc}_{d,t}\ge 0,\qquad \forall t\in T
$$

即
$$
Q^{exc}_{d,t}=\max\{0,\ Q^{LT,bid}_{d,t}-1.08\,Q^{act}_{d,t}\}
$$

### （3）净合约电量定义
$$
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clr}_{d,t},\qquad \forall t\in T
$$

结合 $Q^{above}_{d,t}=0.6Q^{act}_{d,t}$，可写为
$$
Q^{net}_{d,t}=0.6\,Q^{act}_{d,t}+Q^{LT,clr}_{d,t},\qquad \forall t\in T
$$

### （4）中长期曲线低偏差电量
当净合约电量低于实际用电量的 $80\%$ 时：
$$
Q^{dev,L}_{d,t}\ge 0.8\,Q^{act}_{d,t}-Q^{net}_{d,t},\qquad \forall t\in T
$$
$$
Q^{dev,L}_{d,t}\ge 0,\qquad \forall t\in T
$$

即
$$
Q^{dev,L}_{d,t}=\max\{0,\ 0.8\,Q^{act}_{d,t}-Q^{net}_{d,t}\}
$$

### （5）中长期曲线高偏差电量
当净合约电量高于实际用电量的 $115\%$ 时：
$$
Q^{dev,H}_{d,t}\ge Q^{net}_{d,t}-1.15\,Q^{act}_{d,t},\qquad \forall t\in T
$$
$$
Q^{dev,H}_{d,t}\ge 0,\qquad \forall t\in T
$$

即
$$
Q^{dev,H}_{d,t}=\max\{0,\ Q^{net}_{d,t}-1.15\,Q^{act}_{d,t}\}
$$

---

## 2.4 场景概率约束

$$
p_s\ge 0,\qquad \forall s\in S
$$
$$
\sum_{s\in S}p_s=1
$$

若采用等概率蒙特卡洛离散化，则直接取
$$
p_s=\frac1N,\qquad \forall s\in S
$$

---

# 3. **目标函数分析**

目标是：在已知中长期市场出清价、已知实际用电量、已知日前现货价格预测及其正态误差分布的条件下，选择各时点各分段的**申报电量**与**申报电价**，并由此决定**出清电量**，使得**期望总成本最小**。

---

## 3.1 不确定性建模与期望值离散化

日前现货市场价格并非确定值，而是由预测值叠加随机误差得到。对每个场景 $s$：

$$
P^{DA}_{d,t,s}=\hat P^{DA}_{d,t}+\sigma_{d,t}\xi_{d,t,s},\qquad \xi_{d,t,s}\sim N(0,1)
$$

因此，原始随机优化中的期望目标
$$
\min \ \mathbb E[C_d]
$$
通过场景离散化后近似转化为
$$
\min \ \sum_{s\in S}p_s C_{d,s}
$$

其中 $C_{d,s}$ 为场景 $s$ 下全天总成本。

---

## 3.2 场景总成本构成

对任一场景 $s$，总成本由五部分组成：

$$
C_{d,s}=\sum_{t\in T}\Big(
C^{spread}_{d,t,s}
+ C^{def}_{d,t,s}
+ C^{exc}_{d,t,s}
+ C^{dev,L}_{d,t,s}
+ C^{dev,H}_{d,t,s}
\Big)
$$

下面逐项说明。

---

## 3.3 中长期与现货价差成本

### 经济含义
若在旬度中长期市场买入电量 $Q^{LT,clr}_{d,t}$，相对于该部分完全在日前现货市场采购，会产生价差成本。  
- 若 $P^{LT}_{d,t}>P^{DA}_{d,t,s}$，则中长期购电更贵，形成成本；
- 若 $P^{LT}_{d,t}<P^{DA}_{d,t,s}$，则中长期购电更便宜，形成收益（负成本）。

### 数学表达
$$
C^{spread}_{d,t,s}=(P^{LT}_{d,t}-P^{DA}_{d,t,s})Q^{LT,clr}_{d,t}
$$

利用预处理系数，也可写为
$$
C^{spread}_{d,t,s}=(\alpha^{+}_{d,t,s}-\alpha^{-}_{d,t,s})Q^{LT,clr}_{d,t}
$$

---

## 3.4 旬度集中竞价缺额回收成本

### 经济含义
若总申报电量低于实际用电量的 $30\%$，则缺额部分需要按规则回收。只有在中长期价格高于现货价格时，该项才体现为正成本。

### 数学表达
原始形式为
$$
C^{def}_{d,t,s}=1.5\cdot \max\{P^{LT}_{d,t}-P^{DA}_{d,t,s},\,0\}\cdot Q^{def}_{d,t}
$$

利用 $\alpha^{+}_{d,t,s}$ 写成线性系数形式：
$$
C^{def}_{d,t,s}=1.5\,\alpha^{+}_{d,t,s}\,Q^{def}_{d,t}
$$

---

## 3.5 旬度集中竞价超额回收成本

### 经济含义
若总申报电量超过实际用电量的 $108\%$，则超额部分需要按规则回收。只有在现货价格高于中长期价格时，该项才体现为正成本。

### 数学表达
原始形式为
$$
C^{exc}_{d,t,s}=1.2\cdot \max\{P^{DA}_{d,t,s}-P^{LT}_{d,t},\,0\}\cdot Q^{exc}_{d,t}
$$

利用 $\alpha^{-}_{d,t,s}$ 写为
$$
C^{exc}_{d,t,s}=1.2\,\alpha^{-}_{d,t,s}\,Q^{exc}_{d,t}
$$

---

## 3.6 中长期曲线低偏差回收成本

### 经济含义
若净合约电量低于实际用电量的 $80\%$，则低偏差部分受到考核。该考核在中长期价格高于现货价格时形成正成本。

### 数学表达
原始形式为
$$
C^{dev,L}_{d,t,s}=1.1\cdot \max\{P^{LT}_{d,t}-P^{DA}_{d,t,s},\,0\}\cdot Q^{dev,L}_{d,t}
$$

即
$$
C^{dev,L}_{d,t,s}=1.1\,\alpha^{+}_{d,t,s}\,Q^{dev,L}_{d,t}
$$

---

## 3.7 中长期曲线高偏差回收成本

### 经济含义
若净合约电量高于实际用电量的 $115\%$，则高偏差部分受到考核。该考核在现货价格高于中长期价格时形成正成本。

### 数学表达
原始形式为
$$
C^{dev,H}_{d,t,s}=0.9\cdot \max\{P^{DA}_{d,t,s}-P^{LT}_{d,t},\,0\}\cdot Q^{dev,H}_{d,t}
$$

即
$$
C^{dev,H}_{d,t,s}=0.9\,\alpha^{-}_{d,t,s}\,Q^{dev,H}_{d,t}
$$

---

## 3.8 期望总成本目标函数

综上，优化目标为最小化期望总成本：

$$
\min Z=\sum_{s\in S}p_s C_{d,s}
$$

展开后为

$$
\min Z=
\sum_{s\in S}p_s
\sum_{t\in T}
\Big[
(P^{LT}_{d,t}-P^{DA}_{d,t,s})Q^{LT,clr}_{d,t}
+1.5\,\alpha^{+}_{d,t,s}Q^{def}_{d,t}
+1.2\,\alpha^{-}_{d,t,s}Q^{exc}_{d,t}
+1.1\,\alpha^{+}_{d,t,s}Q^{dev,L}_{d,t}
+0.9\,\alpha^{-}_{d,t,s}Q^{dev,H}_{d,t}
\Big]
$$

等价地，也可以将场景求和与时点求和交换，写成：

$$
\min Z=
\sum_{t\in T}
\sum_{s\in S}p_s
\Big[
(P^{LT}_{d,t}-P^{DA}_{d,t,s})Q^{LT,clr}_{d,t}
+1.5\,\alpha^{+}_{d,t,s}Q^{def}_{d,t}
+1.2\,\alpha^{-}_{d,t,s}Q^{exc}_{d,t}
+1.1\,\alpha^{+}_{d,t,s}Q^{dev,L}_{d,t}
+0.9\,\alpha^{-}_{d,t,s}Q^{dev,H}_{d,t}
\Big]
$$

---

# 完整模型汇总

为便于直接使用，现将模型简洁汇总如下。

## 优化目标
$$
\min Z=
\sum_{s\in S}p_s
\sum_{t\in T}
\Big[
(P^{LT}_{d,t}-P^{DA}_{d,t,s})Q^{LT,clr}_{d,t}
+1.5\,\alpha^{+}_{d,t,s}Q^{def}_{d,t}
+1.2\,\alpha^{-}_{d,t,s}Q^{exc}_{d,t}
+1.1\,\alpha^{+}_{d,t,s}Q^{dev,L}_{d,t}
+0.9\,\alpha^{-}_{d,t,s}Q^{dev,H}_{d,t}
\Big]
$$

其中
$$
P^{DA}_{d,t,s}=\hat P^{DA}_{d,t}+\sigma_{d,t}\xi_{d,t,s},\qquad \xi_{d,t,s}\sim N(0,1)
$$
$$
\alpha^{+}_{d,t,s}=\max\{P^{LT}_{d,t}-P^{DA}_{d,t,s},0\},\qquad
\alpha^{-}_{d,t,s}=\max\{P^{DA}_{d,t,s}-P^{LT}_{d,t},0\}
$$

## 约束条件

$$
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2},\qquad \forall t\in T
$$

$$
Q^{LT,bid}_{d,t}=\sum_{k\in K}Q^{bid}_{d,t,k},\qquad \forall t\in T
$$

$$
0\le Q^{bid}_{d,t,k},\qquad \forall t\in T,\ k\in K
$$

$$
0\le Q^{LT,bid}_{d,t}\le Q^{bid,\max}_{d,t},\qquad \forall t\in T
$$

$$
P^{bid,\min}_{d,t}\le P^{bid}_{d,t,k}\le P^{bid,\max}_{d,t},\qquad \forall t\in T,\ k\in K
$$

$$
P^{bid}_{d,t,k}\ge P^{LT}_{d,t}+\varepsilon-M^P(1-x_{d,t,k}),\qquad \forall t\in T,\ k\in K
$$

$$
P^{bid}_{d,t,k}\le P^{LT}_{d,t}-\varepsilon+M^P x_{d,t,k},\qquad \forall t\in T,\ k\in K
$$

$$
x_{d,t,k}\in\{0,1\},\qquad \forall t\in T,\ k\in K
$$

$$
Q^{clr}_{d,t,k}\le Q^{bid}_{d,t,k},\qquad \forall t\in T,\ k\in K
$$

$$
Q^{clr}_{d,t,k}\le Q^{bid,\max}_{d,t}x_{d,t,k},\qquad \forall t\in T,\ k\in K
$$

$$
Q^{clr}_{d,t,k}\ge Q^{bid}_{d,t,k}-Q^{bid,\max}_{d,t}(1-x_{d,t,k}),\qquad \forall t\in T,\ k\in K
$$

$$
Q^{clr}_{d,t,k}\ge 0,\qquad \forall t\in T,\ k\in K
$$

$$
Q^{LT,clr}_{d,t}=\sum_{k\in K}Q^{clr}_{d,t,k},\qquad \forall t\in T
$$

$$
Q^{def}_{d,t}\ge 0.3Q^{act}_{d,t}-Q^{LT,bid}_{d,t},\qquad \forall t\in T
$$

$$
Q^{def}_{d,t}\ge 0,\qquad \forall t\in T
$$

$$
Q^{exc}_{d,t}\ge Q^{LT,bid}_{d,t}-1.08Q^{act}_{d,t},\qquad \forall t\in T
$$

$$
Q^{exc}_{d,t}\ge 0,\qquad \forall t\in T
$$

$$
Q^{net}_{d,t}=0.6Q^{act}_{d,t}+Q^{LT,clr}_{d,t},\qquad \forall t\in T
$$

$$
Q^{dev,L}_{d,t}\ge 0.8Q^{act}_{d,t}-Q^{net}_{d,t},\qquad \forall t\in T
$$

$$
Q^{dev,L}_{d,t}\ge 0,\qquad \forall t\in T
$$

$$
Q^{dev,H}_{d,t}\ge Q^{net}_{d,t}-1.15Q^{act}_{d,t},\qquad \forall t\in T
$$

$$
Q^{dev,H}_{d,t}\ge 0,\qquad \forall t\in T
$$

$$
p_s\ge 0,\qquad \forall s\in S,\qquad \sum_{s\in S}p_s=1
$$

---

# 模型输出含义

该优化模型求解后，可以直接得到：

- 各时间点各分段的**申报电量**：
  $$
  Q^{bid}_{d,t,k}
  $$
- 各时间点各分段的**申报电价**：
  $$
  P^{bid}_{d,t,k}
  $$
- 各时间点各分段的**出清电量**：
  $$
  Q^{clr}_{d,t,k}
  $$
- 各时间点总**旬度中长期出清电量**：
  $$
  Q^{LT,clr}_{d,t}
  $$

其中，若某段 $x_{d,t,k}=1$，则该段报价会被模型推到高于出清价的可行区域，从而成交；若 $x_{d,t,k}=0$，则该段报价会落在低于出清价的可行区域，从而不成交。

如果你愿意，我下一步可以继续把这个模型进一步整理成：
1. **标准混合整数线性规划（MILP）形式**，或  
2. **可直接放进 Gurobi / CPLEX / Pyomo 的代码形式**。
```python
import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于 Gurobi 求解考虑不确定性的电力市场申报策略优化问题（随机规划场景法）。
    """
    
    # --- 1. 数据预处理与参数提取 ---
    T = boundary_conditions['num_time_steps']
    S = boundary_conditions['num_segments']
    W = boundary_conditions['num_scenarios']
    
    # 场景概率
    pi = boundary_conditions['scenario_probabilities'] # 长度为 W 的列表
    
    # 时间序列数据 (确定性)
    series = boundary_conditions['market_series_data']
    Q_actual = series['actual_consumption']
    Q_above = series['contract_base_quantity']
    P_bid_max = series['bid_price_upper_bound']
    P_bid_min = series['bid_price_lower_bound']
    Q_bid_max = series['bid_quantity_upper_bound']
    
    # 场景数据 (T x W)
    scenarios = boundary_conditions['market_scenarios']
    P_LT = scenarios['lt_clearing_price'] # P_LT[t][w]
    P_DA = scenarios['da_spot_price']     # P_DA[t][w]
    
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

    # 预计算惩罚系数 lambda (T x W)
    lambda_deficit = [[max(0, k_deficit * (P_LT[t][w] - P_DA[t][w])) for w in range(W)] for t in range(T)]
    lambda_excess = [[max(0, k_excess * (P_DA[t][w] - P_LT[t][w])) for w in range(W)] for t in range(T)]
    lambda_low = [[max(0, k_dev_low * (P_LT[t][w] - P_DA[t][w])) for w in range(W)] for t in range(T)]
    lambda_high = [[max(0, k_dev_high * (P_DA[t][w] - P_LT[t][w])) for w in range(W)] for t in range(T)]

    # 创建模型
    model = gp.Model("Stochastic_Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # 2.1 确定性决策变量 (Here and Now)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    P_bid = model.addVars(T, S, lb=-GRB.INFINITY, name="P_bid")
    Q_LT_bid = model.addVars(T, lb=0.0, name="Q_LT_bid")
    Q_deficit = model.addVars(T, lb=0.0, name="Q_deficit")
    Q_excess = model.addVars(T, lb=0.0, name="Q_excess")
    
    # 2.2 场景依赖变量 (Wait and See)
    x = model.addVars(T, S, W, vtype=GRB.BINARY, name="x")
    Q_clear = model.addVars(T, S, W, lb=0.0, name="Q_clear")
    Q_LT_clear = model.addVars(T, W, lb=0.0, name="Q_LT_clear")
    Q_net = model.addVars(T, W, lb=-GRB.INFINITY, name="Q_net")
    Q_dev_low = model.addVars(T, W, lb=0.0, name="Q_dev_low")
    Q_dev_high = model.addVars(T, W, lb=0.0, name="Q_dev_high")

    # --- 3. 定义约束 ---
    
    M_price = 10000.0 # 价格大M
    M_qty = max(Q_bid_max) * 1.5 # 电量大M
    epsilon = 1e-4 # 极小正数
    
    for t in range(T):
        # 2.1 确定性申报约束
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        for s in range(S):
            model.addConstr(P_bid[t, s] >= P_bid_min[t], name=f"P_bid_min_{t}_{s}")
            model.addConstr(P_bid[t, s] <= P_bid_max[t], name=f"P_bid_max_{t}_{s}")
            
        # 2.3 考核电量计算约束 (确定性部分)
        model.addConstr(Q_deficit[t] >= ratio_deficit * Q_actual[t] - Q_LT_bid[t], name=f"Deficit_Calc_{t}")
        model.addConstr(Q_excess[t] >= Q_LT_bid[t] - ratio_excess * Q_actual[t], name=f"Excess_Calc_{t}")
        
        for w in range(W):
            # 2.2 场景依赖的市场出清逻辑约束
            for s in range(S):
                # 成交状态判定
                model.addConstr(P_bid[t, s] - P_LT[t][w] <= M_price * x[t, s, w], name=f"Clear_Logic_1_{t}_{s}_{w}")
                model.addConstr(P_LT[t][w] - P_bid[t, s] <= M_price * (1 - x[t, s, w]) - epsilon, name=f"Clear_Logic_2_{t}_{s}_{w}")
                
                # 分段成交电量
                model.addConstr(Q_clear[t, s, w] <= M_qty * x[t, s, w], name=f"Q_clear_1_{t}_{s}_{w}")
                model.addConstr(Q_clear[t, s, w] <= Q_bid[t, s], name=f"Q_clear_2_{t}_{s}_{w}")
                model.addConstr(Q_clear[t, s, w] >= Q_bid[t, s] - M_qty * (1 - x[t, s, w]), name=f"Q_clear_3_{t}_{s}_{w}")
                
            # 总成交电量
            model.addConstr(Q_LT_clear[t, w] == gp.quicksum(Q_clear[t, s, w] for s in range(S)), name=f"Total_Clear_Def_{t}_{w}")
            
            # 2.3 考核电量计算约束 (场景依赖部分)
            model.addConstr(Q_net[t, w] == Q_above[t] + Q_LT_clear[t, w], name=f"Net_Contract_Def_{t}_{w}")
            model.addConstr(Q_dev_low[t, w] >= ratio_dev_low * Q_actual[t] - Q_net[t, w], name=f"Dev_Low_Calc_{t}_{w}")
            model.addConstr(Q_dev_high[t, w] >= Q_net[t, w] - ratio_dev_high * Q_actual[t], name=f"Dev_High_Calc_{t}_{w}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    for w in range(W):
        scenario_cost = 0
        for t in range(T):
            scenario_cost += (P_LT[t][w] - P_DA[t][w]) * Q_LT_clear[t, w]
            scenario_cost += lambda_deficit[t][w] * Q_deficit[t]
            scenario_cost += lambda_excess[t][w] * Q_excess[t]
            scenario_cost += lambda_low[t][w] * Q_dev_low[t, w]
            scenario_cost += lambda_high[t][w] * Q_dev_high[t, w]
        obj_expr += pi[w] * scenario_cost

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        bidding_strategy_per_time = []
        
        for t in range(T):
            q_lt_bid_val = Q_LT_bid[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            
            segments_data = []
            for s in range(S):
                segments_data.append({
                    "segment_index": s + 1,
                    "bid_quantity": Q_bid[t, s].X,
                    "bid_price": P_bid[t, s].X
                })
            
            time_result = {
                "time_index": t,
                "total_bid_quantity": q_lt_bid_val,
                "segments": segments_data,
                "deterministic_quantities": {
                    "deficit_q": q_deficit_val,
                    "excess_q": q_excess_val
                }
            }
            bidding_strategy_per_time.append(time_result)
            
        results = {
            "expected_objective_value": model.ObjVal,
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")
```
# gemini Final result
以下是考虑日前现货市场价格不确定性的电力市场交易策略数学优化模型。为了避免符号冲突，我们将原模型中的申报分段下标由 $s$ 更改为 $k$，并将 $s$ 用于表示离散化抽样生成的场景。

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $k \in K$: 申报分段集合，$K = \{1, 2\}$。
*   $s \in S$: 场景集合，$S = \{1, 2, ..., N\}$，用于表示日前现货市场价格不确定性的离散抽样样本。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $\hat{P}^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格基准值，单位：元/MWh。
*   $\omega_s$: 场景 $s$ 下的价格不确定性偏差，从正态分布 $N(0, 0.5)$ 中抽样得到。
*   $P^{DA}_{d,t,s}$: 场景 $s$ 下特定日期 $d$ 时间点 $t$ 的日前现货市场价格，计算方式为 $P^{DA}_{d,t,s} = \hat{P}^{DA}_{d,t} + \omega_s$，单位：元/MWh。
*   $p_s$: 场景 $s$ 发生的概率，根据离散化抽样方法，$p_s = 1/N$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。
*   $\epsilon$: 一个极小的正数，用于严格不等式约束的转化。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,k}$: 特定日期 $d$ 时间点 $t$ 第 $k$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,k}$: 特定日期 $d$ 时间点 $t$ 第 $k$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,k} \in \{0, 1\}$: 第 $k$ 段是否成交的二进制决策变量（1表示成交，0表示不成交）。

#### 1.4 中间变量（辅助表达）
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{clear}_{d,t,k}$: 第 $k$ 段的成交电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{k \in K} Q^{bid}_{d,t,k}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,k} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, k \in K$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束
1.  **成交电量计算**：
    $$Q^{clear}_{d,t,k} = x_{d,t,k} \cdot Q^{bid}_{d,t,k}, \quad \forall t \in T, k \in K$$
2.  **总成交电量**：
    $$Q^{LT,clear}_{d,t} = \sum_{k \in K} Q^{clear}_{d,t,k}, \quad \forall t \in T$$
3.  **报价与成交逻辑一致性约束**（买入方向）：
    $$P^{bid}_{d,t,k} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,k}), \quad \forall t \in T, k \in K$$
    $$P^{bid}_{d,t,k} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,k}, \quad \forall t \in T, k \in K$$
    *(注：$M$ 为一个足够大的正数，用于大M法线性化)*

#### 2.3 考核电量计算约束
1.  **缺额电量**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad Q^{deficit}_{d,t} \geq 0, \quad \forall t \in T$$
2.  **超额电量**：
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad Q^{excess}_{d,t} \geq 0, \quad \forall t \in T$$
3.  **净合约电量定义**：
    $$Q^{net}_{d,t} = 0.6 \cdot Q^{actual}_{d,t} + Q^{LT,clear}_{d,t}, \quad \forall t \in T$$
4.  **低偏差电量**：
    $$Q^{dev,low}_{d,t} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \quad Q^{dev,low}_{d,t} \geq 0, \quad \forall t \in T$$
5.  **高偏差电量**：
    $$Q^{dev,high}_{d,t} \geq Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}, \quad Q^{dev,high}_{d,t} \geq 0, \quad \forall t \in T$$

---

### 3. 目标函数分析

由于日前现货价格存在不确定性，我们将目标函数设定为**最小化所有场景下的期望总成本**。通过离散化抽样，期望值转化为各场景成本的概率加权求和。

对于任意场景 $s \in S$，其对应的成本构成如下：
1.  **套利成本**：$C_{spread,s} = \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t,s}) \cdot Q^{LT,clear}_{d,t}$
2.  **缺额回收成本**：$C_{deficit,s} = \sum_{t \in T} \max(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,s})) \cdot Q^{deficit}_{d,t}$
3.  **超额回收成本**：$C_{excess,s} = \sum_{t \in T} \max(0, 1.2 \cdot (P^{DA}_{d,t,s} - P^{LT}_{d,t})) \cdot Q^{excess}_{d,t}$
4.  **低偏差回收成本**：$C_{dev,low,s} = \sum_{t \in T} \max(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,s})) \cdot Q^{dev,low}_{d,t}$
5.  **高偏差回收成本**：$C_{dev,high,s} = \sum_{t \in T} \max(0, 0.9 \cdot (P^{DA}_{d,t,s} - P^{LT}_{d,t})) \cdot Q^{dev,high}_{d,t}$

#### 综合目标函数（期望成本最小化）

$$
\min \quad \mathbb{E}[Z] \approx \sum_{s=1}^N p_s \left( C_{spread,s} + C_{deficit,s} + C_{excess,s} + C_{dev,low,s} + C_{dev,high,s} \right)
$$

展开形式为：
$$
\begin{aligned}
\min \sum_{s=1}^N \frac{1}{N} \sum_{t \in T} \Bigg[ & (P^{LT}_{d,t} - P^{DA}_{d,t,s}) \cdot Q^{LT,clear}_{d,t} \\
& + \max(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,s})) \cdot Q^{deficit}_{d,t} \\
& + \max(0, 1.2 \cdot (P^{DA}_{d,t,s} - P^{LT}_{d,t})) \cdot Q^{excess}_{d,t} \\
& + \max(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,s})) \cdot Q^{dev,low}_{d,t} \\
& + \max(0, 0.9 \cdot (P^{DA}_{d,t,s} - P^{LT}_{d,t})) \cdot Q^{dev,high}_{d,t} \Bigg]
\end{aligned}
$$

*注：由于 $P^{LT}_{d,t}$ 和 $P^{DA}_{d,t,s}$ 在抽样生成场景后均为已知常数，目标函数中的 $\max(0, \cdot)$ 项在优化求解前即可计算为确定的非负系数，从而保持了模型的线性特征。*
# gemini Final result
作为一名专业的电力市场交易员，针对您提出的考虑日前现货市场价格不确定性的需求，我将原有的确定性模型改进为**随机优化模型（Stochastic Optimization Model）**。

由于日前现货价格存在服从正态分布的偏差，原模型中基于固定价差的惩罚成本将转化为**期望惩罚成本**。根据正态分布的性质，我们可以将包含不确定性的 $\max(0, x)$ 函数转化为解析的期望表达式。

以下是改进后的考虑不确定性的数学优化模型：

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $P^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格均值，单位：元/MWh。
*   $\sigma^2$: 日前现货市场预测价格的不确定性偏差方差，已知 $\sigma^2 = 0.5$（即标准差 $\sigma = \sqrt{0.5}$）。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s} \in \{0, 1\}$: 第 $s$ 段是否成交的二进制决策变量（1为成交，0为不成交）。

#### 1.4 中间变量（辅助表达）
*   $\tilde{P}^{DA}_{d,t}$: 实际日前现货市场价格随机变量，$\tilde{P}^{DA}_{d,t} \sim N(P^{DA}_{d,t}, \sigma^2)$。
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束
由于出清价格 $P^{LT}_{d,t}$ 已知，成交状态 $x_{d,t,s}$ 与申报价格 $P^{bid}_{d,t,s}$ 之间存在严格的逻辑对应关系（买方逻辑）：
1.  **成交电量计算**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T$$
2.  **报价与成交状态的逻辑一致性**（$\epsilon$ 为极小正数）：
    $$P^{bid}_{d,t,s} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,s}, \quad \forall t \in T, s \in S$$
    *(注：$M$ 为足够大的常数，此约束确保当 $x=1$ 时报价高于出清价，当 $x=0$ 时报价低于出清价)*

#### 2.3 考核电量计算约束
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

目标是**最小化期望总成本 $\mathbb{E}[Z]$**。由于现货价格 $\tilde{P}^{DA}_{d,t}$ 是随机变量，我们需要计算各项成本的数学期望。

引入标准正态分布的累积分布函数 $\Phi(\cdot)$ 和概率密度函数 $\phi(\cdot)$。定义标准化变量 $z_{d,t} = \frac{P^{LT}_{d,t} - P^{DA}_{d,t}}{\sigma}$。

根据正态分布的部分期望公式：
*   $\mathbb{E}[\max(0, P^{LT}_{d,t} - \tilde{P}^{DA}_{d,t})] = (P^{LT}_{d,t} - P^{DA}_{d,t})\Phi(z_{d,t}) + \sigma\phi(z_{d,t}) \triangleq E^{LT>DA}_{d,t}$
*   $\mathbb{E}[\max(0, \tilde{P}^{DA}_{d,t} - P^{LT}_{d,t})] = (P^{DA}_{d,t} - P^{LT}_{d,t})\Phi(-z_{d,t}) + \sigma\phi(-z_{d,t}) \triangleq E^{DA>LT}_{d,t}$

目标函数各项期望分解如下：

1.  **期望套利成本**：
    $$\mathbb{E}[C_{spread}] = \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t}) \cdot Q^{LT,clear}_{d,t}$$
    *(注：由于 $\tilde{P}^{DA}_{d,t}$ 是线性项，其期望直接等于均值)*

2.  **期望缺额回收成本**：
    $$\mathbb{E}[C_{deficit}] = \sum_{t \in T} 1.5 \cdot E^{LT>DA}_{d,t} \cdot Q^{deficit}_{d,t}$$

3.  **期望超额回收成本**：
    $$\mathbb{E}[C_{excess}] = \sum_{t \in T} 1.2 \cdot E^{DA>LT}_{d,t} \cdot Q^{excess}_{d,t}$$

4.  **期望低偏差回收成本**：
    $$\mathbb{E}[C_{dev,low}] = \sum_{t \in T} 1.1 \cdot E^{LT>DA}_{d,t} \cdot Q^{dev,low}_{d,t}$$

5.  **期望高偏差回收成本**：
    $$\mathbb{E}[C_{dev,high}] = \sum_{t \in T} 0.9 \cdot E^{DA>LT}_{d,t} \cdot Q^{dev,high}_{d,t}$$

#### 综合目标函数
$$
\min \quad \mathbb{E}[Z] = \mathbb{E}[C_{spread}] + \mathbb{E}[C_{deficit}] + \mathbb{E}[C_{excess}] + \mathbb{E}[C_{dev,low}] + \mathbb{E}[C_{dev,high}]
$$

**经济含义**：通过引入正态分布的解析期望，模型不再依赖于单一的现货预测值来判断是否会产生罚款，而是评估了**产生罚款的概率及其期望损失**。这使得策略在面对现货价格波动时更加稳健，能够在“套利收益”与“潜在的偏差/申报考核风险”之间实现数学意义上的最优平衡。
# gemini Final result
### 1. 符号定义

#### 1.1 集合与下标

*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。
*   $\omega \in \Omega$: 场景集合，用于表示不确定性偏差的离散化场景。

#### 1.2 已知参数（输入数据）

*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $P^{DA,pred}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格，单位：元/MWh。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度以上中长期合约电量（规则设定为 $0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。
*   $\Delta P^{DA}_{\omega}$: 场景 $\omega$ 下的日前现货市场价格不确定性偏差，服从正态分布 $N(0, 0.25)$，单位：元/MWh。
*   $\pi_{\omega}$: 场景 $\omega$ 发生的概率。

#### 1.3 优化变量（决策变量）

*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s}$: 二进制变量，表示特定日期 $d$ 时间点 $t$ 第 $s$ 段是否成交（1为成交，0为不成交）。

#### 1.4 中间变量（由决策变量和参数计算得出）

*   $P^{DA}_{d,t,\omega}$: 场景 $\omega$ 下特定日期 $d$ 时间点 $t$ 的日前现货市场实际价格，计算为 $P^{DA,pred}_{d,t} + \Delta P^{DA}_{\omega}$，单位：元/MWh。
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{clear}_{d,t,s}$: 第 $s$ 段的成交电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束

1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束

1.  **成交电量计算**：
    $$Q^{clear}_{d,t,s} = x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T, s \in S$$
2.  **总成交电量**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} Q^{clear}_{d,t,s}, \quad \forall t \in T$$
3.  **逻辑一致性约束**（引入极小正数 $\epsilon$ 和极大正数 $M$）：
    $$P^{bid}_{d,t,s} - P^{LT}_{d,t} \geq \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} - P^{LT}_{d,t} \leq M \cdot x_{d,t,s} - \epsilon(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$

#### 2.3 考核电量计算约束

1.  **缺额电量**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad \forall t \in T$$
    $$Q^{deficit}_{d,t} \geq 0, \quad \forall t \in T$$
2.  **超额电量**：
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad \forall t \in T$$
    $$Q^{excess}_{d,t} \geq 0, \quad \forall t \in T$$
3.  **净合约电量定义**：
    $$Q^{net}_{d,t} = 0.6 \cdot Q^{actual}_{d,t} + Q^{LT,clear}_{d,t}, \quad \forall t \in T$$
4.  **低偏差电量**：
    $$Q^{dev,low}_{d,t} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \quad \forall t \in T$$
    $$Q^{dev,low}_{d,t} \geq 0, \quad \forall t \in T$$
5.  **高偏差电量**：
    $$Q^{dev,high}_{d,t} \geq Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}, \quad \forall t \in T$$
    $$Q^{dev,high}_{d,t} \geq 0, \quad \forall t \in T$$

---

### 3. 目标函数分析

目标是**最小化期望总成本**。由于日前现货价格存在不确定性，总成本需要在所有场景 $\omega$ 下求期望。

1.  **中长期与现货价差损益（套利成本）**：
    $$C_{spread,\omega} = \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t}$$

2.  **旬度集中竞价缺额回收成本**：
    $$C_{deficit,\omega} = \sum_{t \in T} \max(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})) \cdot Q^{deficit}_{d,t}$$

3.  **旬度集中竞价超额回收成本**：
    $$C_{excess,\omega} = \sum_{t \in T} \max(0, 1.2 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})) \cdot Q^{excess}_{d,t}$$

4.  **中长期曲线偏差回收成本（低偏差）**：
    $$C_{dev,low,\omega} = \sum_{t \in T} \max(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})) \cdot Q^{dev,low}_{d,t}$$

5.  **中长期曲线偏差回收成本（高偏差）**：
    $$C_{dev,high,\omega} = \sum_{t \in T} \max(0, 0.9 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})) \cdot Q^{dev,high}_{d,t}$$

#### 综合目标函数

最小化期望总成本：

$$
\min \quad \mathbb{E}[Z] = \sum_{\omega \in \Omega} \pi_{\omega} \left( C_{spread,\omega} + C_{deficit,\omega} + C_{excess,\omega} + C_{dev,low,\omega} + C_{dev,high,\omega} \right)
$$

展开形式：
$$
\begin{aligned}
\min \sum_{\omega \in \Omega} \pi_{\omega} \sum_{t \in T} \Bigg[ & (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t} \\
& + \max(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})) \cdot Q^{deficit}_{d,t} \\
& + \max(0, 1.2 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})) \cdot Q^{excess}_{d,t} \\
& + \max(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})) \cdot Q^{dev,low}_{d,t} \\
& + \max(0, 0.9 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})) \cdot Q^{dev,high}_{d,t} \Bigg]
\end{aligned}
$$
# gemini Final result
基于您的指令和现有的确定性策略模型，我为您构建了考虑日前现货价格不确定性的**随机规划数学优化模型**。该模型采用场景法（Scenario-based Stochastic Programming）来处理服从正态分布的价格偏差，以最小化期望总成本。

以下是完整的数学优化模型：

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。
*   $\omega \in \Omega$: 现货价格不确定性场景集合。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $P^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格，单位：元/MWh。
*   $\xi_{d,t,\omega}$: 场景 $\omega$ 下特定日期 $d$ 时间点 $t$ 的现货价格随机偏差，通过对正态分布 $N(0, 0.25)$ 抽样生成，单位：元/MWh。
*   $P^{DA}_{d,t,\omega}$: 场景 $\omega$ 下的实际日前现货价格，$P^{DA}_{d,t,\omega} = P^{DA}_{d,t} + \xi_{d,t,\omega}$，单位：元/MWh。
*   $\pi_{\omega}$: 场景 $\omega$ 发生的概率，满足 $\sum_{\omega \in \Omega} \pi_{\omega} = 1$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s} \in \{0, 1\}$: 第 $s$ 段是否成交的二进制决策变量（1为成交，0为不成交）。

#### 1.4 中间变量（辅助表达）
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{clear}_{d,t,s}$: 第 $s$ 段的成交电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束（基于已知 $P^{LT}_{d,t}$）
1.  **成交电量计算**：
    $$Q^{clear}_{d,t,s} = x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T, s \in S$$
2.  **总成交电量**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} Q^{clear}_{d,t,s}, \quad \forall t \in T$$
3.  **报价与成交逻辑一致性约束**（$\epsilon$ 为极小正数）：
    $$P^{bid}_{d,t,s} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,s}, \quad \forall t \in T, s \in S$$
    *(注：$M$ 为足够大的正数，确保 $x_{d,t,s}=1$ 时报价高于出清价，$x_{d,t,s}=0$ 时报价低于出清价)*

#### 2.3 考核电量计算约束（与场景无关）
1.  **缺额电量**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad Q^{deficit}_{d,t} \geq 0, \quad \forall t \in T$$
2.  **超额电量**：
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad Q^{excess}_{d,t} \geq 0, \quad \forall t \in T$$
3.  **净合约电量**：
    $$Q^{net}_{d,t} = 0.6 \cdot Q^{actual}_{d,t} + Q^{LT,clear}_{d,t}, \quad \forall t \in T$$
4.  **低偏差电量**：
    $$Q^{dev,low}_{d,t} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \quad Q^{dev,low}_{d,t} \geq 0, \quad \forall t \in T$$
5.  **高偏差电量**：
    $$Q^{dev,high}_{d,t} \geq Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}, \quad Q^{dev,high}_{d,t} \geq 0, \quad \forall t \in T$$

---

### 3. 目标函数分析

由于现货价格存在不确定性，目标函数转化为**最小化所有场景下的期望总成本**。总成本由套利成本和各项偏差考核成本构成，其中考核成本的触发条件依赖于具体场景下的现货价格与中长期价格的相对大小。

定义场景 $\omega$ 下的各项成本：
1.  **套利成本**：$C_{spread,\omega} = \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t}$
2.  **缺额回收成本**：$C_{deficit,\omega} = \sum_{t \in T} \mathbb{I}(P^{LT}_{d,t} > P^{DA}_{d,t,\omega}) \cdot 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{deficit}_{d,t}$
3.  **超额回收成本**：$C_{excess,\omega} = \sum_{t \in T} \mathbb{I}(P^{DA}_{d,t,\omega} > P^{LT}_{d,t}) \cdot 1.2 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t}) \cdot Q^{excess}_{d,t}$
4.  **低偏差回收成本**：$C_{dev,low,\omega} = \sum_{t \in T} \mathbb{I}(P^{LT}_{d,t} > P^{DA}_{d,t,\omega}) \cdot 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{dev,low}_{d,t}$
5.  **高偏差回收成本**：$C_{dev,high,\omega} = \sum_{t \in T} \mathbb{I}(P^{DA}_{d,t,\omega} > P^{LT}_{d,t}) \cdot 0.9 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t}) \cdot Q^{dev,high}_{d,t}$

**综合期望目标函数**：

$$
\min \quad \mathbb{E}[Z] = \sum_{\omega \in \Omega} \pi_{\omega} \left( C_{spread,\omega} + C_{deficit,\omega} + C_{excess,\omega} + C_{dev,low,\omega} + C_{dev,high,\omega} \right)
$$

展开形式：
$$
\begin{aligned}
\min \sum_{\omega \in \Omega} \pi_{\omega} \sum_{t \in T} \Bigg[ & (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t} \\
& + \max(0, P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot 1.5 \cdot Q^{deficit}_{d,t} \\
& + \max(0, P^{DA}_{d,t,\omega} - P^{LT}_{d,t}) \cdot 1.2 \cdot Q^{excess}_{d,t} \\
& + \max(0, P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot 1.1 \cdot Q^{dev,low}_{d,t} \\
& + \max(0, P^{DA}_{d,t,\omega} - P^{LT}_{d,t}) \cdot 0.9 \cdot Q^{dev,high}_{d,t} \Bigg]
\end{aligned}
$$
*(注：此处将示性函数与价格差合并为 $\max(0, \cdot)$ 形式，便于在优化求解器中通过引入辅助连续变量进行线性化处理。)*
# gemini Final result
根据您的指令，我将为您构建考虑价格不确定性的电力市场交易策略的随机规划数学优化模型。该模型将不确定性偏差纳入考量，并以期望形式表达目标函数。

以下是完整的数学优化模型：

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。

#### 1.2 已知参数（输入数据）
*   $\bar{P}^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场预测出清价格，单位：元/MWh。
*   $\bar{P}^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格，单位：元/MWh。
*   $\xi^{LT}_{d,t}$: 旬度中长期市场出清价格的不确定性偏差，服从正态分布 $\xi^{LT}_{d,t} \sim N(0, 0.25)$。
*   $\xi^{DA}_{d,t}$: 日前现货市场价格的不确定性偏差，服从正态分布 $\xi^{DA}_{d,t} \sim N(0, 0.25)$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量（已知），单位：MWh。
*   $Q^{above}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。

#### 1.4 中间变量（包含随机变量）
*   $P^{LT}_{d,t}$: 实际中长期出清价格随机变量，$P^{LT}_{d,t} = \bar{P}^{LT}_{d,t} + \xi^{LT}_{d,t}$。
*   $P^{DA}_{d,t}$: 实际日前现货价格随机变量，$P^{DA}_{d,t} = \bar{P}^{DA}_{d,t} + \xi^{DA}_{d,t}$。
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{clear}_{d,t,s}$: 第 $s$ 段的实际出清电量（随机变量），单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量（随机变量），单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量（随机变量），单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量（随机变量），单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量（随机变量），单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑（随机变量表达）
由于买方申报价格高于出清价格时方可成交，出清电量取决于随机出清价格：
1.  **分段出清电量**：
    $$Q^{clear}_{d,t,s} = Q^{bid}_{d,t,s} \cdot \mathbb{I}(P^{bid}_{d,t,s} \geq P^{LT}_{d,t}), \quad \forall t \in T, s \in S$$
    *(其中 $\mathbb{I}(\cdot)$ 为示性函数，条件成立为1，否则为0)*
2.  **总出清电量**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} Q^{clear}_{d,t,s}, \quad \forall t \in T$$

#### 2.3 考核电量计算约束
1.  **缺额电量**（仅与申报量有关，为确定性变量）：
    $$Q^{deficit}_{d,t} = \max(0, 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}), \quad \forall t \in T$$
2.  **超额电量**（仅与申报量有关，为确定性变量）：
    $$Q^{excess}_{d,t} = \max(0, Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}), \quad \forall t \in T$$
3.  **净合约电量**（随机变量）：
    $$Q^{net}_{d,t} = Q^{above}_{d,t} + Q^{LT,clear}_{d,t}, \quad \forall t \in T$$
4.  **低偏差电量**（随机变量）：
    $$Q^{dev,low}_{d,t} = \max(0, 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}), \quad \forall t \in T$$
5.  **高偏差电量**（随机变量）：
    $$Q^{dev,high}_{d,t} = \max(0, Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}), \quad \forall t \in T$$

---

### 3. 目标函数分析

目标是**最小化期望总成本**。由于价格和出清电量均为随机变量，总成本需取数学期望 $\mathbb{E}[\cdot]$。

1.  **期望套利成本**：
    $$C_{spread} = \mathbb{E} \left[ \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t}) \cdot Q^{LT,clear}_{d,t} \right]$$
2.  **期望缺额回收成本**：
    $$C_{deficit} = \mathbb{E} \left[ \sum_{t \in T} \max(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t})) \cdot Q^{deficit}_{d,t} \right]$$
3.  **期望超额回收成本**：
    $$C_{excess} = \mathbb{E} \left[ \sum_{t \in T} \max(0, 1.2 \cdot (P^{DA}_{d,t} - P^{LT}_{d,t})) \cdot Q^{excess}_{d,t} \right]$$
4.  **期望低偏差回收成本**：
    $$C_{dev,low} = \mathbb{E} \left[ \sum_{t \in T} \max(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t})) \cdot Q^{dev,low}_{d,t} \right]$$
5.  **期望高偏差回收成本**：
    $$C_{dev,high} = \mathbb{E} \left[ \sum_{t \in T} \max(0, 0.9 \cdot (P^{DA}_{d,t} - P^{LT}_{d,t})) \cdot Q^{dev,high}_{d,t} \right]$$

#### 综合目标函数
$$
\min \quad Z = C_{spread} + C_{deficit} + C_{excess} + C_{dev,low} + C_{dev,high}
$$

展开形式为：
$$
\begin{aligned}
\min \mathbb{E} \Bigg[ \sum_{t \in T} \Bigg( & (P^{LT}_{d,t} - P^{DA}_{d,t}) \cdot Q^{LT,clear}_{d,t} \\
& + \max(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t})) \cdot Q^{deficit}_{d,t} \\
& + \max(0, 1.2 \cdot (P^{DA}_{d,t} - P^{LT}_{d,t})) \cdot Q^{excess}_{d,t} \\
& + \max(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t})) \cdot \max(0, 0.8 \cdot Q^{actual}_{d,t} - (Q^{above}_{d,t} + Q^{LT,clear}_{d,t})) \\
& + \max(0, 0.9 \cdot (P^{DA}_{d,t} - P^{LT}_{d,t})) \cdot \max(0, (Q^{above}_{d,t} + Q^{LT,clear}_{d,t}) - 1.15 \cdot Q^{actual}_{d,t}) \Bigg) \Bigg]
\end{aligned}
$$
*(注：在上述期望模型中，决策变量 $Q^{bid}_{d,t,s}$ 和 $P^{bid}_{d,t,s}$ 通过影响随机变量 $Q^{LT,clear}_{d,t}$ 的概率分布，进而影响整体期望成本。)*
# gemini Final result
以下是考虑日前现货市场价格不确定性的电力市场交易策略数学优化模型。模型通过引入正态分布的部分期望公式，将含有随机变量的非线性目标函数转化为确定性的期望形式。

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $P^{DA}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场预测价格均值，单位：元/MWh。
*   $\sigma$: 日前现货市场预测价格不确定性偏差的标准差，根据已知条件 $\sigma^2 = 0.25$，故 $\sigma = 0.5$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度以上中长期合约电量（设定为 $0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s} \in \{0, 1\}$: 第 $s$ 段是否成交的二进制决策变量（1为成交，0为不成交）。

#### 1.4 中间变量（辅助表达）
*   $\tilde{P}^{DA}_{d,t}$: 真实的日前现货市场价格随机变量，$\tilde{P}^{DA}_{d,t} \sim N(P^{DA}_{d,t}, \sigma^2)$。
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束
已知出清价格 $P^{LT}_{d,t}$，通过申报价格控制成交状态：
1.  **成交电量计算**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T$$
2.  **逻辑一致性约束**（$\epsilon$ 为极小正数）：
    $$P^{bid}_{d,t,s} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,s}, \quad \forall t \in T, s \in S$$
    *(其中 $M$ 为足够大的常数)*

#### 2.3 考核电量计算约束
1.  **缺额与超额电量**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad Q^{deficit}_{d,t} \geq 0, \quad \forall t \in T$$
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad Q^{excess}_{d,t} \geq 0, \quad \forall t \in T$$
2.  **净合约电量**：
    $$Q^{net}_{d,t} = 0.6 \cdot Q^{actual}_{d,t} + Q^{LT,clear}_{d,t}, \quad \forall t \in T$$
3.  **低偏差与高偏差电量**：
    $$Q^{dev,low}_{d,t} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \quad Q^{dev,low}_{d,t} \geq 0, \quad \forall t \in T$$
    $$Q^{dev,high}_{d,t} \geq Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}, \quad Q^{dev,high}_{d,t} \geq 0, \quad \forall t \in T$$

---

### 3. 目标函数分析

由于现货价格 $\tilde{P}^{DA}_{d,t}$ 服从正态分布，目标函数中的 $\max(0, \Delta P)$ 形式需要转化为期望。对于随机变量 $X \sim N(\mu, \sigma^2)$，其截断期望公式为：
$$g(\mu, \sigma) = \mathbb{E}[\max(0, X)] = \mu \Phi\left(\frac{\mu}{\sigma}\right) + \sigma \phi\left(\frac{\mu}{\sigma}\right)$$
其中 $\Phi(\cdot)$ 为标准正态累积分布函数，$\phi(\cdot)$ 为标准正态概率密度函数。

目标是**最小化期望总成本** $\mathbb{E}[Z]$，各项分解如下：

1.  **期望套利成本**：
    $$\mathbb{E}[C_{spread}] = \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t}) \cdot Q^{LT,clear}_{d,t}$$
2.  **期望缺额回收成本**（当 $P^{LT} > \tilde{P}^{DA}$ 时触发）：
    令 $\mu^{def}_{d,t} = P^{LT}_{d,t} - P^{DA}_{d,t}$，则：
    $$\mathbb{E}[C_{deficit}] = \sum_{t \in T} 1.5 \cdot Q^{deficit}_{d,t} \cdot g(\mu^{def}_{d,t}, \sigma)$$
3.  **期望超额回收成本**（当 $\tilde{P}^{DA} > P^{LT}$ 时触发）：
    令 $\mu^{exc}_{d,t} = P^{DA}_{d,t} - P^{LT}_{d,t}$，则：
    $$\mathbb{E}[C_{excess}] = \sum_{t \in T} 1.2 \cdot Q^{excess}_{d,t} \cdot g(\mu^{exc}_{d,t}, \sigma)$$
4.  **期望低偏差回收成本**（当 $P^{LT} > \tilde{P}^{DA}$ 时触发）：
    $$\mathbb{E}[C_{dev,low}] = \sum_{t \in T} 1.1 \cdot Q^{dev,low}_{d,t} \cdot g(\mu^{def}_{d,t}, \sigma)$$
5.  **期望高偏差回收成本**（当 $\tilde{P}^{DA} > P^{LT}$ 时触发）：
    $$\mathbb{E}[C_{dev,high}] = \sum_{t \in T} 0.9 \cdot Q^{dev,high}_{d,t} \cdot g(\mu^{exc}_{d,t}, \sigma)$$

#### 综合目标函数
$$
\begin{aligned}
\min \quad \mathbb{E}[Z] = \sum_{t \in T} \Bigg[ & (P^{LT}_{d,t} - P^{DA}_{d,t}) \cdot Q^{LT,clear}_{d,t} \\
& + 1.5 \cdot g(P^{LT}_{d,t} - P^{DA}_{d,t}, \sigma) \cdot Q^{deficit}_{d,t} \\
& + 1.2 \cdot g(P^{DA}_{d,t} - P^{LT}_{d,t}, \sigma) \cdot Q^{excess}_{d,t} \\
& + 1.1 \cdot g(P^{LT}_{d,t} - P^{DA}_{d,t}, \sigma) \cdot Q^{dev,low}_{d,t} \\
& + 0.9 \cdot g(P^{DA}_{d,t} - P^{LT}_{d,t}, \sigma) \cdot Q^{dev,high}_{d,t} \Bigg]
\end{aligned}
$$
*(注：由于 $P^{LT}_{d,t}$ 和 $P^{DA}_{d,t}$ 均为已知参数，函数 $g(\cdot)$ 的值在优化前即可作为常数系数计算得出，从而将原随机非线性模型转化为确定性的线性规划模型，便于高效求解。)*
```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
from scipy.stats import norm

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于 Gurobi 求解电力市场申报策略优化问题。
    """
    
    # --- 1. 数据预处理与参数提取 ---
    T = boundary_conditions['num_time_steps']
    S = boundary_conditions['num_segments']
    
    # 时间序列数据
    series = boundary_conditions['market_series_data']
    P_LT = series['lt_clearing_price']
    P_DA = series['da_spot_price']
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

    sigma = 0.5  # 日前现货市场预测价格不确定性偏差的标准差

    # 定义截断期望计算函数 g(mu, sigma)
    def calc_g(mu, sigma):
        if sigma == 0:
            return max(0, mu)
        return mu * norm.cdf(mu / sigma) + sigma * norm.pdf(mu / sigma)

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # x[t, s]: 是否成交指示变量 (二进制变量)
    x = model.addVars(T, S, vtype=GRB.BINARY, name="x")
    
    # 中间变量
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
        # 1. 两段电量相等约束
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # 4. 申报电量上限约束
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        # 2.2 市场出清逻辑
        Q_clear_seg = model.addVars(T, S, lb=0.0, name="Q_clear_seg")
        M = max(Q_bid_max) * 1.5 # Big-M
        
        for s in range(S):
            model.addConstr(Q_clear_seg[t, s] <= M * x[t, s])
            model.addConstr(Q_clear_seg[t, s] <= Q_bid[t, s])
            model.addConstr(Q_clear_seg[t, s] >= Q_bid[t, s] - M * (1 - x[t, s]))
            model.addConstr(Q_clear_seg[t, s] >= 0)
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[t, s] for s in range(S)), name=f"Total_Clear_Def_{t}")

        # 2.3 考核电量计算约束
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
    
    for t in range(T):
        mu_def = P_LT[t] - P_DA[t]
        mu_exc = P_DA[t] - P_LT[t]
        
        # 提前计算常数系数 g(mu, sigma)
        g_def = calc_g(mu_def, sigma)
        g_exc = calc_g(mu_exc, sigma)
        
        # 1. 期望套利成本
        obj_expr += mu_def * Q_LT_clear[t]
        
        # 2. 期望缺额回收成本
        obj_expr += k_deficit * g_def * Q_deficit[t]
        
        # 3. 期望超额回收成本
        obj_expr += k_excess * g_exc * Q_excess[t]
        
        # 4. 期望低偏差回收成本
        obj_expr += k_dev_low * g_def * Q_dev_low[t]
        
        # 5. 期望高偏差回收成本
        obj_expr += k_dev_high * g_exc * Q_dev_high[t]

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        total_spread_cost = 0.0
        total_deficit_cost = 0.0
        total_excess_cost = 0.0
        total_dev_low_cost = 0.0
        total_dev_high_cost = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            
            mu_def = P_LT[t] - P_DA[t]
            mu_exc = P_DA[t] - P_LT[t]
            g_def = calc_g(mu_def, sigma)
            g_exc = calc_g(mu_exc, sigma)
            
            total_spread_cost += mu_def * q_lt_clear_val
            total_deficit_cost += k_deficit * g_def * q_deficit_val
            total_excess_cost += k_excess * g_exc * q_excess_val
            total_dev_low_cost += k_dev_low * g_def * q_dev_low_val
            total_dev_high_cost += k_dev_high * g_exc * q_dev_high_val
            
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
            "objective_value": model.ObjVal,
            "cost_breakdown": {
                "spread_cost": total_spread_cost,
                "deficit_cost": total_deficit_cost,
                "excess_cost": total_excess_cost,
                "dev_low_cost": total_dev_low_cost,
                "dev_high_cost": total_dev_high_cost
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")
```
```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np
from scipy.stats import norm

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于 Gurobi 求解电力市场申报策略优化问题。
    """
    
    # --- 1. 数据预处理与参数提取 ---
    T = boundary_conditions['num_time_steps']
    S = boundary_conditions['num_segments']
    
    # 时间序列数据
    series = boundary_conditions['market_series_data']
    P_LT = series['lt_clearing_price']
    P_DA = series['da_spot_price']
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

    sigma = 0.5  # 日前现货市场预测价格不确定性偏差的标准差

    # 定义截断期望计算函数 g(mu, sigma)
    def calc_g(mu, sigma):
        if sigma == 0:
            return max(0, mu)
        return mu * norm.cdf(mu / sigma) + sigma * norm.pdf(mu / sigma)

    # 创建模型
    model = gp.Model("Electricity_Bidding_Strategy")
    model.setParam('OutputFlag', 0)  # 关闭求解日志输出

    # --- 2. 定义变量 ---
    
    # Q_bid[t, s]: 申报电量 (连续变量)
    Q_bid = model.addVars(T, S, lb=0.0, name="Q_bid")
    
    # x[t, s]: 是否成交指示变量 (二进制变量)
    x = model.addVars(T, S, vtype=GRB.BINARY, name="x")
    
    # 中间变量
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
        # 1. 两段电量相等约束
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # 4. 申报电量上限约束
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        # 2.2 市场出清逻辑
        Q_clear_seg = model.addVars(T, S, lb=0.0, name="Q_clear_seg")
        M = max(Q_bid_max) * 1.5 # Big-M
        
        for s in range(S):
            model.addConstr(Q_clear_seg[t, s] <= M * x[t, s])
            model.addConstr(Q_clear_seg[t, s] <= Q_bid[t, s])
            model.addConstr(Q_clear_seg[t, s] >= Q_bid[t, s] - M * (1 - x[t, s]))
            model.addConstr(Q_clear_seg[t, s] >= 0)
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[t, s] for s in range(S)), name=f"Total_Clear_Def_{t}")

        # 2.3 考核电量计算约束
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
    
    for t in range(T):
        mu_def = P_LT[t] - P_DA[t]
        mu_exc = P_DA[t] - P_LT[t]
        
        # 提前计算常数系数 g(mu, sigma)
        g_def = calc_g(mu_def, sigma)
        g_exc = calc_g(mu_exc, sigma)
        
        # 1. 期望套利成本
        obj_expr += mu_def * Q_LT_clear[t]
        
        # 2. 期望缺额回收成本
        obj_expr += k_deficit * g_def * Q_deficit[t]
        
        # 3. 期望超额回收成本
        obj_expr += k_excess * g_exc * Q_excess[t]
        
        # 4. 期望低偏差回收成本
        obj_expr += k_dev_low * g_def * Q_dev_low[t]
        
        # 5. 期望高偏差回收成本
        obj_expr += k_dev_high * g_exc * Q_dev_high[t]

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        total_spread_cost = 0.0
        total_deficit_cost = 0.0
        total_excess_cost = 0.0
        total_dev_low_cost = 0.0
        total_dev_high_cost = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            
            mu_def = P_LT[t] - P_DA[t]
            mu_exc = P_DA[t] - P_LT[t]
            g_def = calc_g(mu_def, sigma)
            g_exc = calc_g(mu_exc, sigma)
            
            total_spread_cost += mu_def * q_lt_clear_val
            total_deficit_cost += k_deficit * g_def * q_deficit_val
            total_excess_cost += k_excess * g_exc * q_excess_val
            total_dev_low_cost += k_dev_low * g_def * q_dev_low_val
            total_dev_high_cost += k_dev_high * g_exc * q_dev_high_val
            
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
            "objective_value": model.ObjVal,
            "cost_breakdown": {
                "spread_cost": total_spread_cost,
                "deficit_cost": total_deficit_cost,
                "excess_cost": total_excess_cost,
                "dev_low_cost": total_dev_low_cost,
                "dev_high_cost": total_dev_high_cost
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")
```
# gemini Final result
基于您的指令和现有的策略模型，考虑到日前现货市场预测价格存在**系统性高估**的不确定性，我们需要将原有的确定性模型转化为**随机规划（Stochastic Programming）模型**。通过引入多个现货价格情景（Scenario），并在生成情景时考虑价格下调的分布特征，来最小化期望总成本。

以下是改进后的考虑不确定性的数学优化模型：

### 1. 符号定义

#### 1.1 集合与下标
*   $d \in D$: 日期集合（本模型针对特定日期 $d$）。
*   $t \in T$: 时间点集合，$T = \{1, 2, ..., 96\}$。
*   $s \in S$: 申报分段集合，$S = \{1, 2\}$。
*   $\omega \in \Omega$: 日前现货市场价格的不确定性情景集合。

#### 1.2 已知参数（输入数据）
*   $P^{LT}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的旬度中长期市场出清价格，单位：元/MWh。
*   $P^{DA,pred}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的日前现货市场初始预测价格，单位：元/MWh。
*   $P^{DA}_{d,t,\omega}$: 情景 $\omega$ 下特定日期 $d$ 时间点 $t$ 的日前现货市场真实模拟价格，单位：元/MWh。（**注**：由于存在系统性高估，情景生成时应满足期望值 $\mathbb{E}[P^{DA}_{d,t,\omega}] < P^{DA,pred}_{d,t}$）。
*   $\pi_\omega$: 情景 $\omega$ 发生的概率，满足 $\sum_{\omega \in \Omega} \pi_\omega = 1$。
*   $Q^{actual}_{d,t}$: 特定日期 $d$ 时间点 $t$ 的实际用电量，单位：MWh。
*   $Q^{above}_{d,t}$: 旬度以上中长期合约电量（$0.6 \cdot Q^{actual}_{d,t}$），单位：MWh。
*   $P^{bid,max}_{d,t}, P^{bid,min}_{d,t}$: 申报价格的上、下限，单位：元/MWh。
*   $Q^{bid,max}_{d,t}$: 申报电量的上限，单位：MWh。
*   $\epsilon$: 一个极小的正数，用于严格不等式约束。

#### 1.3 优化变量（决策变量）
*   $Q^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报电量，单位：MWh。
*   $P^{bid}_{d,t,s}$: 特定日期 $d$ 时间点 $t$ 第 $s$ 段的申报价格，单位：元/MWh。
*   $x_{d,t,s} \in \{0, 1\}$: 第 $s$ 段是否成交的二进制决策变量（1为成交，0为不成交）。

#### 1.4 中间变量（辅助表达）
*   $Q^{LT,bid}_{d,t}$: 旬度中长期市场总申报电量，单位：MWh。
*   $Q^{clear}_{d,t,s}$: 第 $s$ 段的成交电量，单位：MWh。
*   $Q^{LT,clear}_{d,t}$: 旬度中长期市场总成交电量，单位：MWh。
*   $Q^{net}_{d,t}$: 中长期净合约电量，单位：MWh。
*   $Q^{deficit}_{d,t}$: 旬度集中竞价缺额电量，单位：MWh。
*   $Q^{excess}_{d,t}$: 旬度集中竞价超额电量，单位：MWh。
*   $Q^{dev,low}_{d,t}$: 中长期曲线低偏差电量，单位：MWh。
*   $Q^{dev,high}_{d,t}$: 中长期曲线高偏差电量，单位：MWh。

---

### 2. 约束条件

#### 2.1 申报规则约束
1.  **两段电量相等约束**：
    $$Q^{bid}_{d,t,1} = Q^{bid}_{d,t,2}, \quad \forall t \in T$$
2.  **总申报电量定义**：
    $$Q^{LT,bid}_{d,t} = \sum_{s \in S} Q^{bid}_{d,t,s}, \quad \forall t \in T$$
3.  **申报价格限价约束**：
    $$P^{bid,min}_{d,t} \leq P^{bid}_{d,t,s} \leq P^{bid,max}_{d,t}, \quad \forall t \in T, s \in S$$
4.  **申报电量非负及上限约束**：
    $$0 \leq Q^{LT,bid}_{d,t} \leq Q^{bid,max}_{d,t}, \quad \forall t \in T$$

#### 2.2 市场出清逻辑约束（基于已知中长期出清价）
1.  **成交电量计算**：
    $$Q^{clear}_{d,t,s} = x_{d,t,s} \cdot Q^{bid}_{d,t,s}, \quad \forall t \in T, s \in S$$
2.  **总成交电量**：
    $$Q^{LT,clear}_{d,t} = \sum_{s \in S} Q^{clear}_{d,t,s}, \quad \forall t \in T$$
3.  **报价与成交状态的逻辑一致性约束**（大M法或直接逻辑约束）：
    $$P^{bid}_{d,t,s} \geq P^{LT}_{d,t} + \epsilon - M(1 - x_{d,t,s}), \quad \forall t \in T, s \in S$$
    $$P^{bid}_{d,t,s} \leq P^{LT}_{d,t} - \epsilon + M \cdot x_{d,t,s}, \quad \forall t \in T, s \in S$$
    *(注：$M$ 为足够大的正数。若 $x=1$，报价必须高于出清价；若 $x=0$，报价必须低于出清价)*

#### 2.3 考核电量计算约束（确定性，不随现货情景变化）
1.  **缺额电量**：
    $$Q^{deficit}_{d,t} \geq 0.3 \cdot Q^{actual}_{d,t} - Q^{LT,bid}_{d,t}, \quad Q^{deficit}_{d,t} \geq 0, \quad \forall t \in T$$
2.  **超额电量**：
    $$Q^{excess}_{d,t} \geq Q^{LT,bid}_{d,t} - 1.08 \cdot Q^{actual}_{d,t}, \quad Q^{excess}_{d,t} \geq 0, \quad \forall t \in T$$
3.  **净合约电量**：
    $$Q^{net}_{d,t} = 0.6 \cdot Q^{actual}_{d,t} + Q^{LT,clear}_{d,t}, \quad \forall t \in T$$
4.  **低偏差电量**：
    $$Q^{dev,low}_{d,t} \geq 0.8 \cdot Q^{actual}_{d,t} - Q^{net}_{d,t}, \quad Q^{dev,low}_{d,t} \geq 0, \quad \forall t \in T$$
5.  **高偏差电量**：
    $$Q^{dev,high}_{d,t} \geq Q^{net}_{d,t} - 1.15 \cdot Q^{actual}_{d,t}, \quad Q^{dev,high}_{d,t} \geq 0, \quad \forall t \in T$$

---

### 3. 目标函数分析

由于现货价格存在不确定性，目标函数设定为**最小化所有情景下的期望总成本**。总成本由套利成本和各项偏差考核成本构成。

1.  **期望套利成本**：
    $$C_{spread} = \sum_{\omega \in \Omega} \pi_\omega \sum_{t \in T} (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t}$$
2.  **期望缺额回收成本**：
    $$C_{deficit} = \sum_{\omega \in \Omega} \pi_\omega \sum_{t \in T} \max\Big(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})\Big) \cdot Q^{deficit}_{d,t}$$
3.  **期望超额回收成本**：
    $$C_{excess} = \sum_{\omega \in \Omega} \pi_\omega \sum_{t \in T} \max\Big(0, 1.2 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})\Big) \cdot Q^{excess}_{d,t}$$
4.  **期望低偏差回收成本**：
    $$C_{dev,low} = \sum_{\omega \in \Omega} \pi_\omega \sum_{t \in T} \max\Big(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})\Big) \cdot Q^{dev,low}_{d,t}$$
5.  **期望高偏差回收成本**：
    $$C_{dev,high} = \sum_{\omega \in \Omega} \pi_\omega \sum_{t \in T} \max\Big(0, 0.9 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})\Big) \cdot Q^{dev,high}_{d,t}$$

#### 综合目标函数
$$
\min \quad \mathbb{E}[Z] = C_{spread} + C_{deficit} + C_{excess} + C_{dev,low} + C_{dev,high}
$$

展开形式为：
$$
\begin{aligned}
\min \sum_{\omega \in \Omega} \pi_\omega \sum_{t \in T} \Bigg[ & (P^{LT}_{d,t} - P^{DA}_{d,t,\omega}) \cdot Q^{LT,clear}_{d,t} \\
& + \max\Big(0, 1.5 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})\Big) \cdot Q^{deficit}_{d,t} \\
& + \max\Big(0, 1.2 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})\Big) \cdot Q^{excess}_{d,t} \\
& + \max\Big(0, 1.1 \cdot (P^{LT}_{d,t} - P^{DA}_{d,t,\omega})\Big) \cdot Q^{dev,low}_{d,t} \\
& + \max\Big(0, 0.9 \cdot (P^{DA}_{d,t,\omega} - P^{LT}_{d,t})\Big) \cdot Q^{dev,high}_{d,t} \Bigg]
\end{aligned}
$$

*注：在实际求解时，由于 $P^{LT}_{d,t}$ 和 $P^{DA}_{d,t,\omega}$ 均为已知参数，$\max(0, \cdot)$ 项可直接作为常数系数计算，无需引入额外的非线性约束，从而保持模型为混合整数线性规划（MILP）。*
```python
import gurobipy as gp
from gurobipy import GRB

def solve_generator_bidding_strategy(boundary_conditions):
    """
    基于 Gurobi 求解电力市场申报策略优化问题（随机规划模型）。
    """
    
    # --- 1. 数据预处理与参数提取 ---
    T = boundary_conditions['num_time_steps']
    S = boundary_conditions['num_segments']
    
    # 提取情景数据
    scenarios = boundary_conditions['scenarios']
    Omega = len(scenarios)
    pi = [scenario['probability'] for scenario in scenarios]
    P_DA_omega = [scenario['da_spot_price'] for scenario in scenarios]
    
    # 时间序列数据
    series = boundary_conditions['market_series_data']
    P_LT = series['lt_clearing_price']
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
    
    # 中间变量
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
        # 1. 两段电量相等约束
        if S >= 2:
            model.addConstr(Q_bid[t, 0] == Q_bid[t, 1], name=f"Equal_Bid_Seg_{t}")
        
        # 2. 总申报电量定义
        model.addConstr(Q_LT_bid[t] == gp.quicksum(Q_bid[t, s] for s in range(S)), name=f"Total_Bid_Def_{t}")
        
        # 4. 申报电量上限约束
        model.addConstr(Q_LT_bid[t] <= Q_bid_max[t], name=f"Bid_Max_Cap_{t}")
        
        # 2.2 市场出清逻辑
        Q_clear_seg = model.addVars(S, lb=0.0, name=f"Q_clear_seg_{t}")
        M = max(Q_bid_max) * 1.5 # Big-M
        
        for s in range(S):
            model.addConstr(Q_clear_seg[s] <= M * x[t, s])
            model.addConstr(Q_clear_seg[s] <= Q_bid[t, s])
            model.addConstr(Q_clear_seg[s] >= Q_bid[t, s] - M * (1 - x[t, s]))
            
        # 总成交电量
        model.addConstr(Q_LT_clear[t] == gp.quicksum(Q_clear_seg[s] for s in range(S)), name=f"Total_Clear_Def_{t}")

        # 2.3 考核电量计算约束
        model.addConstr(Q_deficit[t] >= ratio_deficit * Q_actual[t] - Q_LT_bid[t], name=f"Deficit_Calc_{t}")
        model.addConstr(Q_excess[t] >= Q_LT_bid[t] - ratio_excess * Q_actual[t], name=f"Excess_Calc_{t}")
        model.addConstr(Q_net[t] == Q_above[t] + Q_LT_clear[t], name=f"Net_Contract_Def_{t}")
        model.addConstr(Q_dev_low[t] >= ratio_dev_low * Q_actual[t] - Q_net[t], name=f"Dev_Low_Calc_{t}")
        model.addConstr(Q_dev_high[t] >= Q_net[t] - ratio_dev_high * Q_actual[t], name=f"Dev_High_Calc_{t}")

    # --- 4. 定义目标函数 ---
    
    obj_expr = 0
    
    for omega in range(Omega):
        prob = pi[omega]
        for t in range(T):
            p_lt = P_LT[t]
            p_da = P_DA_omega[omega][t]
            
            # 1. 期望套利成本
            obj_expr += prob * (p_lt - p_da) * Q_LT_clear[t]
            
            # 2. 期望缺额回收成本
            coeff_deficit = max(0, k_deficit * (p_lt - p_da))
            obj_expr += prob * coeff_deficit * Q_deficit[t]
            
            # 3. 期望超额回收成本
            coeff_excess = max(0, k_excess * (p_da - p_lt))
            obj_expr += prob * coeff_excess * Q_excess[t]
            
            # 4. 期望低偏差回收成本
            coeff_dev_low = max(0, k_dev_low * (p_lt - p_da))
            obj_expr += prob * coeff_dev_low * Q_dev_low[t]
            
            # 5. 期望高偏差回收成本
            coeff_dev_high = max(0, k_dev_high * (p_da - p_lt))
            obj_expr += prob * coeff_dev_high * Q_dev_high[t]

    model.setObjective(obj_expr, GRB.MINIMIZE)

    # --- 5. 求解 ---
    model.optimize()

    # --- 6. 结果处理与返回 ---
    
    if model.status == GRB.OPTIMAL:
        
        total_spread_cost = 0.0
        total_deficit_cost = 0.0
        total_excess_cost = 0.0
        total_dev_low_cost = 0.0
        total_dev_high_cost = 0.0
        
        bidding_strategy_per_time = []
        
        for t in range(T):
            q_lt_bid_val = Q_LT_bid[t].X
            q_lt_clear_val = Q_LT_clear[t].X
            q_deficit_val = Q_deficit[t].X
            q_excess_val = Q_excess[t].X
            q_net_val = Q_net[t].X
            q_dev_low_val = Q_dev_low[t].X
            q_dev_high_val = Q_dev_high[t].X
            
            # 计算期望分项成本
            for omega in range(Omega):
                prob = pi[omega]
                p_lt = P_LT[t]
                p_da = P_DA_omega[omega][t]
                
                total_spread_cost += prob * (p_lt - p_da) * q_lt_clear_val
                total_deficit_cost += prob * max(0, k_deficit * (p_lt - p_da)) * q_deficit_val
                total_excess_cost += prob * max(0, k_excess * (p_da - p_lt)) * q_excess_val
                total_dev_low_cost += prob * max(0, k_dev_low * (p_lt - p_da)) * q_dev_low_val
                total_dev_high_cost += prob * max(0, k_dev_high * (p_da - p_lt)) * q_dev_high_val
            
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
            "objective_value": model.ObjVal,
            "cost_breakdown": {
                "spread_cost": total_spread_cost,
                "deficit_cost": total_deficit_cost,
                "excess_cost": total_excess_cost,
                "dev_low_cost": total_dev_low_cost,
                "dev_high_cost": total_dev_high_cost
            },
            "bidding_strategy_per_time": bidding_strategy_per_time
        }
        
        return results
    
    else:
        raise RuntimeError(f"Optimization failed with status {model.status}")
```
