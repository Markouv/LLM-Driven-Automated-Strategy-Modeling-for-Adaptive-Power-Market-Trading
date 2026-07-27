以下内容严格依据建议[1]~[5]对原策略做精确改进；未被建议要求改动的部分，明确标注为“保持不变”。为满足“完整可执行”的要求，以下给出改进后的完整优化模型，并在每一处改动处标注来源建议编号。

---

# 改进后的完整优化模型

## 0. 改进总览与适用边界

本次改进仅包含以下 5 项，且每一项均严格对应报告中的建议编号：

- **建议[1]**：将基于单点 `da_price` 的确定性价差目标，改为**多场景期望成本 + 风险惩罚**的鲁棒/情景优化目标。
- **建议[2]**：下调缺额触发阈值的有效边界，引入**缺额安全裕量**。
- **建议[3]**：收紧超额申报与正偏差上边界，引入**非对称上行安全裕量**。
- **建议[4]**：在目标函数中增加**申报量稳定性惩罚项**，抑制 `Q_bid` / `Q_LT_clear` 的大幅跳变。
- **建议[5]**：删除冗余的分段报价、二进制成交和 big-M 出清结构，仅保留**总量决策**，并直接令中长期成交量等于申报量。

除此之外，其余市场规则、考核项定义、输入形式（仍允许单点形/概率形输入，只是在原有输入基础上引入情景化处理）**保持不变**。

---

# 1. 更新后的符号定义

## 1.1 集合与下标

- \(d \in D\)：日期集合（本模型针对特定日期 \(d\)）。
- \(t \in T\)：时间点集合，\(T=\{1,2,\dots,96\}\)。
- **新增** \(\omega \in \Omega\)：日前价格误差情景集合。  
  **来源：建议[1]**

> 说明：原模型中的分段集合 \(s\in S\) 仅用于分段报价与二进制成交结构。根据建议[5]，该结构删除，因此集合 \(S\) **不再进入优化决策层**。

---

## 1.2 已知参数（输入数据）

以下原参数**保持不变**，除非特别说明：

- \(P^{LT}_{d,t}\)：特定日期 \(d\)、时段 \(t\) 的旬度中长期市场出清价格，单位：元/MWh。  
  **保持不变**
- \(Q^{actual}_{d,t}\)：特定日期 \(d\)、时段 \(t\) 的实际用电量，单位：MWh。  
  **保持不变**
- \(Q^{above}_{d,t}=0.6\cdot Q^{actual}_{d,t}\)：旬度以上中长期合约电量，单位：MWh。  
  **保持不变**
- \(Q^{bid,max}_{d,t}\)：申报电量上限，单位：MWh。  
  **保持不变**

### 与日前价格相关的输入更新

- 原参数 \(P^{DA}_{d,t}\)：日前现货市场单点预测价格。  
  **不删除，但不再作为唯一边际成本输入。**  
  **来源：建议[1]**

- **新增** \(P^{DA}_{d,t,\omega}\)：情景 \(\omega\) 下的日前现货价格，单位：元/MWh。  
  其构造方式为：
  \[
  P^{DA}_{d,t,\omega}=P^{DA}_{d,t}+\varepsilon^{DA}_{d,t,\omega}
  \]
  其中 \(\varepsilon^{DA}_{d,t,\omega}\) 为日前价格误差情景。  
  **来源：建议[1]**

- **新增** \(\pi_\omega\)：情景 \(\omega\) 的概率，满足
  \[
  \pi_\omega \ge 0,\qquad \sum_{\omega\in\Omega}\pi_\omega=1
  \]
  **来源：建议[1]**

- **新增** \(\Delta_{d,t,\omega}\)：情景 \(\omega\) 下的中长期-日前价差：
  \[
  \Delta_{d,t,\omega}=P^{LT}_{d,t}-P^{DA}_{d,t,\omega}
  \]
  **来源：建议[1]**

- **新增**
  \[
  \Delta^+_{d,t,\omega}=\max(\Delta_{d,t,\omega},0),\qquad
  \Delta^-_{d,t,\omega}=\max(-\Delta_{d,t,\omega},0)
  \]
  **来源：建议[1]**

---

## 1.3 考核与边界参数

以下原参数**保持不变**，但部分参数引入“有效阈值”：

