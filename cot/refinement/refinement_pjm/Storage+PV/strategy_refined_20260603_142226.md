以下给出**基于改进建议报告、且严格可追溯到推荐ID的 refined strategy logic**。我只修改报告明确要求修改的部分；凡未被建议修改的逻辑，均明确标注为**“不变”**。

---

# 储能+光伏参与 PJM 日前市场与实时市场的两次优化模型（改进版）

## 总体说明

该改进版仍保持原有的**两阶段优化框架**，并继续保持原策略的**预测输入形式不变**：

- **Stage 1（日前）**：仍基于日前点预测输入进行优化；
- **Stage 2（实时）**：仍基于实时点预测输入进行优化；
- 但根据推荐意见，对：
  1. **日前价格输入的偏差修正与充电侧保守化**进行调整；
  2. **日前承诺从“硬等于物理净注入”改为“可保守下调的软承诺”**；
  3. **实时目标函数从“基于 RT 价格预测的套利目标”改为“偏差控制 + 轨迹平滑的鲁棒目标”**；
  4. **实时求解方式从“全日一次性求解”改为“滚动时域优化”**；
  5. **实时充放电功率上限加入 reserve margin**。

---

# 一、Stage 1：日前市场投标决策模型（改进版）

---

## 1. 符号定义

## 1.1 集合与下标

**不变**

\[
\mathcal{T}^{DA}=\{1,2,\dots,24\},\quad t\in\mathcal{T}^{DA}
\]

---

## 1.2 已知参数（输入数据）

### 1.2.1 原有参数中保持不变者

以下参数**不变**：

- 储能参数：
  \[
  \overline{P}^{dis},\ \overline{P}^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis}
  \]
- 光伏参数：
  \[
  \overline{P}^{PV},\ \hat f_t^{PV,DA},\ c^{curt}
  \]
- POI 参数：
  \[
  \overline{P}^{POI},\ \overline{P}^{POI,imp}
  \]
- 时间参数：
  \[
  \Delta t^{DA}=1\text{ h}
  \]
- 风险控制参数：
  \[
  \alpha
  \]

### 1.2.2 修改与新增参数

#### （Rec 5）日前价格偏差修正参数

定义日前修正价格：

\[
\hat\lambda_{t,adj}^{DA}=\hat\lambda_t^{DA}-b_{\lambda,DA}
\]

其中：

- \(\hat\lambda_t^{DA}\)：原始日前 LMP 预测，**不变**
- \(b_{\lambda,DA}\)：日前价格偏差修正项，单位 \$/MWh  
  推荐初值：
  \[
  b_{\lambda,DA}=4.5
  \]

**来源：Rec 5**

---

#### （Rec 5）日前充电保守系数

\[
\gamma_{ch}^{DA}\in[0,1]
\]

表示日前充电侧 reserve margin / derate 系数。推荐初值：

\[
\gamma_{ch}^{DA}=10\%
\]

**来源：Rec 5**

---

#### （Rec 6）日前承诺风险惩罚系数

\[
\rho_{risk}^{DA}\ge 0
\]

表示对“物理可实现净注入与财务承诺之间保守留白”的惩罚系数，单位 \$/MWh。推荐初值：

\[
\rho_{risk}^{DA}\in[20,40]
\]

**来源：Rec 6**

---

## 1.3 优化变量（决策变量）

### 1.3.1 原有变量中保持不变者

以下 Stage 1 决策变量**不变**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

---

### 1.3.2 新增变量

#### （Rec 6）日前财务承诺变量

\[
\widetilde{P}_t^{DA}
\]

含义：日前市场提交并传递给 Stage 2 的**财务净注入承诺量**。  
与原模型不同，它不再是求解后由物理净注入“事后等式定义”的结果，而是在 Stage 1 中作为**显式优化变量**决定。

**来源：Rec 6**

---

#### （Rec 6）日前承诺松弛/保守留白变量

\[
r_t^{DA}\ge 0
\]

含义：物理净注入能力与财务承诺之间的保守缓冲量。若

\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

则有

\[
r_t^{DA}=P_t^{net,DA}-\widetilde{P}_t^{DA}
\]

它反映“少承诺一点”的保守程度。

**来源：Rec 6**

---

## 1.4 中间变量（辅助表达）

### 1.4.1 保持不变

