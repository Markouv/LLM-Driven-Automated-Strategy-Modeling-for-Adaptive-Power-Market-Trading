以下给出**基于改进建议报告的 refined strategy logic**。我严格遵循以下原则：

- **每一项修改都标注来源 recommendation ID**
- **只修改被建议修改的部分；未涉及部分明确标注“保持不变”**
- **保持原策略的输入形式仍为点预测**（DA 使用点预测价格与点预测光伏，RT 使用点预测价格与点预测光伏），只是按建议对输入与目标进行保守化/稳健化处理
- 输出为**完整、可执行的两阶段优化决策逻辑**，不输出代码

---

# 一、总体说明：本次 refined strategy 的核心变化

相对于原始策略， refined strategy 保留：

- **两阶段结构保持不变**
  - Stage 1：D-1 日 11:00 前完成日前优化
  - Stage 2：运行日开始时全天一次性求解实时优化
- **Stage 2 仍将 Stage 1 输出的日前净注入承诺 \(\widetilde P_t^{DA}\) 作为已知常数参数输入**
- **储能 SOC 动态、POI 进出口物理约束、PV 平衡、非负约束、二元充放电逻辑的基本结构保持不变**
- **仍基于点预测输入，而非改成概率场景模型**

本次仅根据建议报告，对以下六部分进行修改：

1. **R1**：将 DA 目标从“原始日前价格驱动的确定性套利”改为**稳健/规则型 DA 投标目标**
2. **R2**：对 DA 充放电功率上限引入**非对称降额**
3. **R3**：将 DA 的 POI 正向注入上限从硬约束改为**带缓冲裕度和高罚金 slack 的软商业上限**
4. **R4**：提高 RT 充/放电爬坡有效限值
5. **R5**：在 RT 目标中加入**偏差风险惩罚**和**上行备用裕度价值**
6. **R6**：对 DA/RT 光伏点预测输入做**偏差修正 + 保守裕度**

---

# 二、Refined Stage 1：日前市场投标决策模型

---

## 1. Stage 1 符号定义

## 1.1 集合与下标

**保持不变**

\[
\mathcal T^{DA}=\{1,2,\dots,24\},\quad t\in\mathcal T^{DA}
\]

---

## 1.2 已知参数

### 1.2.1 原有参数中保持不变者

以下参数**保持不变**：

- 储能物理参数：
  \[
  \overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis}
  \]
- 光伏装机与弃光成本：
  \[
  \overline P^{PV},\ c^{curt}
  \]
- POI 物理边界：
  \[
  \overline P^{POI},\ \overline P^{POI,imp}
  \]
- DA 点预测输入与时间参数：
  \[
  \hat\lambda_t^{DA},\ \hat f_t^{PV,DA},\ \Delta t^{DA}=1
  \]
- PJM must-offer 相关参数：
  \[
  \alpha
  \]

---

### 1.2.2 新增参数

#### [R1] 日前稳健/规则型目标参数

为替代原始的“完全由 \(\hat\lambda_t^{DA}\) 驱动”的套利目标，引入：

- \(\bar\lambda_t^{DA}\)：**稳健化后的日前价格系数**，单位 \$/MWh  
  其来源为对原始点预测 \(\hat\lambda_t^{DA}\) 做 capped / shrunk / fallback 处理后的内部优化系数。  
  满足：
  \[
  \bar\lambda_t^{DA}=
  \begin{cases}
  \text{cap/shrink}(\hat\lambda_t^{DA}), & \text{若 } da\_mode=\text{robust}\\
  0, & \text{若 } da\_mode=\text{fallback}
  \end{cases}
  \]
- \(\rho_{net}\)：DA 净注入绝对量惩罚系数，单位 \$/MWh
- \(\rho_{swing}\)：DA 相邻时段净注入波动惩罚系数，单位 \$/MWh
- \(da\_mode\in\{\text{robust},\text{fallback}\}\)：DA 目标模式  
  根据报告，当前 \(\lambda^{DA}\) usability 为 **INVALID**，因此默认采用：
  \[
  da\_mode=\text{fallback}
  \]
  即将 DA 价格套利项降为零，仅保留保守投标与平滑控制逻辑。  
  这对应报告中“Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.”

> 说明：这仍然是**点预测输入框架**，并未改为概率预测；只是将原始点预测价格从“直接决定边际套利”的角色，改为“经稳健处理后再使用，或在 INVALID 时置零”。

---

#### [R2] 日前电池功率降额参数

- \(\delta_{dis}^{DA}\in[0,1)\)：DA 放电功率降额比例
- \(\delta_{ch}^{DA}\in[0,1)\)：DA 充电功率降额比例

对应有效功率上限：
\[
\overline P_{eff}^{dis,DA}=(1-\delta_{dis}^{DA})\overline P^{dis}
\]
\[
\overline P_{eff}^{ch,DA}=(1-\delta_{ch}^{DA})\overline P^{ch}
\]

推荐取值来自报告：