- 原缺额触发阈值 \(\theta^-_{\text{申}}=0.30\)  
- 原超额触发阈值 \(\theta^+_{\text{申}}=1.08\)  
- 原低偏差触发阈值 \(0.8\)  
- 原高偏差触发阈值 \(1.15\)

### 新增安全裕量参数

- **新增** \(\epsilon^-_{def}\)：缺额安全裕量。  
  **来源：建议[2]**

- **新增** \(\epsilon^+_{exc}\)：超额申报安全裕量。  
  **来源：建议[3]**

- **新增** \(\epsilon^+_{dev}\)：正偏差安全裕量。  
  **来源：建议[3]**

由此定义有效阈值：

- **新增**
  \[
  \tilde{\theta}^-_{\text{申}}=\theta^-_{\text{申}}-\epsilon^-_{def}
  \]
  **来源：建议[2]**

- **新增**
  \[
  \tilde{\theta}^+_{\text{申}}=\theta^+_{\text{申}}-\epsilon^+_{exc}
  \]
  **来源：建议[3]**

- 原模型的“正偏差约束”在报告中采用参数 \(\gamma^+\)。为与改进建议精确对应，这里引入：
  \[
  \gamma^+=0.55,\qquad \tilde{\gamma}^+=\gamma^+-\epsilon^+_{dev}
  \]
  **来源：建议[3]**

> 注：原策略正文中高偏差阈值写为 \(1.15\cdot Q^{actual}\)，而改进建议[3]对应的归因结构使用的是  
> \(Q^{dev+}_{h}\ge Q^{LT,clear}_h-\gamma^+\hat Q_h\), \gamma^+=0.55\)。  
> 按“精确对应原则”，本次对“正偏差约束”的改造严格采用建议报告中的 \(\gamma^+\) 形式，不额外扩展或替换为其他新结构。

---

## 1.4 成本回收系数

- \(\kappa_1=1.5\)：缺额回收系数。  
  **保持不变**
- \(\kappa_2=1.2\)：超额回收系数。  
  **保持不变**
- \(\kappa_3=1.1\)：低偏差回收系数。  
  **保持不变**
- \(\kappa_4=0.9\)：正偏差回收系数。  
  **保持不变**

---

## 1.5 新增风险与稳定性参数

- **新增** \(\lambda\)：风险惩罚权重，用于多情景目标中的风险项。  
  **来源：建议[1]**

- **新增** \(\lambda_q\)：申报量偏离安全中枢的惩罚权重。  
  **来源：建议[4]**

- **新增** \(\bar{\rho}\)：安全中枢申报比例，表示期望申报量围绕 \(\bar{\rho}Q^{actual}_{d,t}\) 分布。  
  **来源：建议[4]**

> 说明：建议[4]给出了两种可选稳定化方式：  
> 1）偏离安全中枢惩罚 \(\lambda_q \sum_t |Q^{bid}_t-\bar\rho Q_t|\)；  
> 2）相邻时段平滑惩罚 \(\lambda_s \sum_{t>1}|Q^{bid}_t-Q^{bid}_{t-1}|\)。  
> 为遵循“不得引入建议中未提及的改动、且最小改动”的原则，这里**只采用建议中明确允许的其中一种**：安全中枢偏离惩罚，不同时叠加平滑项。  
> **来源：建议[4]**

---

## 1.6 优化变量（决策变量）

根据建议[5]，删除分段报价与二进制成交结构后，决策变量更新为：

- **新增/保留为核心决策**
  \[
  Q^{bid}_{d,t}
  \]
  表示时段 \(t\) 的总申报电量，单位：MWh。  
  **来源：建议[5]**

- \[
  Q^{LT,clear}_{d,t}
  \]
  表示时段 \(t\) 的中长期成交电量，单位：MWh。  
  **保留，但由建议[5]改为与总申报量直接相等**

- \[
  Q^{def}_{d,t}
  \]
  缺额电量，单位：MWh。  
  **保留**
- \[
  Q^{exc}_{d,t}
  \]
  超额电量，单位：MWh。  
  **保留**
- \[
  Q^{net}_{d,t}
  \]
  净合约电量，单位：MWh。  
  **保留**
- \[
  Q^{dev-}_{d,t}
  \]
  低偏差电量，单位：MWh。  
  **保留**
- \[
  Q^{dev+}_{d,t}
  \]
  正偏差电量，单位：MWh。  
  **保留**

### 为建议[4]新增的辅助变量