原辅助量**不变**：

\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

\[
P_t^{PV,total,DA}=\hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

---

# 2. Stage 1 约束条件

---

## 2.1 光伏功率平衡约束

### C1-DA. 日前光伏功率平衡  
**不变**

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA}\cdot \overline P^{PV},
\quad \forall t
\]

### C2-DA. PJM 光伏必须报价规则  
**不变**

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha \cdot \hat f_t^{PV,DA}\cdot \overline P^{PV},
\quad \forall t
\]

---

## 2.2 储能功率约束

### C3-DA. 日前放电功率上限  
**不变**

\[
P_t^{dis,DA}\le u_t^{DA}\cdot \overline P^{dis},
\quad \forall t
\]

### C4-DA. 日前充电功率上限（修改）

**原模型：**
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\cdot \overline P^{ch}
\]

**改进后：**
\[
P_t^{ch,DA}+P_t^{PV2B,DA}
\le
(1-u_t^{DA})(1-\gamma_{ch}^{DA})\overline P^{ch},
\quad \forall t
\]

**来源：Rec 5**

**修改原因与效果：**
由于 \(\lambda^{DA}\) 存在正偏差，原模型容易过度乐观地安排充电，导致 C4-DA 过早绑定并形成脆弱的日前基线。加入充电 derate 后，日前阶段保留部分充电灵活性，降低过度充电定位风险。

---

## 2.3 储能 SOC 约束

### C5-DA. 日前 SOC 动态方程  
**不变**

\[
SOC_t^{DA}
=
SOC_{t-1}^{DA}
+
\frac{
\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})
-
P_t^{dis,DA}/\eta^{dis}
}{E_{max}}
\cdot \Delta t^{DA},
\quad \forall t
\]

### C6-DA. 日前 SOC 边界  
**不变**

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},
\quad \forall t
\]

### C7-DA. 日前 SOC 初始值  
**不变**

\[
SOC_0^{DA}=SOC_{init}
\]

---

## 2.4 POI 约束

### C8-DA. 日前 POI 正向注入限制  
**不变**

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\le \overline P^{POI},
\quad \forall t
\]

### C9-DA. 日前 POI 反向取电限制  
**不变**

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}
\le \overline P^{POI,imp},
\quad \forall t
\]

---

## 2.5 新增日前承诺链接约束

### C10-DA-new. 日前承诺与物理净注入链接

\[
\widetilde P_t^{DA}
=
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}-r_t^{DA},
\quad \forall t
\]

等价地也可写成：

\[
P_t^{net,DA}-\widetilde P_t^{DA}=r_t^{DA},\quad \forall t
\]

其中

\[
r_t^{DA}\ge 0
\]

因此自动得到：

\[
\widetilde P_t^{DA}\le P_t^{net,DA}
\]

**来源：Rec 6**

**修改原因与效果：**
原模型中，Stage 1 输出承诺量被硬性设为物理净注入最优值，导致日前价格高估时承诺过满。现在允许承诺量相对物理计划保守下调，以显式管理 Stage 1 向 Stage 2 传递的承诺风险。

---

## 2.6 非负约束

### C11-DA. 原有功率变量非负  
**不变**

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA}\ge 0,\quad \forall t
\]

### C12-DA-new. 新增变量非负约束

\[
r_t^{DA}\ge 0,\quad \forall t
\]

**来源：Rec 6**

对 \(\widetilde P_t^{DA}\)，报告未要求增加额外上下界，因此除通过链接约束和 POI/物理约束隐含限制外，**不额外新增限制**。

---

# 3. Stage 1 目标函数（改进版）

---

## 3.1 原目标函数与问题

原模型目标为：

\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
-
c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}
\right]
\]

问题在于：  
- 使用了**未经修正的 \(\hat\lambda_t^{DA}\)**；
- 收益直接作用在物理净注入上；
- 未对“财务承诺过激进”进行显式惩罚。

---

## 3.2 改进后目标函数

根据 **Rec 5 + Rec 6**，Stage 1 目标函数改为：

\[
\max Z_{new}^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_{t,adj}^{DA}\cdot \widetilde P_t^{DA}\cdot \Delta t^{DA}
-
c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}
-
\rho_{risk}^{DA}\cdot r_t^{DA}\cdot \Delta t^{DA}
\right]
\]