- 基准：
  \[
  \delta_{dis}^{DA}=0.10,\qquad \delta_{ch}^{DA}=0.08
  \]
- 若滚动 10 日 DA price bias \(>+20\$/MWh\)，则提高为：
  \[
  \delta_{dis}^{DA}=0.15
  \]

---

#### [R3] 日前 POI 软商业上限参数

- \(m_t^{POI}\)：DA POI 正向注入商业缓冲裕度，单位 MW
- \(\pi^{POI}\)：DA POI slack 罚金，单位 \$/MWh

其中：
\[
m_t^{POI}=poi\_margin\_base+poi\_margin_\lambda\cdot \max(0,\text{Bias}^{DA}_\lambda)
\]
报告推荐标定为：

- \(poi\_margin\_base=2\) MW
- \(poi\_margin_\lambda=0.05\) MW / (\$/MWh bias)

若近期 DA price bias 在 \(+35\sim+57\$/MWh\)，则：
\[
m_t^{POI}\approx 3.75\sim 4.85\ \text{MW}
\]

并取：
\[
\pi^{POI}=200\ \$/MWh
\]

---

#### [R6] 日前光伏保守修正参数

- \(b_{DA}^{PV}\)：DA 光伏预测偏差修正项
- \(m_{DA}^{PV}\)：DA 光伏保守裕度比例

报告推荐：
\[
b_{DA}^{PV}=0.04,\qquad m_{DA}^{PV}=0.10
\]

由此定义内部优化采用的保守光伏可用系数：
\[
f_{t,adj}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-b_{DA}^{PV})(1-m_{DA}^{PV})
\]

相应地，DA 内部光伏可用功率改为：
\[
P_t^{PV,total,DA}=f_{t,adj}^{PV,DA}\cdot \overline P^{PV}
\]

---

## 1.3 优化变量

### 1.3.1 原有变量保持不变

以下 Stage 1 决策变量**保持不变**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

---

### 1.3.2 新增变量

#### [R1] 绝对净注入与波动辅助变量

为表达 \(\sum_t |P_t^{net,DA}|\) 与 \(\sum_t |P_t^{net,DA}-P_{t-1}^{net,DA}|\)，引入：

- \(z_t^{net,DA}\ge 0\)：净注入绝对值辅助变量，满足
  \[
  z_t^{net,DA}\ge P_t^{net,DA},\qquad z_t^{net,DA}\ge -P_t^{net,DA}
  \]
- \(z_t^{swing,DA}\ge 0\)：净注入波动绝对值辅助变量，满足
  \[
  z_t^{swing,DA}\ge P_t^{net,DA}-P_{t-1}^{net,DA},\qquad
  z_t^{swing,DA}\ge -(P_t^{net,DA}-P_{t-1}^{net,DA})
  \]
  对 \(t=1\)，采用与给定基线 \(P_0^{net,DA}\) 的差值，通常取
  \[
  P_0^{net,DA}=0
  \]
  若运营上另有日前起始基线定义，也可作为已知参数输入。

---

#### [R3] POI 软上限 slack 变量

- \(s_t^{POI,DA}\ge 0\)：DA POI 商业上限 slack，单位 MW

---

## 1.4 中间变量

原定义：
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

**保持不变**

但光伏总可用出力改为 [R6]：

\[
P_t^{PV,total,DA}=f_{t,adj}^{PV,DA}\cdot \overline P^{PV}
\]

而不是原先的
\[
\hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

---

## 2. Stage 1 约束条件

---

## 2.1 光伏功率平衡约束

### [R6] C1-DA 修正：日前光伏功率平衡

**原逻辑**：使用原始点预测 \(\hat f_t^{PV,DA}\)

**修改后**：使用偏差修正并加保守裕度后的内部可用功率

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
f_{t,adj}^{PV,DA}\cdot \overline P^{PV},
\quad \forall t\in\mathcal T^{DA}
\]

其中
\[
f_{t,adj}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-b_{DA}^{PV})(1-m_{DA}^{PV})
\]

**变化原因与预期效果**：  
来源 **[R6]**。报告指出 DA PV forecast 存在正偏差与 heavy tail，直接用原始点预测会高估可用 PV 与充电/出口余地。改为保守光伏包络后，可减少 C4_DA 与相关充电约束的错误绑定。

---

### C2-DA. PJM 光伏 must-offer 规则

该部分**结构保持不变**，仍写为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha\cdot \hat f_t^{PV,DA}\cdot \overline P^{PV},\quad \forall t
\]

但这里需要说明边界解释：

- **外部合规口径保持不变**
- **内部调度可用光伏量按 [R6] 保守修正**

这是因为报告已明确提示：若 must-offer 合规要求必须使用原始 forecast，则保守修正应仅用于**内部 scheduling logic**。因此 refined strategy 对该条款采取：

- **合规下限表达保持不变**
- 内部物理可用量采用 \(f_{t,adj}^{PV,DA}\)

> 若实际业务中确认 must-offer 也允许使用修正后的内部 forecast，则可进一步统一；但该变更**未被报告明确建议**，因此这里不擅自修改。