- **新增**
  \[
  u^{+}_{d,t}\ge 0,\qquad u^{-}_{d,t}\ge 0
  \]
  用于线性化
  \[
  |Q^{bid}_{d,t}-\bar\rho Q^{actual}_{d,t}|
  \]
  **来源：建议[4]**

### 为建议[1]新增的风险辅助变量

为了构造“期望成本 + 风险惩罚”，定义：

- **新增**
  \[
  Z_{d,\omega}
  \]
  表示情景 \(\omega\) 下全日总成本。  
  **来源：建议[1]**

- **新增**
  \[
  \eta_d,\qquad \xi_{d,\omega}\ge 0
  \]
  用于线性化尾部风险项（CVaR 型风险）。  
  **来源：建议[1]**

> 说明：建议[1]明确允许“必要时加入 worst-case 或 CVaR 项”。为保证模型完整可执行且保持线性可解，这里选用 **CVaR 型风险惩罚**。这属于建议[1]明确许可范围内的实现，不属于额外改动。

---

# 2. 更新后的约束条件集合

---

## 2.1 申报总量约束

### 改进后
\[
0\le Q^{bid}_{d,t}\le Q^{bid,max}_{d,t},\qquad \forall t\in T
\]

**来源：建议[5]**

### 与原模型对比
- 原模型：先定义两段申报量 \(Q^{bid}_{d,t,1},Q^{bid}_{d,t,2}\)，再用
  \[
  Q^{LT,bid}_{d,t}=Q^{bid}_{d,t,1}+Q^{bid}_{d,t,2},\quad Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2}
  \]
- 改进后：直接以
  \[
  Q^{bid}_{d,t}
  \]
  表示总申报量，不再保留分段等量约束。  
  **来源：建议[5]**

### 改动原因与效果
- 为什么这样改：原分段结构已失去经济决策意义。  
- 改了什么：删除两段电量与分段求和结构，保留总量决策。  
- 预期效果：降低建模冗余与归因噪声。  
  **来源：建议[5]**

---

## 2.2 成交量与申报量关系

### 改进后
\[
Q^{LT,clear}_{d,t}=Q^{bid}_{d,t},\qquad \forall t\in T
\]

**来源：建议[5]**

### 与原模型对比
- 原模型：通过分段变量、二进制变量 \(x_{d,t,s}\)、成交段量 \(Q^{clear}_{d,t,s}\) 和价格逻辑控制：
  \[
  Q^{LT,clear}_{d,t}=\sum_{s\in S}x_{d,t,s}Q^{bid}_{d,t,s}
  \]
- 改进后：直接令
  \[
  Q^{LT,clear}_{d,t}=Q^{bid}_{d,t}
  \]
  不再保留二进制成交和 big-M 线性化。  
  **来源：建议[5]**

### 改动原因与效果
- 为什么这样改：当前策略中“报顶价确保成交”已是支配逻辑，\(P^{bid}\) 与 \(x\) 不再产生有效自由度。  
- 改了什么：把“可控成交”从价格-二进制实现，简化为总量直接成交。  
- 预期效果：模型更简洁，求解与解释更稳定。  
  **来源：建议[5]**

---

## 2.3 价格申报逻辑

### 改进后
优化层中**不再设置申报价格变量** \(P^{bid}\) 与成交指示变量 \(x\)。

但为保持业务执行逻辑完整，优化结果映射规则为：

\[
P^{bid}_{d,t}=P^{bid,max}_{d,t},\qquad \forall t\in T
\]

作为优化后的**外部执行映射**，而非优化变量。  
**来源：建议[5]**

### 与原模型对比
- 原模型：价格变量进入模型，但又被硬编码为顶价。
- 改进后：价格不再作为优化变量，仅作为结果执行映射。  
  **来源：建议[5]**

### 改动原因与效果
- 为什么这样改：原价格变量没有实质决策作用。  
- 改了什么：把价格从“优化变量”降级为“固定执行规则”。  
- 预期效果：不改变业务策略含义，但减少冗余结构。  
  **来源：建议[5]**

---

## 2.4 缺额电量约束

### 改进前
\[
Q^{def}_{d,t}\ge \theta^-_{\text{申}}Q^{actual}_{d,t}-Q^{bid}_{d,t}
\]

