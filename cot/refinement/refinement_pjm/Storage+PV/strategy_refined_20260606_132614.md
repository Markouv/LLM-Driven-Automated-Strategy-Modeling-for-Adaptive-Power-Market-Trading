以下给出**严格依据推荐报告**、并遵循“最小修改、逐条可追溯”的**完整 refined strategy logic**。我将保留原有“两阶段优化、Stage 1 先做日前、Stage 2 再做实时、Stage 1 输出 \(\widetilde P_t^{DA}\) 作为 Stage 2 已知常数”的整体框架；凡未被建议修改的部分，均明确标注为**“unchanged”**。

---

# 一、总览：本次 refined strategy 的修改范围与来源

本次仅做以下 4 项修改，且每项均对应推荐报告中的明确 recommendation ID：

1. **[Recommendation 1]**  
   移除 Stage 1 中基于 \(\hat\lambda_t^{DA}\) 的日前价格套利目标；改为**稳健承诺导向**目标，并新增**稳健日前承诺上限**约束。

2. **[Recommendation 2]**  
   将 Stage 1 中 C2-DA 的光伏 must-offer 阈值，从基于点预测 \(\hat f_t^{PV,DA}\) 改为基于**区间/保守下界** \(f_{t,\text{low}}^{PV,DA}\)。

3. **[Recommendation 3]**  
   移除 Stage 2 中基于 \(\hat\lambda_\tau^{RT}\) 的实时偏差套利目标；改为**非对称偏差控制**目标，引入正偏差/负偏差变量 \(d_\tau^+, d_\tau^-\)，并设定 \(\pi^- > \pi^+\)。

4. **[Recommendation 4]**  
   在进入优化前，对原始输入预测做**确定性偏差修正**：对 \(\hat f_t^{PV,DA}\)、\(\hat\lambda_t^{DA}\)、\(\hat\lambda_\tau^{RT}\) 分别进行 bias correction。  
   注意：由于 [Recommendation 1] 和 [Recommendation 3] 已将价格项从优化目标中移除，因此经偏差修正后的 \(\hat\lambda_{t,\text{adj}}^{DA}\)、\(\hat\lambda_{\tau,\text{adj}}^{RT}\) **不再参与当前优化目标**，但该预处理步骤仍按建议保留，作为统一输入层修正，并可用于监测、核算或未来参数标定。

---

# 二、输入层预处理（新增，Recommendation 4）

## 2.1 修改原因与作用
**来源：Recommendation 4**

报告指出：  
- \(\hat f_t^{PV,DA}\) 存在系统性正偏差 \(+0.06\)；
- \(\hat\lambda_t^{DA}\) 存在系统性正偏差 \(+95.29\)；
- \(\hat\lambda_\tau^{RT}\) 存在系统性正偏差 \(+38.21\)。

因此，在进入两阶段优化前，先对这些预测输入做确定性偏差修正，以削弱系统性乐观偏差。

## 2.2 新增参数定义

新增如下偏差修正参数：

| 符号 | 含义 | 单位 |
|------|------|------|
| \(b^{PV,DA}\) | 日前光伏归一化预测偏差修正值，初始取 \(0.06\) | — |
| \(b^{\lambda,DA}\) | 日前价格预测偏差修正值，初始取 \(95.29\) | \$/MWh |
| \(b^{\lambda,RT}\) | 实时价格预测偏差修正值，初始取 \(38.21\) | \$/MWh |

## 2.3 偏差修正后的输入

定义修正后输入为：

\[
\hat f_{t,\text{adj}}^{PV,DA}=\max\{0,\hat f_t^{PV,DA}-b^{PV,DA}\},\qquad \forall t\in\mathcal T^{DA}
\]

\[
\hat\lambda_{t,\text{adj}}^{DA}=\hat\lambda_t^{DA}-b^{\lambda,DA},\qquad \forall t\in\mathcal T^{DA}
\]

\[
\hat\lambda_{\tau,\text{adj}}^{RT}=\hat\lambda_\tau^{RT}-b^{\lambda,RT},\qquad \forall \tau\in\mathcal T^{RT}
\]

其中：
- \(\hat f_{t,\text{adj}}^{PV,DA}\) 将用于 Stage 1 的稳健 must-offer 下界构造；
- \(\hat\lambda_{t,\text{adj}}^{DA}\)、\(\hat\lambda_{\tau,\text{adj}}^{RT}\) 在本次 refined model 中**不进入优化目标**，但输入修正步骤本身**保留**。