---

## 2.2 储能功率约束

### [R2] C3-DA 修正：日前放电功率上限

**原约束**：
\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis}
\]

**修改后**：
\[
P_t^{dis,DA}\le u_t^{DA}(1-\delta_{dis}^{DA})\overline P^{dis}
= u_t^{DA}\overline P_{eff}^{dis,DA},
\quad \forall t
\]

**变化原因与预期效果**：  
来源 **[R2]**。由于 DA price optimism 会把模型推到满功率放电边界，造成错误 active set，故在 DA 预留固定物理缓冲，抑制过激放电承诺。

---

### [R2][R6] C4-DA 修正：日前充电功率上限（含光伏直充）

**原约束**：
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch}
\]

**修改后**：
\[
P_t^{ch,DA}+P_t^{PV2B,DA}
\le
(1-u_t^{DA})(1-\delta_{ch}^{DA})\overline P^{ch}
=
(1-u_t^{DA})\overline P_{eff}^{ch,DA},
\quad \forall t
\]

**变化原因与预期效果**：  
来源 **[R2]**。报告显示 C4_DA_ch_limit 高敏感且与 PV optimistic bias 相关，因此对 DA 充电上限也降额。  
同时 [R6] 会进一步通过降低内部 PV 可用量，减少“看起来能充、实际上缺 PV”的错误充电安排。两者相互补充。

---

## 2.3 储能 SOC 约束

### C5-DA, C6-DA, C7-DA

以下约束**保持不变**：

\[
SOC_t^{DA}=SOC_{t-1}^{DA}
+
\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}
\Delta t^{DA},\quad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

---

## 2.4 并网点（POI）约束

### [R3] C8-DA 修正：日前 POI 正向注入限制改为软商业上限

**原约束**：
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI}
\]

**修改后**：
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\le
\overline P^{POI}-m_t^{POI}+s_t^{POI,DA},
\quad \forall t
\]

\[
s_t^{POI,DA}\ge 0,\quad \forall t
\]

其中 \(m_t^{POI}\) 为与 DA 正价格偏差相关的出口缓冲裕度。

**变化原因与预期效果**：  
来源 **[R3]**。原先硬性打到 POI 顶格会导致极端对偶值和“卡硬角点”的脆弱解。修改后：

- 先留出 \(m_t^{POI}\) 的商业安全边际
- 如确有必要可通过 \(s_t^{POI,DA}\) 少量突破“商业软上限”
- 但突破会在目标函数中被高罚金 \(\pi^{POI}\) 惩罚

这不是放松物理 interconnection limit 的许可，而是内部商业投标层面的稳健化处理。

---

### C9-DA. 日前 POI 反向取电限制

**保持不变**：

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\quad \forall t
\]

---

## 2.5 新增辅助约束

### [R1] DA 净注入绝对值线性化

\[
z_t^{net,DA}\ge P_t^{net,DA},\quad \forall t
\]
\[
z_t^{net,DA}\ge -P_t^{net,DA},\quad \forall t
\]

---

### [R1] DA 净注入波动绝对值线性化

对 \(t=1\)：
\[
z_1^{swing,DA}\ge P_1^{net,DA}-P_0^{net,DA}
\]
\[
z_1^{swing,DA}\ge -(P_1^{net,DA}-P_0^{net,DA})
\]

对 \(t=2,\dots,24\)：
\[
z_t^{swing,DA}\ge P_t^{net,DA}-P_{t-1}^{net,DA}
\]
\[
z_t^{swing,DA}\ge -(P_t^{net,DA}-P_{t-1}^{net,DA})
\]

---

## 2.6 非负约束

原有非负约束**保持不变**，并新增：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA}\ge 0,\quad \forall t
\]

\[
z_t^{net,DA}\ge 0,\quad z_t^{swing,DA}\ge 0,\quad s_t^{POI,DA}\ge 0,\quad \forall t
\]

---

## 3. Stage 1 目标函数

---

## 3.1 原目标函数

原始 DA 目标为：

\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_t^{DA}P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\right]
\]

该逻辑**不再直接使用**，原因来自 **[R1]**：报告明确认定 \(\lambda^{DA}\) forecast 为 **INVALID**，因此不能继续让原始价格预测作为 DA commitment 的唯一边际驱动。

---

## 3.2 [R1][R3] 修改后 DA 目标函数

 refined DA 目标定义为：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\Big[
\bar\lambda_t^{DA} P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\rho_{net} z_t^{net,DA}\Delta t^{DA}
-\rho_{swing} z_t^{swing,DA}\Delta t^{DA}
-\pi^{POI} s_t^{POI,DA}\Delta t^{DA}
\Big]
\]

其中：