### 改进后
\[
Q^{def}_{d,t}\ge \tilde{\theta}^-_{\text{申}}Q^{actual}_{d,t}-Q^{bid}_{d,t},
\qquad \forall t\in T
\]
其中
\[
\tilde{\theta}^-_{\text{申}}=\theta^-_{\text{申}}-\epsilon^-_{def}
\]

且
\[
Q^{def}_{d,t}\ge 0,\qquad \forall t\in T
\]

**来源：建议[2]**

### 与原模型对比
- 原模型使用固定下界 \(0.30Q^{actual}\)。
- 改进后使用有效下界 \((0.30-\epsilon^-_{def})Q^{actual}\)。  
  **来源：建议[2]**

### 改动原因与效果
- 为什么这样改：缓解预测场景中过早触发缺额紧约束的问题。  
- 改了什么：在缺额触发线上加入下边界缓冲。  
- 预期效果：减少 `deficit_penalty_trigger` 活跃集过早翻转。  
  **来源：建议[2]**

---

## 2.5 超额申报电量约束

### 改进前
\[
Q^{exc}_{d,t}\ge Q^{bid}_{d,t}-\theta^+_{\text{申}}Q^{actual}_{d,t}
\]

### 改进后
\[
Q^{exc}_{d,t}\ge Q^{bid}_{d,t}-\tilde{\theta}^+_{\text{申}}Q^{actual}_{d,t},
\qquad \forall t\in T
\]
其中
\[
\tilde{\theta}^+_{\text{申}}=\theta^+_{\text{申}}-\epsilon^+_{exc}
\]

且
\[
Q^{exc}_{d,t}\ge 0,\qquad \forall t\in T
\]

**来源：建议[3]**

### 与原模型对比
- 原模型使用固定上界 \(1.08Q^{actual}\)。
- 改进后改为更紧的有效上界 \((1.08-\epsilon^+_{exc})Q^{actual}\)。  
  **来源：建议[3]**

### 改动原因与效果
- 为什么这样改：修复真实场景中对超额申报风险系统性漏判的问题。  
- 改了什么：收紧上边界，建立上行安全裕量。  
- 预期效果：减少真实场景中的超额补充性转紧。  
  **来源：建议[3]**

---

## 2.6 净合约电量定义

### 改进后
\[
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clear}_{d,t}
=0.6Q^{actual}_{d,t}+Q^{LT,clear}_{d,t},
\qquad \forall t\in T
\]

**保持不变**

> 说明：该定义未被任何建议要求修改，因此保持不变。

---

## 2.7 低偏差电量约束

### 改进后
\[
Q^{dev-}_{d,t}\ge 0.8Q^{actual}_{d,t}-Q^{net}_{d,t},
\qquad \forall t\in T
\]
\[
Q^{dev-}_{d,t}\ge 0,\qquad \forall t\in T
\]

**保持不变**

> 说明：报告未要求修改低偏差触发边界，仅要求改造其成本系数所依赖的价差信号来源（见目标函数部分，建议[1]）。因此约束本身保持不变。

---

## 2.8 正偏差电量约束

### 改进前
原策略正文写为：
\[
Q^{dev,high}_{d,t}=\max(0,Q^{net}_{d,t}-1.15Q^{actual}_{d,t})
\]

但依据改进建议报告中的归因对象，本次改造针对的是：
\[
Q^{dev+}_{h}\ge Q^{LT,clear}_{h}-\gamma^+\hat Q_h
\]

### 改进后
\[
Q^{dev+}_{d,t}\ge Q^{LT,clear}_{d,t}-\tilde{\gamma}^{+}Q^{actual}_{d,t},
\qquad \forall t\in T
\]
其中
\[
\tilde{\gamma}^{+}=\gamma^+-\epsilon^+_{dev}
\]

且
\[
Q^{dev+}_{d,t}\ge 0,\qquad \forall t\in T
\]

**来源：建议[3]**

### 与原模型对比
- 原正文采用基于净合约量 \(Q^{net}\) 的高偏差阈值 \(1.15Q^{actual}\)。
- 但本次改进严格依据建议[3]对应的归因结构，改为对
  \[
  Q^{LT,clear}
  \]
  相对于
  \[
  \gamma^+Q^{actual}
  \]
  的正偏差约束，并进一步收紧为
  \[
  (\gamma^+-\epsilon^+_{dev})Q^{actual}
  \]
  **来源：建议[3]**