---

# 三、Refined Stage 1：日前市场稳健承诺优化模型

---

## 3.1 Stage 1 的总体变化说明

### 修改项
- **目标函数修改**：由“最大化日前价格套利收益”改为“最小化可避免弃光与不必要储能循环成本（等价地最大化其负值）”。  
  **来源：Recommendation 1**
- **新增稳健日前承诺上限约束**。  
  **来源：Recommendation 1**
- **must-offer 阈值右端从点预测改为保守下界**。  
  **来源：Recommendation 2**
- **输入采用 bias-corrected 的 \(\hat f_{t,\text{adj}}^{PV,DA}\)**。  
  **来源：Recommendation 4**

### unchanged
以下部分**unchanged**：
- 两阶段时序结构 unchanged；
- Stage 1 的储能功率变量、SOC 变量、光伏分流变量的基本物理含义 unchanged；
- 光伏功率平衡、储能功率上限、SOC 动态、SOC 边界、POI 正反向约束、非负约束等物理可行域结构基本 unchanged，除 must-offer 阈值和新增 commitment cap 外不改变。

---

## 3.2 Stage 1 更新后的符号定义

### 3.2.1 集合与下标
**unchanged**

\[
\mathcal T^{DA}=\{1,2,\dots,24\},\qquad t\in\mathcal T^{DA}
\]

---

### 3.2.2 已知参数（在原参数基础上新增/更新）

#### 原有储能、POI、时间参数
**unchanged**

包括：
\[
\overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis},\ \overline P^{POI},\ \overline P^{POI,imp},\ \Delta t^{DA}=1
\]

#### 原有光伏参数
- \(\overline P^{PV}\)、\(c^{curt}\)、\(\alpha\) 保留，**unchanged**
- 但日前光伏预测输入从原始 \(\hat f_t^{PV,DA}\) 改为经过 Recommendation 4 预处理后再参与稳健构造

#### 新增参数

| 符号 | 含义 | 单位 | 来源 |
|------|------|------|------|
| \(\rho^{dis}\) | 日前放电软惩罚系数，用于抑制不必要放电循环 | \$/MWh | Recommendation 1 |
| \(\rho^{ch}\) | 日前充电软惩罚系数，用于抑制不必要充电循环 | \$/MWh | Recommendation 1 |
| \(m_t^{PV}\) | 日前光伏预测不确定性裕度，可为标量或逐时数组，初始应不小于 \(0.06\) | — | Recommendation 2 |
| \(f_{t,\text{low}}^{PV,DA}\) | 日前光伏可用系数的保守下界 | — | Recommendation 2 |
| \(\overline P_t^{commit,rob}\) | 日前稳健净注入承诺上限 | MW | Recommendation 1 |

其中推荐初值区间可按报告采用：
\[
\rho^{dis}\in[2,5],\qquad \rho^{ch}\in[1,3]
\]

并定义：
\[
f_{t,\text{low}}^{PV,DA}=\max\{0,\hat f_{t,\text{adj}}^{PV,DA}-m_t^{PV}\},\qquad \forall t
\]

说明：
- 这里先用 Recommendation 4 的偏差修正，再用 Recommendation 2 的稳健裕度构造保守下界；
- 该设计完全符合报告“Recommendation 4 可并行实施，且 Recommendation 2 应采用 robust/interval-based threshold”。

---

### 3.2.3 优化变量
除原有变量外，无新增二元/连续物理调度变量。  
因此以下**unchanged**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

变量含义与取值范围**unchanged**。

---

### 3.2.4 中间变量（更新）

原定义：
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]
**unchanged**

原来的“光伏总可用出力”更新为使用 bias-corrected 输入：

\[
P_{t,\text{adj}}^{PV,total,DA}=\hat f_{t,\text{adj}}^{PV,DA}\cdot \overline P^{PV}
\]

同时新增保守下界对应的功率量：

\[
P_{t,\text{floor}}^{PV,DA}=f_{t,\text{low}}^{PV,DA}\cdot \overline P^{PV}
\]

---

## 3.3 Stage 1 更新后的约束条件

### 3.3.1 光伏功率平衡约束

#### C1-DA. 日前光伏功率平衡
**仅输入更新，其结构 unchanged**