- \(\bar\lambda_t^{DA}\) 是稳健化后的价格系数，而非原始 \(\hat\lambda_t^{DA}\)
- 当 \(da\_mode=\text{fallback}\)（当前默认）时：
  \[
  \bar\lambda_t^{DA}=0,\quad \forall t
  \]
  因而目标退化为：
  \[
  \max Z^{DA}_{fallback}
  =
  \sum_{t=1}^{24}
  \Big[
  -c^{curt}P_t^{curt,DA}
  -\rho_{net} z_t^{net,DA}
  -\rho_{swing} z_t^{swing,DA}
  -\pi^{POI} s_t^{POI,DA}
  \Big]\Delta t^{DA}
  \]

这对应**规则型保守 DA 投标**：  
- 优先提交保守 PV
- 抑制自由电池套利
- 仅在其他约束与 must-offer 驱动下形成必要净注入
- 避免大幅净注入与时序跳变

---

## 3.3 Stage 1 输出

输出定义**保持不变**：

\[
\boxed{
\widetilde P_t^{DA}:=P_t^{net,DA*}
=
P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},
\quad \forall t
}
\]

但由于 [R1][R2][R3][R6] 的共同作用，\(\widetilde P_t^{DA}\) 将较原模型更保守、更平滑、更少贴边。

---

# 三、Refined Stage 2：实时市场调度模型

---

## 1. Stage 2 符号定义

## 1.1 集合与下标

**保持不变**

\[
\mathcal T^{RT}=\{1,2,\dots,48\},\quad
\tau\in\mathcal T^{RT},\quad
t(\tau)=\lceil \tau/2\rceil
\]

---

## 1.2 已知参数

### 1.2.1 原有参数中保持不变者

以下参数**保持不变**：

- 来自 Stage 1 的：
  \[
  \widetilde P_t^{DA}
  \]
- 储能物理参数：
  \[
  \overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis},\ c^{deg}
  \]
- 光伏装机与弃光成本：
  \[
  \overline P^{PV},\ c^{curt}
  \]
- POI 参数：
  \[
  \overline P^{POI},\ \overline P^{POI,imp}
  \]
- RT 点预测输入：
  \[
  \hat\lambda_\tau^{RT},\ \hat f_\tau^{PV,RT}
  \]
- 时间参数：
  \[
  \Delta t^{RT}=0.5
  \]

---

### 1.2.2 修改与新增参数

#### [R4] RT 爬坡重标定参数

- \(\gamma_{dis}^{ramp}>1\)：RT 放电爬坡放大系数
- \(\gamma_{ch}^{ramp}>1\)：RT 充电爬坡放大系数

定义有效爬坡上限：
\[
\Delta P_{eff}^{dis,ramp}=\gamma_{dis}^{ramp}\Delta P^{ramp}
\]
\[
\Delta P_{eff}^{ch,ramp}=\gamma_{ch}^{ramp}\Delta P^{ramp}
\]

推荐值：
\[
\gamma_{dis}^{ramp}=1.15,\qquad \gamma_{ch}^{ramp}=1.10
\]

---

#### [R5] RT 偏差风险与备用价值参数

- \(\pi^{-}\)：RT 对“低于 DA 承诺”的短缺偏差罚金，单位 \$/MWh
- \(\pi^{+}\)：RT 对“高于 DA 承诺”的超发偏差罚金，单位 \$/MWh
- \(\kappa\)：RT 上行备用裕度价值系数，单位 \$/MWh

推荐值：
\[
\pi^{-}=80\ \$/MWh,\qquad
\pi^{+}=20\ \$/MWh,\qquad
\kappa=5\ \$/MWh
\]

并满足：
\[
\pi^{-}>\pi^{+}
\]

即短缺比超发惩罚更重。

---

#### [R6] RT 光伏保守修正参数

- \(b_{RT}^{PV}\)：RT 光伏预测偏差修正项
- \(m_{RT}^{PV}\)：RT 光伏保守裕度比例

报告推荐：
\[
b_{RT}^{PV}=0.01,\qquad m_{RT}^{PV}=0.15
\]

于是 RT 内部采用：
\[
f_{\tau,adj}^{PV,RT}=\max(0,\hat f_\tau^{PV,RT}-b_{RT}^{PV})(1-m_{RT}^{PV})
\]

并定义：
\[
P_\tau^{PV,total,RT}=f_{\tau,adj}^{PV,RT}\cdot \overline P^{PV}
\]

---

## 1.3 优化变量

### 1.3.1 原有变量保持不变

以下变量**保持不变**：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT}
\]

---

### 1.3.2 新增变量

#### [R5] 偏差分解变量

- \(d_\tau^{+}\ge 0\)：相对 DA 承诺的正偏差（超发）量
- \(d_\tau^{-}\ge 0\)：相对 DA 承诺的负偏差（短缺）量

定义方式为：
\[
d_\tau^{+}\ge P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
\]
\[
d_\tau^{-}\ge \widetilde P_{t(\tau)}^{DA}-P_\tau^{net,RT}
\]

在目标最优时，它们将分别表示：
\[
d_\tau^{+}=\max\{P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA},0\}
\]
\[
d_\tau^{-}=\max\{\widetilde P_{t(\tau)}^{DA}-P_\tau^{net,RT},0\}
\]