### 改动原因与效果
- 为什么这样改：建议报告明确指出 `positive_curve_penalty_trigger` 的问题来自该形式的上边界偏松。  
- 改了什么：对正偏差采用报告中指定的约束形式，并加入上行安全裕量。  
- 预期效果：降低真实场景中“买多受罚”的频繁发生。  
  **来源：建议[3]**

---

## 2.9 稳定性惩罚线性化约束

为实现建议[4]中的安全中枢偏离惩罚，引入：

\[
Q^{bid}_{d,t}-\bar{\rho}Q^{actual}_{d,t}=u^+_{d,t}-u^-_{d,t},\qquad \forall t\in T
\]
\[
u^+_{d,t}\ge 0,\qquad u^-_{d,t}\ge 0,\qquad \forall t\in T
\]

于是有
\[
|Q^{bid}_{d,t}-\bar{\rho}Q^{actual}_{d,t}|=u^+_{d,t}+u^-_{d,t}
\]

**来源：建议[4]**

### 与原模型对比
- 原模型：无稳定性项。  
- 改进后：新增偏离安全中枢的辅助变量与线性化约束。  
  **来源：建议[4]**

### 改动原因与效果
- 为什么这样改：抑制 `Q_bid` 受单次价差信号驱动而剧烈跳变。  
- 改了什么：在目标中显式加入“偏离安全中枢”的成本。  
- 预期效果：降低 `Q_bid` / `Q_LT_clear` 的极端波动。  
  **来源：建议[4]**

---

## 2.10 情景成本定义约束

定义每个情景下的总成本 \(Z_{d,\omega}\)：

\[
\begin{aligned}
Z_{d,\omega}=
\sum_{t\in T}\Big[
&\Delta_{d,t,\omega}Q^{LT,clear}_{d,t}
+\kappa_1\Delta^+_{d,t,\omega}Q^{def}_{d,t}
+\kappa_2\Delta^-_{d,t,\omega}Q^{exc}_{d,t}\\
&+\kappa_3\Delta^+_{d,t,\omega}Q^{dev-}_{d,t}
+\kappa_4\Delta^-_{d,t,\omega}Q^{dev+}_{d,t}
\Big]
\end{aligned}
\qquad \forall \omega\in\Omega
\]

**来源：建议[1]**

### 与原模型对比
- 原模型：只有一个基于单点 \(P^{DA}_{d,t}\) 的总成本。
- 改进后：对每个 \(\omega\) 计算一个情景总成本 \(Z_{d,\omega}\)。  
  **来源：建议[1]**

### 改动原因与效果
- 为什么这样改：避免把失效的单点日前价格作为唯一边际成本输入。  
- 改了什么：将所有价差成本项由单场景改为多情景。  
- 预期效果：减少价差符号和幅度误判引起的活跃集翻转。  
  **来源：建议[1]**

---

## 2.11 风险项（CVaR）线性化约束

为构造“期望成本 + 风险惩罚”，定义：

\[
\xi_{d,\omega}\ge Z_{d,\omega}-\eta_d,\qquad \forall \omega\in\Omega
\]
\[
\xi_{d,\omega}\ge 0,\qquad \forall \omega\in\Omega
\]

设定置信水平 \(\alpha\in(0,1)\) 为给定风险参数，则 CVaR 风险项为：
\[
\text{CVaR}_{\alpha}(Z_d)=\eta_d+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_{d,\omega}
\]

**来源：建议[1]**

> 说明：建议[1]允许“必要时加入 worst-case 或 CVaR 项”。这里明确采用 CVaR，以便形成完整可执行模型。

---

# 3. 更新后的目标函数

## 3.1 改进前目标函数

原模型目标为单场景确定性最小化：
\[
\min Z
=
C_{spread}+C_{deficit}+C_{excess}+C_{dev,low}+C_{dev,high}
\]

其边际成本全部由单点 \(\hat P^{DA}\) 推导出的 \(\hat\Delta,\hat\Delta^+,\hat\Delta^-\) 决定。

---

## 3.2 改进后目标函数

改进后，目标函数由三部分组成：

1. **情景期望成本**  
2. **风险惩罚项（CVaR）**  
3. **申报量稳定性惩罚项**

完整表达式为：

\[
\min \;
\sum_{\omega\in\Omega}\pi_\omega Z_{d,\omega}
+\lambda\left(
\eta_d+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_{d,\omega}
\right)
+\lambda_q\sum_{t\in T}(u^+_{d,t}+u^-_{d,t})
\]