原来使用 \(\hat f_t^{PV,DA}\)，现改为 bias-corrected 后的 \(\hat f_{t,\text{adj}}^{PV,DA}\)：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_{t,\text{adj}}^{PV,DA}\cdot \overline P^{PV},
\qquad \forall t\in\mathcal T^{DA}
\]

**来源：Recommendation 4**

**原因与效果**：  
原始 DA PV 预测存在正偏差，若仍直接作为可用光伏总量，会在源头上高估可供分配的 PV。偏差修正后，Stage 1 的可用光伏总量更保守，减少系统性乐观承诺。

---

#### C2-DA. PJM 光伏 must-offer 约束
**此处为结构性修改**

原约束：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha\cdot \hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

修改为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha\cdot f_{t,\text{low}}^{PV,DA}\cdot \overline P^{PV},
\qquad \forall t\in\mathcal T^{DA}
\]

其中

\[
f_{t,\text{low}}^{PV,DA}=\max\{0,\hat f_{t,\text{adj}}^{PV,DA}-m_t^{PV}\}
\]

**来源：Recommendation 2，并结合 Recommendation 4 的输入偏差修正**

**变化前后对比**：
- **Before**：下界由点预测 \(\hat f_t^{PV,DA}\) 直接给出；
- **After**：下界由“偏差修正后的预测再减不确定性裕度”形成的保守区间下界给出。

**原因与效果**：  
报告明确指出：原 C2-DA 的右端建立在“正偏且重尾”的不可靠预测上，导致 must-offer 下界系统性偏高。改为保守下界后，可降低被约束强迫形成不可实现 PV-backed commitment 的概率，从而减少后续 RT 用储能补洞或产生负偏差。

---

### 3.3.2 储能功率约束
以下约束**unchanged**：

#### C3-DA. 日前放电功率上限
\[
P_t^{dis,DA}\le u_t^{DA}\cdot \overline P^{dis},\qquad \forall t
\]

#### C4-DA. 日前充电功率上限（含光伏直充）
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\cdot \overline P^{ch},\qquad \forall t
\]

---

### 3.3.3 储能 SOC 约束
以下约束**unchanged**：

#### C5-DA. 日前 SOC 动态方程
\[
SOC_t^{DA}=SOC_{t-1}^{DA}
+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\cdot \Delta t^{DA},
\qquad \forall t
\]

#### C6-DA. 日前 SOC 边界
\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\qquad \forall t
\]

#### C7-DA. 日前 SOC 初始值
\[
SOC_0^{DA}=SOC_{init}
\]

---

### 3.3.4 并网点（POI）约束

#### C8-DA. 日前 POI 正向注入限制
**unchanged**

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI},\qquad \forall t
\]

#### C9-DA. 日前 POI 反向取电限制
**unchanged**

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\qquad \forall t
\]

---

### 3.3.5 新增稳健日前承诺上限约束

#### C10-DA-new. 稳健日前净注入承诺上限
**新增**

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P_t^{commit,rob},
\qquad \forall t\in\mathcal T^{DA}
\]

等价写为：

\[
P_t^{net,DA}\le \overline P_t^{commit,rob},\qquad \forall t
\]

**来源：Recommendation 1**

**变化前后对比**：
- **Before**：日前净注入只受 POI 上限和储能/SOC 可行域约束；
- **After**：在这些物理约束之外，再加入一个专门用于“稳健承诺形成”的内部上限。

**原因与效果**：  
Recommendation 1 明确要求：Stage 1 不应再由错误的 DA 价格信号驱动激进出清，而要通过稳健承诺上限控制 \(\widetilde P_t^{DA}\) 的形成。  
该约束的直接作用是限制日前承诺量不超过“保守可实现”的水平，降低过度承诺后在 RT 因 PV 偏差或储能覆盖不足而形成的 shortfall exposure。

---

### 3.3.6 非负约束

原 C10-DA 改为编号顺延；其内容**unchanged**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA}\ge 0,
\qquad \forall t
\]

---

## 3.4 Stage 1 更新后的目标函数

### 原目标函数
原模型为：

\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
-
c^{curt}P_t^{curt,DA}\Delta t^{DA}
\right]
\]

### 新目标函数
修改为：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\rho^{dis}P_t^{dis,DA}\Delta t^{DA}
-\rho^{ch}P_t^{ch,DA}\Delta t^{DA}
\right]
\]

也可写为等价的最小化形式：