---

#### [R5] 上行备用裕度变量

- \(r_\tau^{up}\ge 0\)：RT 上行备用裕度，表示在当前时段仍可额外提高净注入的能力中的一部分近似量

按建议，主要用放电功率余度表示：
\[
r_\tau^{up}\le \overline P^{dis}-P_\tau^{dis,RT}
\]

由于该变量在目标中有正收益，最优时会尽量取大，因此它代表“保留不完全打满放电上限”的价值。

---

## 1.4 中间变量

原定义：
\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

**保持不变**

原偏差量定义：
\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
\]

**保持不变**

但光伏总可用出力改为 [R6]：

\[
P_\tau^{PV,total,RT}=f_{\tau,adj}^{PV,RT}\cdot \overline P^{PV}
\]

---

## 2. Stage 2 约束条件

---

## 2.1 光伏功率平衡约束

### [R6] C1-RT 修正：实时光伏功率平衡

**原约束**：
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\overline P^{PV}
\]

**修改后**：
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
f_{\tau,adj}^{PV,RT}\overline P^{PV},
\quad \forall \tau
\]

其中
\[
f_{\tau,adj}^{PV,RT}=\max(0,\hat f_\tau^{PV,RT}-b_{RT}^{PV})(1-m_{RT}^{PV})
\]

**变化原因与预期效果**：  
来源 **[R6]**。RT PV 预测虽优于 DA，但仍被评为 UNRELIABLE，报告明确建议加 15% safety margin。此修改降低虚假 PV 头寸，减少实际短缺风险。

---

## 2.2 储能功率约束

### C2-RT, C3-RT

储能实时充放电功率上限的基本形式**保持不变**：

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis},\quad \forall \tau
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau
\]

> 说明：报告并未建议对 RT 功率上限做降额，因此这里不修改。

---

### [R4] C4-RT 修正：实时放电爬坡约束

**原约束**：
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp}
\]

**修改后**：
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|
\le
\gamma_{dis}^{ramp}\Delta P^{ramp}
=
\Delta P_{eff}^{dis,ramp},
\quad \forall \tau\ge 2
\]

---

### [R4] C5-RT 修正：实时充电爬坡约束

**原约束**：
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp}
\]

**修改后**：
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|
\le
\gamma_{ch}^{ramp}\Delta P^{ramp}
=
\Delta P_{eff}^{ch,ramp},
\quad \forall \tau\ge 2
\]

**变化原因与预期效果**：  
来源 **[R4]**。报告指出 RT ramp-up 约束大量表现为“forecast-only extra binding”，说明当前参数化过紧。适度上调有效爬坡，可减少不必要的预测侧饱和，提升 RT 调整柔性。  
但前提是：**物理设备确有此能力**。若当前 \(\Delta P^{ramp}\) 已是硬件极限，则不能实施。

---

## 2.3 储能 SOC 约束

### C6-RT, C7-RT, C8-RT

以下约束**保持不变**：

\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}
+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}
\Delta t^{RT},\quad \forall \tau
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\quad \forall \tau
\]

\[
SOC_0^{RT}=SOC_{init}
\]

---

## 2.4 并网点（POI）约束

### C9-RT, C10-RT

这两条**保持不变**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\quad \forall \tau
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\quad \forall \tau
\]

> 说明：报告对 RT 侧的建议是通过 [R5] 增加系统级风险惩罚和备用机制，而不是直接修改 RT POI 物理约束形式，因此这里保持不变。

---

## 2.5 [R5] 新增偏差分解与备用约束

### 偏差分解约束

\[
d_\tau^{+}\ge P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA},\quad \forall \tau
\]

\[
d_\tau^{-}\ge \widetilde P_{t(\tau)}^{DA}-P_\tau^{net,RT},\quad \forall \tau
\]

\[
d_\tau^{+}\ge 0,\qquad d_\tau^{-}\ge 0,\quad \forall \tau
\]

---

### 上行备用裕度约束

\[
r_\tau^{up}\le \overline P^{dis}-P_\tau^{dis,RT},\quad \forall \tau
\]

\[
r_\tau^{up}\ge 0,\quad \forall \tau
\]

**变化原因与预期效果**：  
来源 **[R5]**。原 RT 模型只有“偏差结算收益”，却没有显式区分“短缺风险”和“保留覆盖 DA commitment 的能力”的价值。增加这些变量后，RT 优化会在追逐偏差收益之外，主动考虑：

- 少做可能导致 shortfall 的决策
- 少把放电能力全部提前耗尽
- 为后续时段保留一定向上出力余地

---

## 2.6 非负约束

原有功率变量非负约束**保持不变**，并新增：

\[
d_\tau^{+},\ d_\tau^{-},\ r_\tau^{up}\ge 0,\quad \forall \tau
\]

---

## 3. Stage 2 目标函数

---

## 3.1 原目标函数

原 RT 目标为：