其中

\[
\hat\lambda_{t,adj}^{DA}=\hat\lambda_t^{DA}-b_{\lambda,DA}
\]

**来源：Rec 5, Rec 6**

---

## 3.3 经济含义

- \(\hat\lambda_{t,adj}^{DA}\cdot \widetilde P_t^{DA}\)：  
  用**修正后的日前价格预测**对**日前财务承诺量**计价，而不是直接对物理净注入计价。  
  这使日前投标更符合 PJM 财务承诺逻辑，也降低对偏高日前电价预测的依赖。  
  **来源：Rec 5, Rec 6**

- \(-\rho_{risk}^{DA}r_t^{DA}\Delta t^{DA}\)：  
  对“少承诺”施加成本，避免模型无限保守；但只要价格信号不足以支撑高承诺，模型会适度保留 buffer。  
  **来源：Rec 6**

- \(-c^{curt}P_t^{curt,DA}\Delta t^{DA}\)：  
  **不变**

---

## 3.4 Stage 1 输出（修改）

**原模型输出：**

\[
\widetilde P_t^{DA}:=P_t^{net,DA*}
\]

**改进后输出：**

\[
\boxed{
\widetilde P_t^{DA}=\widetilde P_t^{DA*},\quad \forall t\in\mathcal T^{DA}
}
\]

即：  
Stage 1 输出的是**优化变量形式的日前财务承诺量**，而不再是物理净注入的事后恒等式。

**来源：Rec 6**

---

# 二、Stage 2：实时市场调度模型（改进版）

---

# 1. 总体求解范式修改

## 1.1 原求解方式

原模型在运行日开始时对全日 \(48\) 个半小时段**一次性求解**。

## 1.2 改进后求解方式

根据 **Rec 2**，Stage 2 改为**滚动时域（rolling horizon / receding horizon）优化**：

- 在每个实时决策步 \(k\)；
- 以当前已知状态（尤其是当前 \(SOC\) 及上一时段执行功率）为初值；
- 在窗口
  \[
  \mathcal H(k)=\{k,k+1,\dots,k+H-1\}
  \]
  上求解 RT 优化问题，其中推荐：
  \[
  H\in[6,12]
  \]
  初始可取
  \[
  H=8
  \]
- 仅执行当前步 \(k\) 的决策；
- 到下一步 \(k+1\) 时，用更新后的状态重新求解。

**来源：Rec 2**

---

# 2. Stage 2 符号定义

---

## 2.1 集合与下标

### 全日集合  
**不变**

\[
\mathcal T^{RT}=\{1,2,\dots,48\},\quad \tau\in\mathcal T^{RT}
\]

\[
t(\tau)=\lceil \tau/2\rceil
\]

### 新增滚动窗口集合（Rec 2）

在每个滚动步 \(k\)，定义：

\[
\mathcal H(k)=\{\tau\mid \tau=k,k+1,\dots,\min(k+H-1,48)\}
\]

其中：

- \(k\)：当前滚动优化起点；
- \(H\)：滚动优化视窗长度。

**来源：Rec 2**

---

## 2.2 已知参数

### 2.2.1 保持不变者

以下 Stage 2 参数**不变**：

- \(\overline P^{dis},\overline P^{ch},E_{max},SOC_{min},SOC_{max},\eta^{ch},\eta^{dis},c^{deg},\Delta P^{ramp}\)
- \(\overline P^{PV},\hat f_\tau^{PV,RT},c^{curt}\)
- \(\overline P^{POI},\overline P^{POI,imp}\)
- \(\hat\lambda_\tau^{RT}\)
- \(\Delta t^{RT}=0.5\) h
- 来自 Stage 1 的 \(\widetilde P_t^{DA}\)

---

### 2.2.2 新增参数

#### （Rec 1）偏差惩罚参数

\[
\rho^{dev,+}\ge 0,\qquad \rho^{dev,-}\ge 0
\]

分别表示：

- \(\rho^{dev,+}\)：正偏差（实时净注入高于日前承诺）的惩罚系数，单位 \$/MWh；
- \(\rho^{dev,-}\)：负偏差（实时净注入低于日前承诺）的惩罚系数，单位 \$/MWh。

推荐初值：

\[
\rho^{dev,+}\in[80,120],\qquad \rho^{dev,-}\in[120,180]
\]