\[
\min \sum_{t=1}^{24}
\left[
c^{curt}P_t^{curt,DA}
+\rho^{dis}P_t^{dis,DA}
+\rho^{ch}P_t^{ch,DA}
\right]\Delta t^{DA}
\]

**来源：Recommendation 1**

**变化前后对比**：
- **Before**：最大化基于 \(\hat\lambda_t^{DA}\) 的日前收入；
- **After**：不再使用 \(\hat\lambda_t^{DA}\) 进行套利，而是优先减少弃光，同时抑制不必要的储能充放电循环。

**原因与效果**：  
由于 \(\lambda^{DA}\) 预测被报告判定为 INVALID，且方向准确率仅 40%，继续把它作为绑定日前财务承诺的主驱动，会系统性推高激进放电/外送和承诺水平。  
移除该价格套利项后，Stage 1 的优化逻辑由“投机性价格驱动”转为“可实现承诺驱动”，配合稳健承诺上限 \(\overline P_t^{commit,rob}\)，可降低错误价格信号进入 KKT 系统后对边际决策的扭曲。

---

## 3.5 Stage 1 输出

输出定义**unchanged**：

\[
\boxed{
\widetilde P_t^{DA}:=P_t^{net,DA*}
=
P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},
\qquad \forall t\in\mathcal T^{DA}
}
\]

但其形成机制已改变：

- **Before**：\(\widetilde P_t^{DA}\) 主要受 DA 价格套利驱动；
- **After**：\(\widetilde P_t^{DA}\) 由“弃光-循环权衡 + 稳健承诺上限 + 保守 PV must-offer”共同决定。

---

# 四、Refined Stage 2：实时市场非对称偏差控制优化模型

---

## 4.1 Stage 2 的总体变化说明

### 修改项
- **目标函数修改**：移除 \(\hat\lambda_\tau^{RT}\) 驱动的实时偏差套利项。  
  **来源：Recommendation 3**
- **新增正偏差 / 负偏差分解变量 \(d_\tau^+, d_\tau^-\)**，并用非对称罚系数 \(\pi^+,\pi^-\) 替代价格项。  
  **来源：Recommendation 3**
- 输入层仍保留 Recommendation 4 对 \(\hat\lambda_\tau^{RT}\) 的偏差修正，但该修正后的价格不再进入当前优化目标。  
  **来源：Recommendation 4**

### unchanged
以下部分**unchanged**：
- 实时时段定义与 DA-to-RT 映射 unchanged；
- \(\widetilde P_t^{DA}\) 仍作为 Stage 2 已知常数输入 unchanged；
- 实时光伏功率平衡、储能功率上限、爬坡约束、SOC 动态、SOC 边界、POI 正反向约束、非负约束均 unchanged；
- 退化成本和弃光成本项保留 unchanged。

---

## 4.2 Stage 2 更新后的符号定义

### 4.2.1 集合与下标
**unchanged**

\[
\mathcal T^{RT}=\{1,2,\dots,48\},\quad
\tau\in\mathcal T^{RT},\quad
t(\tau)=\lceil \tau/2\rceil
\]

---

### 4.2.2 已知参数

#### 来自 Stage 1 的固定参数
**unchanged**

\[
\widetilde P_t^{DA},\qquad \forall t\in\mathcal T^{DA}
\]

#### 原有储能、光伏、POI、时间参数
**unchanged**

包括：
\[
\overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},
\eta^{ch},\eta^{dis}, c^{deg}, \Delta P^{ramp},
\overline P^{PV}, \hat f_\tau^{PV,RT}, c^{curt},
\overline P^{POI}, \overline P^{POI,imp}, \Delta t^{RT}=0.5
\]

其中 RT 光伏预测 \(\hat f_\tau^{PV,RT}\) 依据报告被认为可靠，因此**unchanged**。

#### 新增参数

| 符号 | 含义 | 单位 | 来源 |
|------|------|------|------|
| \(\pi^+\) | 正偏差惩罚系数，对 \(d_\tau^+\) 计罚 | \$/MWh | Recommendation 3 |
| \(\pi^-\) | 负偏差惩罚系数，对 \(d_\tau^-\) 计罚 | \$/MWh | Recommendation 3 |

并满足：

\[
\pi^- > \pi^+ \ge 0
\]

推荐初值区间按报告取：
\[
\pi^- \in [80,100],\qquad \pi^+ \in [0,20]
\]

---