\[
\max Z^{RT}
=
\sum_{\tau=1}^{48}
\left[
\hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

该形式在 refined strategy 中**不删除**，但要在其基础上加入 [R5] 的风险与备用项。

---

## 3.2 [R5] 修改后 RT 目标函数

 refined RT 目标定义为：

\[
\max Z^{RT}_{ref}
=
\sum_{\tau=1}^{48}
\Bigg[
\hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
-\pi^- d_\tau^- \Delta t^{RT}
-\pi^+ d_\tau^+ \Delta t^{RT}
+\kappa r_\tau^{up}\Delta t^{RT}
\Bigg]
\]

其中：

- \(-\pi^- d_\tau^-\) 惩罚 shortfall
- \(-\pi^+ d_\tau^+\) 也对 surplus 给出较轻惩罚，避免模型无节制追逐高估的 RT 超发收益
- \(+\kappa r_\tau^{up}\) 奖励保留上行备用余度

并满足
\[
\pi^- > \pi^+
\]
以体现“低于 DA commitment 的偏差风险远大于高于 DA commitment 的偏差风险”。

**变化原因与预期效果**：  
来源 **[R5]**。这不是对某条物理约束的简单调参，而是补上原模型缺失的系统级机制：  
原模型只会在预测 RT 价格下追求期望偏差收益；新模型则同时考虑：

- 偏离 DA 承诺的风险成本
- 保持覆盖 DA 承诺的能力价值

从而减少 C2_RT_dis_limit 与 C9_RT_POI_export 的 actual-only hidden bottleneck。

---

# 四、求解流程（refined）

---

## Step 1：日前优化（Stage 1）

输入：

- DA 点预测价格 \(\hat\lambda_t^{DA}\)
- DA 点预测光伏 \(\hat f_t^{PV,DA}\)
- 电池初始 SOC
- 参数 \(\delta_{dis}^{DA}, \delta_{ch}^{DA}\)
- 参数 \(b_{DA}^{PV}, m_{DA}^{PV}\)
- 参数 \(m_t^{POI}, \pi^{POI}\)
- 参数 \(\rho_{net}, \rho_{swing}\)
- 模式参数 \(da\_mode\)

内部处理：

1. 根据 [R6] 计算保守光伏系数
   \[
   f_{t,adj}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-b_{DA}^{PV})(1-m_{DA}^{PV})
   \]
2. 根据 [R1] 计算稳健 DA 价格系数 \(\bar\lambda_t^{DA}\)
   - 若 \(da\_mode=\text{robust}\)，则对 \(\hat\lambda_t^{DA}\) cap/shrink
   - 若 \(da\_mode=\text{fallback}\)，则
     \[
     \bar\lambda_t^{DA}=0
     \]
3. 根据 [R2] 计算有效 DA 功率上限
   \[
   \overline P_{eff}^{dis,DA}=(1-\delta_{dis}^{DA})\overline P^{dis},\qquad
   \overline P_{eff}^{ch,DA}=(1-\delta_{ch}^{DA})\overline P^{ch}
   \]

求解：

\[
\max Z_{ref}^{DA}
\]
s.t. refined C1-DA ~ 非负约束

输出：

\[
\widetilde P_t^{DA}=P_t^{net,DA*}
\]

---

## Step 2：实时优化（Stage 2）

输入：

- Stage 1 输出 \(\widetilde P_t^{DA}\)
- RT 点预测价格 \(\hat\lambda_\tau^{RT}\)
- RT 点预测光伏 \(\hat f_\tau^{PV,RT}\)
- 电池初始 SOC
- 参数 \(\gamma_{dis}^{ramp}, \gamma_{ch}^{ramp}\)
- 参数 \(\pi^-, \pi^+, \kappa\)
- 参数 \(b_{RT}^{PV}, m_{RT}^{PV}\)

内部处理：

1. 根据 [R6] 计算 RT 保守光伏系数
   \[
   f_{\tau,adj}^{PV,RT}=\max(0,\hat f_\tau^{PV,RT}-b_{RT}^{PV})(1-m_{RT}^{PV})
   \]
2. 根据 [R4] 计算有效 RT 爬坡限值
   \[
   \Delta P_{eff}^{dis,ramp}=\gamma_{dis}^{ramp}\Delta P^{ramp},\qquad
   \Delta P_{eff}^{ch,ramp}=\gamma_{ch}^{ramp}\Delta P^{ramp}
   \]

求解：

\[
\max Z_{ref}^{RT}
\]
s.t. refined C1-RT ~ 非负约束

输出：

\[
P_\tau^{dis,RT*},\ P_\tau^{ch,RT*},\ P_\tau^{PV,RT*},\ P_\tau^{PV2B,RT*},\ P_\tau^{curt,RT*},\ SOC_\tau^{RT*}
\]

---

# 五、事后总收益核算

事后总收益核算框架**保持不变**，即总收益仍由：

1. 日前财务承诺结算
2. 实时偏差结算
3. 储能退化成本
4. 弃光成本
5. 新增内部稳健项对应的内部机会成本/风险成本评估

组成。

需要特别说明：

- [R1] 中若 \(da\_mode=\text{fallback}\) 使 \(\bar\lambda_t^{DA}=0\)，这只是**Stage 1 内部求解的稳健化目标设计**
- PJM 实际事后结算仍按市场规则进行，不因内部目标设计而改变
- 同理，[R3] 的 \(s_t^{POI,DA}\) 是**内部商业上限 slack**，其高罚金是内部风控成本，不代表允许违反外部物理并网限制

---

# 六、逐项对比：原策略 vs refined strategy

---

## [R1] DA 目标函数

### 修改前
\[
\max \sum_t \hat\lambda_t^{DA}P_t^{net,DA}\Delta t^{DA}-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\]

### 修改后
\[
\max \sum_t
\left[
\bar\lambda_t^{DA}P_t^{net,DA}
-c^{curt}P_t^{curt,DA}
-\rho_{net}z_t^{net,DA}
-\rho_{swing}z_t^{swing,DA}
-\pi^{POI}s_t^{POI,DA}
\right]\Delta t^{DA}
\]

### 变化逻辑
- **为什么改**：原始 DA 价格预测被报告认定为 INVALID，不能继续直接驱动套利
- **改了什么**：原始 \(\hat\lambda_t^{DA}\) 不再作为唯一边际驱动；加入净头寸与波动惩罚；在 fallback 模式下直接去除 DA 套利项
- **预期效果**：降低 C3_DA/C4_DA/C8_DA 的错误贴边与脆弱承诺

---

## [R2] DA 电池功率上限

### 修改前
\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis}
\]
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch}
\]