且通常取

\[
\rho^{dev,-}>\rho^{dev,+}
\]

以更强惩罚“少发/补回”风险。

**来源：Rec 1**

---

#### （Rec 1）轨迹平滑惩罚参数

\[
\rho^{swing}\ge 0
\]

表示对相邻时段充放电功率波动的惩罚系数，单位 \$/MW-change。推荐初值：

\[
\rho^{swing}\in[5,15]
\]

**来源：Rec 1**

---

#### （Rec 1）保留的弱化 RT 价格系数

\[
\beta_\lambda^{RT}\in[0,0.25]
\]

表示是否保留一部分 RT 价格引导项。推荐初始值：

\[
\beta_\lambda^{RT}=0
\]

即默认**完全移除纯套利驱动**。

**来源：Rec 1**

---

#### （Rec 3）实时放电 reserve margin

\[
\gamma_{dis}^{RT}\in[0,1]
\]

推荐：

\[
\gamma_{dis}^{RT}=10\% \text{ 默认}
\]

当日前 PV 可靠性标记为 UNRELIABLE/INVALID 时，可提高至

\[
\gamma_{dis}^{RT}=15\%
\]

**来源：Rec 3**

---

#### （Rec 4）实时充电 reserve margin

\[
\gamma_{ch}^{RT}\in[0,1]
\]

推荐：

\[
\gamma_{ch}^{RT}=10\%
\]

高弃光夏季 PV 日可提高到

\[
\gamma_{ch}^{RT}=15\%
\]

**来源：Rec 4**

---

## 2.3 优化变量

### 2.3.1 原有变量中保持不变者

以下实时变量**不变**：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT}
\]

---

### 2.3.2 新增变量

#### （Rec 1）实时偏差分解变量

定义实时净偏差：

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=s_\tau^+-s_\tau^-
\]

其中：

\[
s_\tau^+\ge 0,\qquad s_\tau^-\ge 0
\]

含义：

- \(s_\tau^+\)：正偏差量；
- \(s_\tau^-\)：负偏差量。

**来源：Rec 1**

---

#### （Rec 1）充放电轨迹波动绝对值变量

\[
w_\tau^{dis}\ge 0,\qquad w_\tau^{ch}\ge 0
\]

表示相邻时段放电与充电功率变化幅度的绝对值线性化变量：

\[
w_\tau^{dis}\approx |P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|
\]

\[
w_\tau^{ch}\approx |P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|
\]

**来源：Rec 1**

---

## 2.4 中间变量

### 保持不变

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

\[
P_\tau^{PV,total,RT}=\hat f_\tau^{PV,RT}\cdot \overline P^{PV}
\]

原 \(\Delta P_\tau^{net}\) 概念仍可保留为辅助理解，但在优化中由 \(s_\tau^+,s_\tau^-\) 显式表示：

\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=s_\tau^+-s_\tau^-
\]

---

# 3. Stage 2 约束条件（单个滚动窗口内）

以下约束在每个滚动窗口 \(\mathcal H(k)\) 上求解。对任一窗口内时段 \(\tau\in\mathcal H(k)\)，建立如下约束。

---

## 3.1 光伏功率平衡约束

### C1-RT. 实时光伏功率平衡  
**不变**

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\cdot \overline P^{PV},
\quad \forall \tau\in\mathcal H(k)
\]

---

## 3.2 储能功率约束

### C2-RT. 实时放电功率上限（修改）

**原模型：**
\[
P_\tau^{dis,RT}\le u_\tau^{RT}\cdot \overline P^{dis}
\]

**改进后：**
\[
P_\tau^{dis,RT}
\le
u_\tau^{RT}(1-\gamma_{dis}^{RT})\overline P^{dis},
\quad \forall \tau\in\mathcal H(k)
\]

**来源：Rec 3**

**作用：**
预留放电头寸，降低真实场景下“突然撞上放电上限”的概率。

---

### C3-RT. 实时充电功率上限（修改）

**原模型：**
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}
\le
(1-u_\tau^{RT})\overline P^{ch}
\]

**改进后：**
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}
\le
(1-u_\tau^{RT})(1-\gamma_{ch}^{RT})\overline P^{ch},
\quad \forall \tau\in\mathcal H(k)
\]