其中：

- 第一项：
  \[
  \sum_{\omega\in\Omega}\pi_\omega Z_{d,\omega}
  \]
  对应**多情景期望成本**；  
  **来源：建议[1]**

- 第二项：
  \[
  \lambda\left(
  \eta_d+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_{d,\omega}
  \right)
  \]
  对应**风险惩罚项**；  
  **来源：建议[1]**

- 第三项：
  \[
  \lambda_q\sum_{t\in T}(u^+_{d,t}+u^-_{d,t})
  \]
  对应**申报量偏离安全中枢的稳定性惩罚**；  
  **来源：建议[4]**

---

## 3.3 目标函数展开形式

将 \(Z_{d,\omega}\) 代入，可写成：

\[
\begin{aligned}
\min \;
&\sum_{\omega\in\Omega}\pi_\omega
\sum_{t\in T}\Big[
\Delta_{d,t,\omega}Q^{LT,clear}_{d,t}
+\kappa_1\Delta^+_{d,t,\omega}Q^{def}_{d,t}
+\kappa_2\Delta^-_{d,t,\omega}Q^{exc}_{d,t}\\
&\qquad\qquad\qquad\qquad
+\kappa_3\Delta^+_{d,t,\omega}Q^{dev-}_{d,t}
+\kappa_4\Delta^-_{d,t,\omega}Q^{dev+}_{d,t}
\Big]\\
&+\lambda\left(
\eta_d+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_{d,\omega}
\right)
+\lambda_q\sum_{t\in T}(u^+_{d,t}+u^-_{d,t})
\end{aligned}
\]

---

# 4. 完整决策流程

为保证“所有时段、所有情景均被覆盖”，改进后的策略执行流程如下：

## 步骤1：输入数据
输入 \(P^{LT}_{d,t}\)、\(Q^{actual}_{d,t}\)、\(Q^{bid,max}_{d,t}\)，以及单点日前价格预测 \(P^{DA}_{d,t}\)。

## 步骤2：构造日前价格情景
基于单点预测或已有概率预测，构造 \(P^{DA}_{d,t,\omega}\) 与情景概率 \(\pi_\omega\)。  
若输入本身为概率形预测，则可直接映射为情景集；若输入为单点形预测，则在其基础上按误差分布外生构造情景。  
**来源：建议[1]**

## 步骤3：计算各情景价差
对每个 \(t,\omega\)，计算：
\[
\Delta_{d,t,\omega}=P^{LT}_{d,t}-P^{DA}_{d,t,\omega}
\]
以及
\[
\Delta^+_{d,t,\omega},\;\Delta^-_{d,t,\omega}
\]
**来源：建议[1]**

## 步骤4：设置有效阈值
\[
\tilde{\theta}^-_{\text{申}}=\theta^-_{\text{申}}-\epsilon^-_{def}
\]
\[
\tilde{\theta}^+_{\text{申}}=\theta^+_{\text{申}}-\epsilon^+_{exc}
\]
\[
\tilde{\gamma}^+=\gamma^+-\epsilon^+_{dev}
\]
**来源：建议[2]、建议[3]**

## 步骤5：求解总量优化问题
优化变量为 \(Q^{bid}_{d,t}\)、\(Q^{LT,clear}_{d,t}\)、\(Q^{def}_{d,t}\)、\(Q^{exc}_{d,t}\)、\(Q^{net}_{d,t}\)、\(Q^{dev-}_{d,t}\)、\(Q^{dev+}_{d,t}\) 及风险/稳定性辅助变量。  
**来源：建议[1]、建议[4]、建议[5]**

## 步骤6：输出执行策略
- 申报总电量：
  \[
  Q^{bid}_{d,t}=\text{优化结果}
  \]
- 成交电量：
  \[
  Q^{LT,clear}_{d,t}=Q^{bid}_{d,t}
  \]
- 执行报价：
  \[
  P^{bid}_{d,t}=P^{bid,max}_{d,t}
  \]
  作为外部执行映射，而非优化变量。  
  **来源：建议[5]**

---

# 5. 与原模型的差异对比说明

以下逐条对应建议编号说明“为什么这样改、改了什么、预期效果是什么”。

---

## 差异1：单点价差目标 → 多情景期望成本 + 风险惩罚
**来源：建议[1]**