### 4.2.3 优化变量

原有变量以下均**unchanged**：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT}
\]

#### 新增变量

| 符号 | 含义 | 单位 | 取值范围 |
|------|------|------|---------|
| \(d_\tau^+\) | 实时相对日前承诺的正偏差（超发/超注入部分） | MW | \(\ge 0\) |
| \(d_\tau^-\) | 实时相对日前承诺的负偏差（少发/欠注入部分） | MW | \(\ge 0\) |

**来源：Recommendation 3**

---

### 4.2.4 中间变量（更新）

原来的实时净注入定义**unchanged**：

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

原来的偏差量定义：

\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
\]

保留其含义，但新增分解关系：

\[
\Delta P_\tau^{net}=d_\tau^+-d_\tau^-
\]

即

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=d_\tau^+-d_\tau^-,
\qquad \forall \tau
\]

---

## 4.3 Stage 2 更新后的约束条件

### 4.3.1 光伏功率平衡约束
**unchanged**

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\cdot \overline P^{PV},
\qquad \forall \tau
\]

---

### 4.3.2 储能功率约束
以下均**unchanged**：

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\cdot \overline P^{dis},\qquad \forall \tau
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\cdot \overline P^{ch},\qquad \forall \tau
\]

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\qquad \forall \tau\ge 2
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},\qquad \forall \tau\ge 2
\]

---

### 4.3.3 储能 SOC 约束
以下均**unchanged**：

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}
\cdot \Delta t^{RT},
\qquad \forall \tau
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\qquad \forall \tau
\]

\[
SOC_0^{RT}=SOC_{init}
\]

---

### 4.3.4 并网点（POI）约束
以下均**unchanged**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\qquad \forall \tau
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\qquad \forall \tau
\]

---

### 4.3.5 新增偏差分解约束

#### C-RT-new. 实时偏差分解约束
**新增**

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde P_{t(\tau)}^{DA}
=
d_\tau^+-d_\tau^-,
\qquad \forall \tau\in\mathcal T^{RT}
\]

或写成：

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=d_\tau^+-d_\tau^-,
\qquad \forall \tau
\]

并配合

\[
d_\tau^+\ge 0,\qquad d_\tau^-\ge 0,\qquad \forall \tau
\]

**来源：Recommendation 3**

**变化前后对比**：
- **Before**：偏差量 \(\Delta P_\tau^{net}\) 只是目标函数中的隐式代数表达；
- **After**：显式引入正偏差、负偏差变量，以便对不同方向偏差施加不同内部惩罚。

**原因与效果**：  
报告指出当前 RT 价格预测 INVALID，不能再让实时调度追逐预测价差。改为显式控制偏差，且令 \(\pi^- > \pi^+\)，直接编码“欠交付比超交付更有害”的经营逻辑，从而让实时调度围绕**守住日前承诺**而非**投机实时价差**运行。

---

### 4.3.6 非负约束
原有功率变量非负约束**unchanged**，并新增偏差变量非负：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT}\ge 0,\qquad \forall \tau
\]

\[
d_\tau^+,d_\tau^- \ge 0,\qquad \forall \tau
\]

---

## 4.4 Stage 2 更新后的目标函数

### 原目标函数
原模型为：