**来源：Rec 4**

**作用：**
保留充电侧灵活性，避免预测情形下过度占满充电能力而导致 PV2B、弃光和状态切换变脆。

---

### C4-RT. 实时放电功率爬坡约束  
**形式不变**

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},
\quad \forall \tau\in\mathcal H(k),\ \tau\ge k
\]

**说明：**
物理约束本身未被建议修改；改变的是**求解范式（Rec 2）**与**目标函数（Rec 1）**，从而减轻该约束的敏感性，而不是改其数学形式。

---

### C5-RT. 实时充电功率爬坡约束  
**形式不变**

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},
\quad \forall \tau\in\mathcal H(k),\ \tau\ge k
\]

**同上，不变。**

---

## 3.3 储能 SOC 约束

### C6-RT. 实时 SOC 动态方程  
**不变**

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{
\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})
-
P_\tau^{dis,RT}/\eta^{dis}
}{E_{max}}
\cdot \Delta t^{RT},
\quad \forall \tau\in\mathcal H(k)
\]

### C7-RT. 实时 SOC 边界  
**不变**

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},
\quad \forall \tau\in\mathcal H(k)
\]

### C8-RT. 实时 SOC 初始值（滚动更新，Rec 2）

原模型是：

\[
SOC_0^{RT}=SOC_{init}
\]

改进后，在**第一个滚动步 \(k=1\)**：

\[
SOC_{k-1}^{RT}=SOC_{init}
\]

在后续滚动步 \(k>1\)**：**

\[
SOC_{k-1}^{RT}=SOC_{k-1}^{realized}
\]

即每一轮求解都使用上一已执行时段结束后的实际/更新 SOC 作为初始状态。

**来源：Rec 2**

---

## 3.4 POI 约束

### C9-RT. 实时 POI 正向注入限制  
**不变**

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\le \overline P^{POI},
\quad \forall \tau\in\mathcal H(k)
\]

### C10-RT. 实时 POI 反向取电限制  
**不变**

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}
\le \overline P^{POI,imp},
\quad \forall \tau\in\mathcal H(k)
\]

---

## 3.5 新增实时偏差分解约束

### C11-RT-new. 实时偏差分解

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
s_\tau^+-s_\tau^-,
\quad \forall \tau\in\mathcal H(k)
\]

其中

\[
s_\tau^+\ge 0,\qquad s_\tau^-\ge 0
\]

**来源：Rec 1**

**作用：**
将“相对日前承诺的偏差”显式分解为正偏差与负偏差，以便在目标函数中赋予非对称惩罚。

---

## 3.6 新增轨迹平滑绝对值线性化约束

### C12-RT-new. 放电波动线性化

\[
w_\tau^{dis}\ge P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT},
\quad \forall \tau\in\mathcal H(k),\ \tau\ge k
\]

\[
w_\tau^{dis}\ge P_{\tau-1}^{dis,RT}-P_\tau^{dis,RT},
\quad \forall \tau\in\mathcal H(k),\ \tau\ge k
\]

因此：

\[
w_\tau^{dis}\ge |P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|
\]

**来源：Rec 1**

---

### C13-RT-new. 充电波动线性化

\[
w_\tau^{ch}\ge P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT},
\quad \forall \tau\in\mathcal H(k),\ \tau\ge k
\]

\[
w_\tau^{ch}\ge P_{\tau-1}^{ch,RT}-P_\tau^{ch,RT},
\quad \forall \tau\in\mathcal H(k),\ \tau\ge k
\]

因此：

\[
w_\tau^{ch}\ge |P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|
\]

**来源：Rec 1**

---

## 3.7 非负约束

### C14-RT. 原有功率变量非负  
**不变**

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT}\ge 0,
\quad \forall \tau\in\mathcal H(k)
\]

### C15-RT-new. 新增变量非负

\[
s_\tau^+,s_\tau^-,w_\tau^{dis},w_\tau^{ch}\ge 0,
\quad \forall \tau\in\mathcal H(k)
\]

**来源：Rec 1**

---

# 4. Stage 2 目标函数（改进版）

---

## 4.1 原目标函数

原模型为：