### 修改后
\[
P_t^{dis,DA}\le u_t^{DA}(1-\delta_{dis}^{DA})\overline P^{dis}
\]
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})(1-\delta_{ch}^{DA})\overline P^{ch}
\]

### 变化逻辑
- **为什么改**：DA 阶段对满功率充放电过于激进
- **改了什么**：给 DA 留出固定物理 buffer，且放电、充电可非对称降额
- **预期效果**：减少 DA 电池边界误激活，改善 SOC 路径稳健性

---

## [R3] DA POI 正向上限

### 修改前
\[
P_t^{net,DA}\le \overline P^{POI}
\]

### 修改后
\[
P_t^{net,DA}\le \overline P^{POI}-m_t^{POI}+s_t^{POI,DA}
\]
\[
s_t^{POI,DA}\ge 0
\]
并在目标中加
\[
-\pi^{POI}\sum_t s_t^{POI,DA}\Delta t^{DA}
\]

### 变化逻辑
- **为什么改**：硬 POI cap 是脆弱角点，导致极端 dual swings
- **改了什么**：变成“先留商业缓冲、必要时可高成本穿越软上限”
- **预期效果**：减少错误时段顶格出口，缓和 DA-to-RT 传导的脆弱性

---

## [R4] RT 爬坡约束

### 修改前
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp}
\]
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp}
\]

### 修改后
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \gamma_{dis}^{ramp}\Delta P^{ramp}
\]
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \gamma_{ch}^{ramp}\Delta P^{ramp}
\]

### 变化逻辑
- **为什么改**：当前 RT 预测轨迹里过多 forecast-only ramp saturation
- **改了什么**：在不改变结构的前提下温和放宽 RT 有效爬坡能力
- **预期效果**：减少 RT 因参数过紧导致的无效饱和

---

## [R5] RT 风险控制

### 修改前
RT 目标只看偏差结算收益、退化成本、弃光成本

### 修改后
新增：
- \(d_\tau^+\)、\(d_\tau^-\) 偏差分解
- \(r_\tau^{up}\) 上行备用裕度
- 目标中加入
  \[
  -\pi^- d_\tau^- -\pi^+ d_\tau^+ + \kappa r_\tau^{up}
  \]

### 变化逻辑
- **为什么改**：原模型缺少“短缺比超发更危险”的显式惩罚，也不奖励保留覆盖 DA commitment 的能力
- **改了什么**：把 shortfall risk 和 reserve value 显式写进 RT 优化
- **预期效果**：减少 actual-only hidden bottleneck，降低 RT 尾部亏损

---

## [R6] PV 输入处理

### 修改前
\[
P_t^{PV,total,DA}=\hat f_t^{PV,DA}\overline P^{PV}
\]
\[
P_\tau^{PV,total,RT}=\hat f_\tau^{PV,RT}\overline P^{PV}
\]

### 修改后
\[
P_t^{PV,total,DA}= \max(0,\hat f_t^{PV,DA}-b_{DA}^{PV})(1-m_{DA}^{PV})\overline P^{PV}
\]
\[
P_\tau^{PV,total,RT}= \max(0,\hat f_\tau^{PV,RT}-b_{RT}^{PV})(1-m_{RT}^{PV})\overline P^{PV}
\]

### 变化逻辑
- **为什么改**：PV 预测存在系统性正偏差
- **改了什么**：先做 bias correction，再乘 safety margin
- **预期效果**：减少对 PV 可用量与充电/出口空间的高估