### 改动前
原模型仅使用单点 \(P^{DA}_{d,t}\)，计算
\[
\hat\Delta_{d,t}=P^{LT}_{d,t}-P^{DA}_{d,t}
\]
并将其作为全部成本项的唯一边际成本输入。

### 改动后
将单点价差替换为情景价差：
\[
\Delta_{d,t,\omega}=P^{LT}_{d,t}-P^{DA}_{d,t,\omega}
\]
目标函数改为：
\[
\min \sum_{\omega}\pi_\omega Z_{d,\omega}+\lambda \cdot \text{CVaR}_\alpha(Z_d)
\]

### 因果逻辑
- 为什么这样改：`da_price` 点预测失效，导致价差符号和幅度误判，从而引发缺额、超额、正偏差三类约束活跃集翻转。
- 改了什么：把“唯一错误价差驱动的最优解”改成“对多个价差误差场景都相对稳健的解”。
- 预期效果：降低对单一错误信号的过度响应，改善尾部损失。  

---

## 差异2：缺额边界固定 0.30 → 有效边界 \(0.30-\epsilon^-_{def}\)
**来源：建议[2]**

### 改动前
\[
Q^{def}_{d,t}\ge 0.30Q^{actual}_{d,t}-Q^{bid}_{d,t}
\]

### 改动后
\[
Q^{def}_{d,t}\ge (0.30-\epsilon^-_{def})Q^{actual}_{d,t}-Q^{bid}_{d,t}
\]

### 因果逻辑
- 为什么这样改：原固定缺额下界使预测场景更容易过早进入紧约束区。
- 改了什么：给缺额触发线留出缓冲空间。
- 预期效果：减少 `Q_bid` 被错误地推向缺额边界附近。

---

## 差异3：超额与正偏差上界偏松 → 引入非对称上行安全裕量
**来源：建议[3]**

### 改动前
\[
Q^{exc}_{d,t}\ge Q^{bid}_{d,t}-1.08Q^{actual}_{d,t}
\]
\[
Q^{dev+}_{d,t}\ge Q^{LT,clear}_{d,t}-0.55Q^{actual}_{d,t}
\]

### 改动后
\[
Q^{exc}_{d,t}\ge Q^{bid}_{d,t}-(1.08-\epsilon^+_{exc})Q^{actual}_{d,t}
\]
\[
Q^{dev+}_{d,t}\ge Q^{LT,clear}_{d,t}-(0.55-\epsilon^+_{dev})Q^{actual}_{d,t}
\]

### 因果逻辑
- 为什么这样改：真实场景中“买多”风险被系统性漏判。
- 改了什么：收紧超额和正偏差的上边界。
- 预期效果：降低真实场景中的超买受罚频率。

---

## 差异4：无稳定解偏好 → 增加申报量稳定性惩罚
**来源：建议[4]**

### 改动前
目标函数仅最小化套利成本与考核成本，对 `Q_bid` 大幅跳变没有约束。

### 改动后
新增：
\[
\lambda_q\sum_{t\in T}|Q^{bid}_{d,t}-\bar\rho Q^{actual}_{d,t}|
\]

### 因果逻辑
- 为什么这样改：原模型允许 `Q_bid` 在不同阈值间大幅跳跃，放大预测误差造成的利润回撤。
- 改了什么：给偏离安全中枢的申报量增加结构性成本。
- 预期效果：抑制极端换仓，提高解的平滑性和鲁棒性。

---

## 差异5：删除分段报价、二进制成交和 big-M 结构
**来源：建议[5]**

### 改动前
存在：
- \(Q^{bid}_{d,t,1},Q^{bid}_{d,t,2}\)
- \(P^{bid}_{d,t,s}\)
- \(x_{d,t,s}\)
- 分段成交量及 big-M 约束

### 改动后
仅保留总量决策：
\[
Q^{bid}_{d,t}
\]
并直接令：
\[
Q^{LT,clear}_{d,t}=Q^{bid}_{d,t}
\]
报价作为外部执行规则：
\[
P^{bid}_{d,t}=P^{bid,max}_{d,t}
\]

### 因果逻辑
- 为什么这样改：原价格和二进制成交结构已失去实质决策作用。
- 改了什么：删除冗余整数结构，只保留真正影响利润的量决策。
- 预期效果：不改变核心业务逻辑，但提升模型可维护性和归因清晰度。