\[
\max Z^{RT}
=
\sum_{\tau=1}^{48}
\left[
\hat\lambda_\tau^{RT}
\left(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}\right)\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

### 新目标函数
修改为：

\[
\max Z^{RT}_{ref}
=
\sum_{\tau=1}^{48}
\left[
-\pi^+ d_\tau^+\Delta t^{RT}
-\pi^- d_\tau^-\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

等价最小化形式为：

\[
\min \sum_{\tau=1}^{48}
\left[
\pi^+ d_\tau^+\Delta t^{RT}
+\pi^- d_\tau^-\Delta t^{RT}
+\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
+c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

其中满足：

\[
\pi^- > \pi^+
\]

**来源：Recommendation 3**

**变化前后对比**：
- **Before**：偏差的经济系数由不可靠的 \(\hat\lambda_\tau^{RT}\) 决定；
- **After**：偏差的经济系数由内部稳健参数 \(\pi^+,\pi^-\) 决定，且对负偏差处罚更重。

**原因与效果**：  
因为 RT 价格方向准确率仅 40%，让模型基于 \(\hat\lambda_\tau^{RT}\) 去主动偏离日前承诺，会造成无效充放电与 SOC 重定位。改成非对称偏差控制后，实时优化将优先：
1. 避免负偏差；
2. 在此基础上控制电池 throughput；
3. 尽量减少弃光。

这与 Recommendation 3 的“deviation-risk control rather than unreliable RT price speculation”完全一致。

---

# 五、完整 refined 两阶段模型汇总

---

## 5.1 Stage 1：稳健日前承诺优化

### 决策变量
\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

### 目标函数
\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\rho^{dis}P_t^{dis,DA}\Delta t^{DA}
-\rho^{ch}P_t^{ch,DA}\Delta t^{DA}
\right]
\]

### 约束
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_{t,\text{adj}}^{PV,DA}\cdot \overline P^{PV},
\qquad \forall t
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha\cdot f_{t,\text{low}}^{PV,DA}\cdot \overline P^{PV},
\qquad \forall t
\]

\[
f_{t,\text{low}}^{PV,DA}=\max\{0,\hat f_{t,\text{adj}}^{PV,DA}-m_t^{PV}\},
\qquad \forall t
\]

\[
P_t^{dis,DA}\le u_t^{DA}\cdot \overline P^{dis},\qquad \forall t
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\cdot \overline P^{ch},\qquad \forall t
\]

\[
SOC_t^{DA}=SOC_{t-1}^{DA}
+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA},
\qquad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\qquad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI},\qquad \forall t
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\qquad \forall t
\]

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P_t^{commit,rob},\qquad \forall t
\]

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA}\ge 0,\qquad \forall t
\]

并输出：

\[
\widetilde P_t^{DA}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*}
\]

---

## 5.2 Stage 2：实时非对称偏差控制优化

### 决策变量
\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT},\ d_\tau^+,\ d_\tau^-
\]

### 目标函数
\[
\max Z^{RT}_{ref}
=
\sum_{\tau=1}^{48}
\left[
-\pi^+ d_\tau^+\Delta t^{RT}
-\pi^- d_\tau^-\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

### 约束
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\cdot \overline P^{PV},
\qquad \forall \tau
\]

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\cdot \overline P^{dis},\qquad \forall \tau
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\cdot \overline P^{ch},\qquad \forall \tau
\]

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\qquad \forall \tau\ge 2
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},\qquad \forall \tau\ge 2
\]

\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}
+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},
\qquad \forall \tau
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\qquad \forall \tau
\]

\[
SOC_0^{RT}=SOC_{init}
\]

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\qquad \forall \tau
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\qquad \forall \tau
\]

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde P_{t(\tau)}^{DA}
=
d_\tau^+-d_\tau^-,
\qquad \forall \tau
\]

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT}\ge 0,\qquad \forall \tau
\]

\[
d_\tau^+,d_\tau^-\ge 0,\qquad \forall \tau
\]

---

# 六、与原模型的逐项对比说明

---

## 6.1 Stage 1 对比

### 变更 1：移除 DA 价格套利目标
**来源：Recommendation 1**

- **原逻辑**：  
  用 \(\hat\lambda_t^{DA}\) 驱动日前净注入 \(P_t^{net,DA}\)；
- **新逻辑**：  
  不再追逐日前价格套利，而是最小化弃光和不必要储能充放电。

**效果**：  
减少由无效 DA 价格预测导致的激进日前放电和高承诺水平。

---

### 变更 2：新增稳健承诺上限
**来源：Recommendation 1**

- **原逻辑**：  
  日前承诺主要由价格目标和物理上界共同决定；
- **新逻辑**：  
  额外要求
  \[
  P_t^{net,DA}\le \overline P_t^{commit,rob}
  \]
  使 \(\widetilde P_t^{DA}\) 不超过保守可实现上限。

**效果**：  
将日前承诺形成机制从“投机性”改为“稳健可交付性优先”。

---

### 变更 3：must-offer 下界改为保守区间下界
**来源：Recommendation 2**

- **原逻辑**：  
  \[
  P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \hat f_t^{PV,DA}\overline P^{PV}
  \]
- **新逻辑**：  
  \[
  P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha f_{t,\text{low}}^{PV,DA}\overline P^{PV}
  \]

**效果**：  
缓解由于 PV 点预测正偏导致的强制过度报价。

---

### 变更 4：输入先做 bias correction
**来源：Recommendation 4**