\[
\max Z^{RT}
=
\sum_{\tau}
\left[
\hat\lambda_\tau^{RT}\cdot\left(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}\right)\Delta t^{RT}
-\frac{c^{deg}}{2}\cdot throughput
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

问题在于：该目标直接追逐**无效/不稳定 RT 价格预测**，导致预测驱动的剧烈充放电和高爬坡轨迹。

---

## 4.2 改进后鲁棒目标函数

根据 **Rec 1**，在每个滚动步 \(k\) 的窗口 \(\mathcal H(k)\) 上，目标函数改为：

\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H(k)}
\Bigg[
\beta_\lambda^{RT}\hat\lambda_\tau^{RT}(s_\tau^+-s_\tau^-)\Delta t^{RT}
-\rho^{dev,+}s_\tau^+\Delta t^{RT}
-\rho^{dev,-}s_\tau^-\Delta t^{RT}
-\rho^{swing}(w_\tau^{dis}+w_\tau^{ch})
-\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Bigg]
\]

推荐初始设置：

\[
\beta_\lambda^{RT}=0
\]

则目标进一步简化为：

\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H(k)}
\Bigg[
-\rho^{dev,+}s_\tau^+\Delta t^{RT}
-\rho^{dev,-}s_\tau^-\Delta t^{RT}
-\rho^{swing}(w_\tau^{dis}+w_\tau^{ch})
-\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Bigg]
\]

**来源：Rec 1**

---

## 4.3 经济含义

### （Rec 1）偏差控制项

\[
-\rho^{dev,+}s_\tau^+\Delta t^{RT}
-\rho^{dev,-}s_\tau^-\Delta t^{RT}
\]

- 不再以 RT 价格预测为主导进行套利；
- 转而直接惩罚相对日前承诺的偏差；
- 且通常令
  \[
  \rho^{dev,-}>\rho^{dev,+}
  \]
  表示“低于日前承诺”的负偏差风险更大。

---

### （Rec 1）轨迹平滑项

\[
-\rho^{swing}(w_\tau^{dis}+w_\tau^{ch})
\]

抑制过于陡峭的充放电变化，减少 ramp-heavy 调度路径。

---

### 退化成本项  
**不变**

\[
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
\]

---

### 弃光惩罚项  
**不变**

\[
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\]

---

### 弱化价格引导项（可选）

\[
+\beta_\lambda^{RT}\hat\lambda_\tau^{RT}(s_\tau^+-s_\tau^-)\Delta t^{RT}
\]

仅当需要保留少量价格信息时使用；默认建议为 \(0\)。  
这不是恢复原套利逻辑，而只是加入一个**弱权重价格引导**。

**来源：Rec 1**

---

# 三、滚动优化执行流程（完整可执行逻辑）

根据 **Rec 2**，Stage 2 不再是“运行日前开始时全天一次求解”，而是如下完整滚动逻辑。

---

## Step 1：Stage 1 日前求解

输入：

- \(\hat\lambda_t^{DA}\)
- \(\hat f_t^{PV,DA}\)
- \(SOC_{init}\)
- 参数 \(b_{\lambda,DA},\gamma_{ch}^{DA},\rho_{risk}^{DA}\)

求解：

\[
\max Z_{new}^{DA}
\]

满足 Stage 1 全部约束 C1-DA 至 C12-DA。

输出：

\[
\widetilde P_t^{DA*},\quad \forall t=1,\dots,24
\]

这是传递给实时阶段的**日前财务承诺基线**。

---

## Step 2：Stage 2 滚动求解

对

\[
k=1,2,\dots,48
\]

重复执行：

### 2.1 形成滚动窗口

\[
\mathcal H(k)=\{k,k+1,\dots,\min(k+H-1,48)\}
\]

### 2.2 更新初始状态

- 若 \(k=1\)，取
  \[
  SOC_{0}^{RT}=SOC_{init}
  \]
- 若 \(k>1\)，取上一已执行时段的实际/更新状态：
  \[
  SOC_{k-1}^{RT}=SOC_{k-1}^{realized}
  \]
- 同时，爬坡约束中所需的 \(P_{k-1}^{dis,RT}, P_{k-1}^{ch,RT}\) 也取上一已执行值。

### 2.3 在窗口上求解鲁棒 RT 优化

求解：

\[
\max Z_k^{RT}
\]

满足约束 C1-RT 至 C15-RT。

### 2.4 只执行当前时段 \(k\) 的决策

执行：