---

# 七、完整 refined strategy 的数学汇总

---

## Stage 1：DA refined model

### 目标函数
\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\Big[
\bar\lambda_t^{DA} P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\rho_{net} z_t^{net,DA}\Delta t^{DA}
-\rho_{swing} z_t^{swing,DA}\Delta t^{DA}
-\pi^{POI}s_t^{POI,DA}\Delta t^{DA}
\Big]
\]

### 约束
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
f_{t,adj}^{PV,DA}\overline P^{PV}
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \hat f_t^{PV,DA}\overline P^{PV}
\]

\[
P_t^{dis,DA}\le u_t^{DA}(1-\delta_{dis}^{DA})\overline P^{dis}
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})(1-\delta_{ch}^{DA})\overline P^{ch}
\]

\[
SOC_t^{DA}=SOC_{t-1}^{DA}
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
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\le \overline P^{POI}-m_t^{POI}+s_t^{POI,DA}
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp}
\]

\[
z_t^{net,DA}\ge P_t^{net,DA},\qquad z_t^{net,DA}\ge -P_t^{net,DA}
\]

\[
z_1^{swing,DA}\ge P_1^{net,DA}-P_0^{net,DA},\qquad
z_1^{swing,DA}\ge -(P_1^{net,DA}-P_0^{net,DA})
\]

\[
z_t^{swing,DA}\ge P_t^{net,DA}-P_{t-1}^{net,DA},\quad t\ge 2
\]

\[
z_t^{swing,DA}\ge -(P_t^{net,DA}-P_{t-1}^{net,DA}),\quad t\ge 2
\]

\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA},z_t^{net,DA},z_t^{swing,DA},s_t^{POI,DA}\ge 0
\]

\[
u_t^{DA}\in\{0,1\}
\]

并且：
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

\[
f_{t,adj}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-b_{DA}^{PV})(1-m_{DA}^{PV})
\]

---

## Stage 2：RT refined model

### 目标函数
\[
\max Z^{RT}_{ref}
=
\sum_{\tau=1}^{48}
\Bigg[
\hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
-\pi^- d_\tau^- \Delta t^{RT}
-\pi^+ d_\tau^+ \Delta t^{RT}
+\kappa r_\tau^{up}\Delta t^{RT}
\Bigg]
\]

### 约束
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
f_{\tau,adj}^{PV,RT}\overline P^{PV}
\]

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis}
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch}
\]

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|
\le \gamma_{dis}^{ramp}\Delta P^{ramp},\quad \tau\ge 2
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|
\le \gamma_{ch}^{ramp}\Delta P^{ramp},\quad \tau\ge 2
\]

\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT}
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max}
\]

\[
SOC_0^{RT}=SOC_{init}
\]

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI}
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp}
\]

\[
d_\tau^+\ge P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
\]

\[
d_\tau^-\ge \widetilde P_{t(\tau)}^{DA}-P_\tau^{net,RT}
\]

\[
r_\tau^{up}\le \overline P^{dis}-P_\tau^{dis,RT}
\]

\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT},d_\tau^+,d_\tau^-,r_\tau^{up}\ge 0
\]

\[
u_\tau^{RT}\in\{0,1\}
\]

并且：
\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

\[
f_{\tau,adj}^{PV,RT}=\max(0,\hat f_\tau^{PV,RT}-b_{RT}^{PV})(1-m_{RT}^{PV})
\]

---

# 八、最终执行逻辑总结

** refined strategy 的执行逻辑如下：**

1. **日前阶段**不再相信原始 DA 价格点预测能够可靠支撑纯套利优化。  
   因此根据 **[R1]**，采用稳健/规则型 DA 目标；在当前 forecast usability = INVALID 条件下，默认进入 **fallback**，即：
   - 不让原始 \(\hat\lambda_t^{DA}\) 直接驱动电池套利
   - 通过 \(\rho_{net}\) 与 \(\rho_{swing}\) 抑制大净头寸和大跳变
   - 配合 **[R2]** 的 DA 功率降额和 **[R3]** 的 POI 软商业上限，形成保守、平滑、不贴边的 DA 承诺
   - 同时按 **[R6]** 对 PV 可用量做保守修正

2. **实时阶段**继续围绕固定的 \(\widetilde P_t^{DA}\) 调度，但不再只是追逐期望偏差收益。  
   根据 **[R5]**：
   - 显式区分超发与短缺偏差
   - 对短缺 \(d_\tau^-\) 给出更高罚金
   - 对保留上行放电余地 \(r_\tau^{up}\) 给出正价值  
   再结合 **[R4]** 适度放宽 RT 有效爬坡上限，以及 **[R6]** 的 RT PV 保守修正，使 RT 调度优先保护 DA commitment 的可兑现性，而不是过度投机 RT spread。

如果你需要，我下一步可以把以上 refined strategy 再整理成一个**“可直接放入方案文档/论文”的标准化章节版本**，例如按“符号表—目标函数—约束—算法流程”的正式排版格式重写。