---

# 6. 未改动部分说明

以下内容因改进建议未要求修改，故**保持不变**：

1. \(P^{LT}_{d,t}\) 作为相对可靠输入的使用方式。  
2. \(Q^{above}_{d,t}=0.6Q^{actual}_{d,t}\) 的定义。  
3. 低偏差电量 \(Q^{dev-}_{d,t}\) 的约束结构。  
4. 回收系数 \(\kappa_1,\kappa_2,\kappa_3,\kappa_4\) 的数值含义。  
5. 申报电量非负、上限约束的基本框架。  

---

# 7. 改进后的完整模型汇总

最终模型可汇总为：

## 决策变量
\[
Q^{bid}_{d,t},Q^{LT,clear}_{d,t},Q^{def}_{d,t},Q^{exc}_{d,t},Q^{net}_{d,t},Q^{dev-}_{d,t},Q^{dev+}_{d,t},u^+_{d,t},u^-_{d,t},Z_{d,\omega},\eta_d,\xi_{d,\omega}
\]

## 目标函数
\[
\min \;
\sum_{\omega\in\Omega}\pi_\omega Z_{d,\omega}
+\lambda\left(
\eta_d+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_{d,\omega}
\right)
+\lambda_q\sum_{t\in T}(u^+_{d,t}+u^-_{d,t})
\]

## 约束
\[
0\le Q^{bid}_{d,t}\le Q^{bid,max}_{d,t},\quad \forall t
\]
\[
Q^{LT,clear}_{d,t}=Q^{bid}_{d,t},\quad \forall t
\]
\[
Q^{def}_{d,t}\ge (\theta^-_{\text{申}}-\epsilon^-_{def})Q^{actual}_{d,t}-Q^{bid}_{d,t},\quad \forall t
\]
\[
Q^{def}_{d,t}\ge 0,\quad \forall t
\]
\[
Q^{exc}_{d,t}\ge Q^{bid}_{d,t}-(\theta^+_{\text{申}}-\epsilon^+_{exc})Q^{actual}_{d,t},\quad \forall t
\]
\[
Q^{exc}_{d,t}\ge 0,\quad \forall t
\]
\[
Q^{net}_{d,t}=0.6Q^{actual}_{d,t}+Q^{LT,clear}_{d,t},\quad \forall t
\]
\[
Q^{dev-}_{d,t}\ge 0.8Q^{actual}_{d,t}-Q^{net}_{d,t},\quad \forall t
\]
\[
Q^{dev-}_{d,t}\ge 0,\quad \forall t
\]
\[
Q^{dev+}_{d,t}\ge Q^{LT,clear}_{d,t}-(\gamma^+-\epsilon^+_{dev})Q^{actual}_{d,t},\quad \forall t
\]
\[
Q^{dev+}_{d,t}\ge 0,\quad \forall t
\]
\[
Q^{bid}_{d,t}-\bar\rho Q^{actual}_{d,t}=u^+_{d,t}-u^-_{d,t},\quad \forall t
\]
\[
u^+_{d,t}\ge 0,\;u^-_{d,t}\ge 0,\quad \forall t
\]
\[
\begin{aligned}
Z_{d,\omega}=
\sum_{t\in T}\Big[
&\Delta_{d,t,\omega}Q^{LT,clear}_{d,t}
+\kappa_1\Delta^+_{d,t,\omega}Q^{def}_{d,t}
+\kappa_2\Delta^-_{d,t,\omega}Q^{exc}_{d,t}\\
&+\kappa_3\Delta^+_{d,t,\omega}Q^{dev-}_{d,t}
+\kappa_4\Delta^-_{d,t,\omega}Q^{dev+}_{d,t}
\Big],\quad \forall \omega
\end{aligned}
\]
\[
\xi_{d,\omega}\ge Z_{d,\omega}-\eta_d,\quad \forall \omega
\]
\[
\xi_{d,\omega}\ge 0,\quad \forall \omega
\]

并在执行层输出：
\[
P^{bid}_{d,t}=P^{bid,max}_{d,t},\quad \forall t
\]

---

如果你愿意，我下一步可以把这个“改进后的完整优化模型”进一步整理成一版更适合汇报材料的格式，即：
1. **“改动前 / 改动后”对照表**，或  
2. **适合直接写入方案文档的正式版条款文本**。