\[
P_k^{dis,RT*},\ P_k^{ch,RT*},\ P_k^{PV,RT*},\ P_k^{PV2B,RT*},\ P_k^{curt,RT*},\ u_k^{RT*}
\]

而不直接执行未来 \(\tau>k\) 的计划值。

### 2.5 状态推进

依据执行结果与更新信息进入 \(k+1\) 步。

**来源：Rec 2**

---

# 四、与原模型的逐项对比说明

---

## 1. Stage 1 对比

### 1.1 日前价格使用方式

- **原模型**：直接使用 \(\hat\lambda_t^{DA}\)
- **改进后**：使用偏差修正价格
  \[
  \hat\lambda_{t,adj}^{DA}=\hat\lambda_t^{DA}-b_{\lambda,DA}
  \]
- **来源**：Rec 5

**因果逻辑**：  
报告指出 \(\lambda^{DA}\) 存在正偏差，原模型会高估日前充电与承诺价值。做偏差修正后，可降低由价格高估导致的激进日前定位。

---

### 1.2 日前充电上限

- **原模型**：
  \[
  P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch}
  \]
- **改进后**：
  \[
  P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})(1-\gamma_{ch}^{DA})\overline P^{ch}
  \]
- **来源**：Rec 5

**因果逻辑**：  
减少 DA 充电侧被预测价格过度占满的情况，降低 C4_DA_ch_limit 的过早绑定。

---

### 1.3 日前承诺传递机制

- **原模型**：
  \[
  \widetilde P_t^{DA}=P_t^{net,DA*}
  \]
  是求解后的事后恒等式。
- **改进后**：
  \[
  \widetilde P_t^{DA}=P_t^{net,DA}-r_t^{DA},\quad r_t^{DA}\ge 0
  \]
  且 \(\widetilde P_t^{DA}\) 作为优化变量直接进入目标。
- **来源**：Rec 6

**因果逻辑**：  
原模型将“物理可实现净注入”无缓冲地传给实时阶段，导致 Stage 2 继承脆弱基线。新机制将“物理计划”和“财务承诺”分离，使日前承诺可以适度保守。

---

### 1.4 日前目标函数

- **原模型**：最大化物理净注入的 DA 收益
- **改进后**：最大化修正价格下的**承诺收益**，并对保守 slack 施加风险惩罚
  \[
  \max \sum_t \left[\hat\lambda_{t,adj}^{DA}\widetilde P_t^{DA}-c^{curt}P_t^{curt,DA}-\rho_{risk}^{DA}r_t^{DA}\right]\Delta t^{DA}
  \]
- **来源**：Rec 5, Rec 6

---

## 2. Stage 2 对比

### 2.1 实时目标函数结构

- **原模型**：基于 \(\hat\lambda_\tau^{RT}\) 的确定性套利目标
- **改进后**：基于偏差控制 + 轨迹平滑的鲁棒目标，可选保留弱化价格项
- **来源**：Rec 1

**因果逻辑**：  
报告明确指出 RT 价格预测为 INVALID，套利逻辑不可信。因此不能只靠调罚参数微调，必须把目标结构从“追价格”改为“控偏差、抑波动”。

---

### 2.2 实时求解方式

- **原模型**：全日一次性求解
- **改进后**：滚动优化，每步仅执行第一时段控制
- **来源**：Rec 2

**因果逻辑**：  
原模型用全天远期价格预测来驱动当前时段动作，导致大幅 inter-temporal swing。滚动优化缩短前瞻暴露，减弱远端预测误差对当前动作的影响。

---

### 2.3 实时放电上限

- **原模型**：
  \[
  P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis}
  \]
- **改进后**：
  \[
  P_\tau^{dis,RT}\le u_\tau^{RT}(1-\gamma_{dis}^{RT})\overline P^{dis}
  \]
- **来源**：Rec 3

---

### 2.4 实时充电上限

- **原模型**：
  \[
  P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch}
  \]
- **改进后**：
  \[
  P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})(1-\gamma_{ch}^{RT})\overline P^{ch}
  \]
- **来源**：Rec 4

---

### 2.5 爬坡约束与 SOC/POI 约束

- **爬坡约束数学形式**：**不变**
- **SOC 物理方程与边界**：**不变**
- **POI 正反向限额**：**不变**