- **原逻辑**：直接使用原始 \(\hat f_t^{PV,DA},\hat\lambda_t^{DA}\)
- **新逻辑**：先构造 \(\hat f_{t,\text{adj}}^{PV,DA},\hat\lambda_{t,\text{adj}}^{DA}\)

**效果**：  
从输入层先行降低系统性乐观偏差。

---

## 6.2 Stage 2 对比

### 变更 5：移除 RT 价格套利目标
**来源：Recommendation 3**

- **原逻辑**：  
  用 \(\hat\lambda_\tau^{RT}\) 决定偏离日前承诺是否有利；
- **新逻辑**：  
  不再依赖 RT 价格预测，而是通过偏差惩罚管理相对日前承诺的偏离。

**效果**：  
减少因错误 RT 价格信号导致的无效充放电和 SOC 扭曲。

---

### 变更 6：引入正负偏差变量并非对称惩罚
**来源：Recommendation 3**

- **原逻辑**：  
  偏差只通过单一价格项隐式定价；
- **新逻辑**：  
  \[
  P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=d_\tau^+-d_\tau^-
  \]
  并在目标中施加
  \[
  -\pi^+ d_\tau^--\pi^- d_\tau^-
  \]
  其中 \(\pi^- > \pi^+\)。

**效果**：  
显式体现“少发/欠交付风险大于多发”的经营偏好，使实时调度更偏向守承诺、保 SOC、控退化。

---

### 变更 7：RT 输入层价格仍做 bias correction，但不进入目标
**来源：Recommendation 4，与 Recommendation 3 共同作用**

- **原逻辑**：RT 价格直接进入目标；
- **新逻辑**：RT 价格先修正，但当前不参与目标函数。

**效果**：  
保持输入层一致性，并为后续监测与可能的未来再引入有限价格信号预留接口；同时不违背 Recommendation 3 对“移除套利项”的要求。

---

# 七、Refined strategy 的完整执行流程

---

## Step 0：输入预处理
先做 Recommendation 4 的偏差修正：

\[
\hat f_{t,\text{adj}}^{PV,DA}=\max\{0,\hat f_t^{PV,DA}-b^{PV,DA}\}
\]

\[
\hat\lambda_{t,\text{adj}}^{DA}=\hat\lambda_t^{DA}-b^{\lambda,DA}
\]

\[
\hat\lambda_{\tau,\text{adj}}^{RT}=\hat\lambda_\tau^{RT}-b^{\lambda,RT}
\]

再基于 \(\hat f_{t,\text{adj}}^{PV,DA}\) 构造：

\[
f_{t,\text{low}}^{PV,DA}=\max\{0,\hat f_{t,\text{adj}}^{PV,DA}-m_t^{PV}\}
\]

---

## Step 1：Stage 1 日前稳健承诺优化
在 D-1 11:00 前，求解 refined Stage 1：

- 目标：减少弃光、减少不必要循环；
- 约束：保留所有物理约束；
- must-offer 使用保守下界；
- 新增稳健承诺上限 \(\overline P_t^{commit,rob}\)。

输出：

\[
\widetilde P_t^{DA}=P_t^{net,DA*}
\]

---

## Step 2：Stage 2 实时非对称偏差控制优化
运行日开始时，输入 \(\widetilde P_t^{DA}\) 并求解全天 RT 调度：

- 目标：优先控制相对日前承诺的偏差，尤其避免负偏差；
- 保留退化成本和弃光惩罚；
- 不再使用实时价格预测做套利。

---

# 八、结论： refined strategy 的核心经营逻辑

一句话概括：

- **Stage 1** 不再“赌 DA 价格”，而是形成**可实现、可交付、保守的日前承诺**；
- **Stage 2** 不再“赌 RT 价格”，而是围绕日前承诺做**非对称偏差控制**，重点避免欠交付；
- 同时在输入层对已知的系统性正偏差做预处理。

这四项变化与推荐报告完全一一对应：

- **Recommendation 1**：Stage 1 移除价格套利项 + 新增稳健承诺上限；
- **Recommendation 2**：Stage 1 must-offer 改为保守区间下界；
- **Recommendation 3**：Stage 2 改为非对称偏差控制；
- **Recommendation 4**：输入层 bias correction。

如果你愿意，我下一步可以把上面的 refined strategy 再整理成一版**“论文/报告可直接粘贴的正式模型描述稿”**，把编号统一成 C1、C2、… 和 Proposition-style 的书写格式。