但这些约束的**行为表现**会因为 Rec 1 和 Rec 2 而改变：  
即不是改约束本身，而是改变导致其高敏感的调度驱动力。

---

# 五、改进后完整模型汇总

---

## Stage 1：日前模型

### 目标函数

\[
\max Z_{new}^{DA}
=
\sum_{t=1}^{24}
\left[
(\hat\lambda_t^{DA}-b_{\lambda,DA})\widetilde P_t^{DA}\Delta t^{DA}
-
c^{curt}P_t^{curt,DA}\Delta t^{DA}
-
\rho_{risk}^{DA}r_t^{DA}\Delta t^{DA}
\right]
\]

### 约束

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA}\overline P^{PV}
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha\hat f_t^{PV,DA}\overline P^{PV}
\]

\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis}
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA}
\le
(1-u_t^{DA})(1-\gamma_{ch}^{DA})\overline P^{ch}
\]

\[
SOC_t^{DA}
=
SOC_{t-1}^{DA}
+
\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA}
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max}
\]

\[
SOC_0^{DA}=SOC_{init}
\]

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI}
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp}
\]

\[
\widetilde P_t^{DA}
=
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}-r_t^{DA}
\]

\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA},r_t^{DA}\ge 0
\]

---

## Stage 2：实时滚动模型（每个窗口 \(\mathcal H(k)\)）

### 目标函数

\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H(k)}
\Bigg[
\beta_\lambda^{RT}\hat\lambda_\tau^{RT}(s_\tau^+-s_\tau^-)\Delta t^{RT}
-\rho^{dev,+}s_\tau^+\Delta t^{RT}
-\rho^{dev,-}s_\tau^-\Delta t^{RT}
-\rho^{swing}(w_\tau^{dis}+w_\tau^{ch})
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Bigg]
\]

推荐默认：

\[
\beta_\lambda^{RT}=0
\]

### 约束

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\overline P^{PV}
\]

\[
P_\tau^{dis,RT}
\le
u_\tau^{RT}(1-\gamma_{dis}^{RT})\overline P^{dis}
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}
\le
(1-u_\tau^{RT})(1-\gamma_{ch}^{RT})\overline P^{ch}
\]

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp}
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp}
\]

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT}
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max}
\]

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI}
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp}
\]

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde P_{t(\tau)}^{DA}
=
s_\tau^+-s_\tau^-
\]

\[
w_\tau^{dis}\ge P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}
\]

\[
w_\tau^{dis}\ge P_{\tau-1}^{dis,RT}-P_\tau^{dis,RT}
\]

\[
w_\tau^{ch}\ge P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}
\]

\[
w_\tau^{ch}\ge P_{\tau-1}^{ch,RT}-P_\tau^{ch,RT}
\]

\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT},s_\tau^+,s_\tau^-,w_\tau^{dis},w_\tau^{ch}\ge 0
\]

---

# 六、推荐ID与修改项对应表

| 修改项 | 推荐ID |
|---|---|
| 日前充电上限加入 \(\gamma_{ch}^{DA}\) derate | Rec 5 |
| 日前价格采用 \(\hat\lambda_t^{DA}-b_{\lambda,DA}\) | Rec 5 |
| 日前承诺变量 \(\widetilde P_t^{DA}\) 显式化 | Rec 6 |
| 新增承诺 slack \(r_t^{DA}\) 与风险惩罚 | Rec 6 |
| 实时目标改为偏差控制 + swing 平滑 | Rec 1 |
| 新增 \(s_\tau^+,s_\tau^-\) 偏差分解 | Rec 1 |
| 新增 \(w_\tau^{dis},w_\tau^{ch}\) 轨迹波动变量 | Rec 1 |
| 保留弱化 RT 价格项 \(\beta_\lambda^{RT}\) | Rec 1 |
| 实时求解从全日一次性改为滚动优化 | Rec 2 |
| 实时放电上限加入 \(\gamma_{dis}^{RT}\) margin | Rec 3 |
| 实时充电上限加入 \(\gamma_{ch}^{RT}\) margin | Rec 4 |

---

如果你愿意，我下一步可以把以上内容进一步整理成一版**“论文/方案文档格式的最终模型描述”**，即按“参数表—变量表—目标函数—约束—调度流程”排版成可直接写入报告的正式版本。