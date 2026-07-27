以下给出**严格依据建议报告**、并遵循“**逐条可追溯、最小修改、保留两阶段框架**”的 refined strategy logic。  
我会按 **Stage 1（日前）** 和 **Stage 2（实时）** 分别说明：

- 哪些部分**保持不变（unchanged）**
- 哪些部分需要**修改**
- 每项修改对应的 **Recommendation ID**
- 修改的**原因—内容—预期效果**
- 给出完整可执行的数学决策逻辑

---

# 一、 refined strategy 总体原则

本次改进后，整体框架**保持不变（unchanged）**：

- 仍采用 **PJM 两阶段决策结构**
  - **Stage 1**：D-1 日 11:00 前，形成日前净注入承诺
  - **Stage 2**：运行日开始时，对全天实时调度一次性优化
- **Stage 1 输出**
  \[
  \widetilde{P}_t^{DA}
  \]
  仍作为 **Stage 2 的已知常数参数输入**
- 仍然是**基于预测输入的确定性优化模型**，但根据建议：
  - 对 **无效价格预测** 不再作为目标函数驱动项
  - 对 **PV 预测** 引入保守降额/鲁棒包络，而不是直接用原始点预测构造硬阈值

也就是说，本次不是删除两阶段模型，而是把它从“**价格投机型优化**”改成“**承诺稳健型优化**”。

---

# 二、Stage 1 refined strategy：日前市场稳健承诺优化

---

## 2.1 Stage 1 中保持不变的内容

以下内容 **unchanged**：

1. **集合与时间索引**
   \[
   \mathcal{T}^{DA}=\{1,\dots,24\},\quad t\in\mathcal{T}^{DA}
   \]

2. **储能基础物理参数**
   \[
   \overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\eta^{ch},\eta^{dis}
   \]

3. **POI 参数**
   \[
   \overline P^{POI},\ \overline P^{POI,imp}
   \]

4. **时段长度**
   \[
   \Delta t^{DA}=1\ \text{h}
   \]

5. **决策变量的大部分定义**
   \[
   P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
   \]
   保持原含义不变。

6. **储能功率约束、SOC 动态、POI 约束、非负约束**
   原 C3-DA 至 C10-DA 的物理结构原则上保留，除非与 PV 约束联动定义需改写。

---

## 2.2 Stage 1 新增参数与变量

### 2.2.1 新增参数

依据 **Rec 1** 与 **Rec 3**，新增以下参数：

1. **日前 PV 保守降额系数/裕度**  
   来源：**Rec 3**
   \[
   pv\_margin^{DA}\in[0,1]
   \]
   建议初值：
   \[
   pv\_margin^{DA}=0.05
   \]
   含义：对日前 PV 点预测进行保守下修。

2. **稳健 PV 可用系数**
   来源：**Rec 3**
   \[
   f_{t,rob}^{PV,DA} := \max\left(0,\hat f_t^{PV,DA}-pv\_margin^{DA}\right)
   \]

3. **稳健 PV 可用功率**
   来源：**Rec 3**
   \[
   P_t^{PV,rob,DA}:= f_{t,rob}^{PV,DA}\cdot \overline P^{PV}
   \]

4. **日前电池 throughput 惩罚系数**  
   来源：**Rec 1**
   \[
   c^{cycle,DA}\quad [\$/\text{MWh}]
   \]
   建议初值：3–8 \$/MWh。

5. **日前承诺风险惩罚系数**  
   来源：**Rec 1**
   \[
   c^{commit\_risk}\quad [\$/\text{MWh}]
   \]
   建议初值：50–150 \$/MWh。

6. **可选的承诺平滑惩罚系数**  
   来源：**Rec 1**（报告明确提到 optional commitment smoothness）
   \[
   c^{smooth,DA}\quad [\$/\text{MW}]
   \]
   若不启用，可取 0。

---

### 2.2.2 新增变量

依据 **Rec 1**，为了将日前目标从“价格套利”改为“承诺稳健性”，引入辅助变量：

1. **日前净注入承诺变量**  
   该变量本质上与原中间变量一致，但在 refined model 中作为显式决策表达更清晰：
   \[
   P_t^{net,DA}
   \]
   满足
   \[
   P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
   \]

2. **日前承诺脆弱性/风险代理变量**  
   来源：**Rec 1**
   \[
   R_t^{commit,DA}\ge 0
   \]
   用于刻画“日前净注入超过稳健 PV 能力时，对储能支撑的依赖程度”。

3. **可选承诺平滑辅助变量**  
   来源：**Rec 1**
   \[
   S_t^{DA}\ge 0,\quad t=2,\dots,24
   \]
   用于线性化相邻时段净注入变化绝对值。

---

## 2.3 Stage 1 修改后的目标函数

---

### 2.3.1 原目标函数

原模型中：

\[
\max Z^{DA}=\sum_{t=1}^{24}\left[\hat\lambda_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}-c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}\right]
\]

该目标由 **日前价格预测 \(\hat\lambda_t^{DA}\)** 驱动。

---

### 2.3.2 修改后目标函数

依据 **Rec 1**，**删除日前价格套利项**，改为“稳健承诺目标”：

\[
\max Z^{DA,ref}
=
-\sum_{t=1}^{24}
\left[
c^{curt}\,P_t^{curt,DA}\,\Delta t^{DA}
+
\frac{c^{cycle,DA}}{2}\left(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA}\right)\Delta t^{DA}
+
c^{commit\_risk}\,R_t^{commit,DA}\,\Delta t^{DA}
\right]
-\sum_{t=2}^{24} c^{smooth,DA} S_t^{DA}
\]

等价地，也可写成最小化形式：

\[
\min
\sum_{t=1}^{24}
\left[
c^{curt}\,P_t^{curt,DA}\,\Delta t^{DA}
+
\frac{c^{cycle,DA}}{2}\left(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA}\right)\Delta t^{DA}
+
c^{commit\_risk}\,R_t^{commit,DA}\,\Delta t^{DA}
\right]
+\sum_{t=2}^{24} c^{smooth,DA} S_t^{DA}
\]

---

### 2.3.3 修改说明

#### 变更 1：移除 \(\hat\lambda_t^{DA}\cdot P_t^{net,DA}\)
- **来源**：**Rec 1**
- **原因**：\(\lambda_{DA}\) 被认定为 `INVALID`，继续用其驱动充放电与承诺时序会把 forecast noise 当作真实 spread。
- **修改内容**：日前目标中不再出现 \(\hat\lambda_t^{DA}\)。
- **预期效果**：Stage 1 不再基于错误价格排序进行套利，而转为形成可交付、低后悔的承诺。

#### 变更 2：加入日前 throughput 惩罚
- **来源**：**Rec 1**
- **原因**：报告建议“use a commitment robustness objective based on ... battery throughput penalty”。
- **修改内容**：
  \[
  \frac{c^{cycle,DA}}{2}(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA})
  \]
- **预期效果**：减少为了构造日前承诺而发生的无必要电池循环。

#### 变更 3：加入承诺脆弱性惩罚
- **来源**：**Rec 1**
- **原因**：报告建议“penalizes fragile commitments”。
- **修改内容**：用 \(R_t^{commit,DA}\) 表示超出稳健 PV 包络、需要依赖电池支撑的承诺部分。
- **预期效果**：降低日前承诺对电池救场和实时偏差的依赖。

#### 变更 4：加入可选平滑项
- **来源**：**Rec 1**
- **原因**：报告明确提到 “optional commitment smoothness penalty”。
- **修改内容**：对相邻时段承诺变化加惩罚。
- **预期效果**：减少日前承诺剧烈跳变，提高后续可执行性。
- 若业务上暂不启用，该项可保留但设置
  \[
  c^{smooth,DA}=0
  \]
  则模型仍完整。

---

## 2.4 Stage 1 修改后的约束组

---

### 2.4.1 光伏约束：由原始点预测硬等式/硬下限改为稳健包络

#### 原约束 C1-DA
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

#### 原约束 C2-DA
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha \hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

---

### 修改后：C1-DA-ref 与 C2-DA-ref

#### **C1-DA-ref. 日前稳健 PV 可用上界**
来源：**Rec 3**

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
\le
P_t^{PV,rob,DA}
=
f_{t,rob}^{PV,DA}\cdot \overline P^{PV},
\quad \forall t\in\mathcal T^{DA}
\]

其中
\[
f_{t,rob}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-pv\_margin^{DA})
\]

#### **C2-DA-ref. 删除原 must-offer 下限，改为稳健财务承诺包络**
来源：**Rec 3**

原来的硬性下限
\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \hat f_t^{PV,DA}\overline P^{PV}
\]
**不再保留**，改为以下承诺风险定义约束：

\[
R_t^{commit,DA} \ge P_t^{net,DA} - P_t^{PV,rob,DA},\quad \forall t\in\mathcal T^{DA}
\]

\[
R_t^{commit,DA}\ge 0,\quad \forall t\in\mathcal T^{DA}
\]

---

### 修改说明

#### 变更 5：日前 PV 平衡从“原始预测等式”改为“稳健可用上界”
- **来源**：**Rec 3**
- **原因**：报告指出 \(f_{PV,DA}\) 有正偏差和 heavy-tail，不能再拿原始点预测当 hard threshold。
- **修改内容**：把
  \[
  =\hat f_t^{PV,DA}\overline P^{PV}
  \]
  改成
  \[
  \le (\hat f_t^{PV,DA}-pv\_margin^{DA})^+\overline P^{PV}
  \]
- **预期效果**：降低由 PV 高估导致的日前过度承诺。

#### 变更 6：删除原 must-offer 下限结构
- **来源**：**Rec 3**
- **原因**：建议报告明确要求“replace deterministic day-ahead PV must-offer formulation with robust/interval-based PV commitment constraints”；并明确指出问题不是 \(\alpha\) 调参，而是“deterministic lower-bound structure itself”。
- **修改内容**：原 C2-DA 下限逻辑不再使用；由“稳健 PV 包络 + 承诺风险惩罚”替代。
- **预期效果**：不再让不可靠 PV 点预测决定硬性承诺底线。

> 说明：这一步属于**显式删除原逻辑**，因为 Rec 3 已明确要求替换该结构，符合“只在建议明确要求时删除”。

---

### 2.4.2 日前净注入定义约束

**C3-DA-ref. 日前净注入定义**  
来源：**Rec 1**（为承诺风险目标显式建模）

\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA},
\quad \forall t\in\mathcal T^{DA}
\]

---

### 2.4.3 储能功率约束

以下约束 **unchanged**：

\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis},\quad \forall t
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch},\quad \forall t
\]

---

### 2.4.4 SOC 约束

以下约束 **unchanged**：

\[
SOC_t^{DA}=SOC_{t-1}^{DA}
+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA},
\quad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

---

### 2.4.5 POI 约束

以下约束 **unchanged**：

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI},\quad \forall t
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\quad \forall t
\]

---

### 2.4.6 平滑约束（可选但模型中完整定义）

来源：**Rec 1**

对 \(t=2,\dots,24\)：

\[
S_t^{DA}\ge P_t^{net,DA}-P_{t-1}^{net,DA}
\]

\[
S_t^{DA}\ge -(P_t^{net,DA}-P_{t-1}^{net,DA})
\]

\[
S_t^{DA}\ge 0
\]

若不希望启用平滑，只需设
\[
c^{smooth,DA}=0
\]
即可，约束保留不影响可执行性。

---

### 2.4.7 非负约束

保留并扩展为：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ R_t^{commit,DA}\ge 0,\quad \forall t
\]

以及

\[
S_t^{DA}\ge 0,\quad t=2,\dots,24
\]

---

## 2.5 Stage 1 输出

该部分 **unchanged**，但现在输出来自 refined objective/constraints 下的最优解：

\[
\boxed{
\widetilde P_t^{DA}:=P_t^{net,DA*},\quad \forall t\in\mathcal T^{DA}
}
\]

即：

\[
\widetilde P_t^{DA}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*}
\]

其经济含义由原先的“套利头寸”转变为“**稳健、可交付的日前承诺**”。

---

# 三、Stage 2 refined strategy：实时偏差控制优化

---

## 3.1 Stage 2 中保持不变的内容

以下内容 **unchanged**：

1. **时间集合与映射**
   \[
   \mathcal T^{RT}=\{1,\dots,48\},\quad t(\tau)=\lceil \tau/2\rceil
   \]

2. **Stage 1 输出作为实时已知常数**
   \[
   \widetilde P_t^{DA}
   \]

3. **储能、POI、时间参数**
   \[
   \overline P^{dis},\overline P^{ch},E_{max},SOC_{min},SOC_{max},SOC_{init},\eta^{ch},\eta^{dis},\Delta P^{ramp},\Delta t^{RT}
   \]

4. **大部分实时决策变量**
   \[
   P_\tau^{dis,RT}, P_\tau^{ch,RT}, SOC_\tau^{RT}, P_\tau^{PV,RT}, P_\tau^{PV2B,RT}, P_\tau^{curt,RT}, u_\tau^{RT}
   \]

5. **储能功率、爬坡、SOC、POI 约束的物理结构**
   除 PV 可用约束与目标相关偏差定义外，其余物理约束保持不变。

---

## 3.2 Stage 2 新增参数与变量

### 3.2.1 新增参数

#### 1. 实时偏差短缺惩罚系数
来源：**Rec 2**

\[
c^{dev\_short}\quad [\$/\text{MWh}]
\]

建议初值：60–100 \$/MWh。

#### 2. 实时偏差超发惩罚系数
来源：**Rec 2**

\[
c^{dev\_long}\quad [\$/\text{MWh}]
\]

建议初值：5–20 \$/MWh。

#### 3. 实时 PV 保守裕度
来源：**Rec 4**

\[
pv\_margin^{RT}=0.15
\]

#### 4. 实时保守 PV 可用功率
来源：**Rec 4**

\[
P_\tau^{PV,rob,RT}:=(1-pv\_margin^{RT})\hat f_\tau^{PV,RT}\overline P^{PV}
\]

即：

\[
P_\tau^{PV,rob,RT}=0.85\,\hat f_\tau^{PV,RT}\overline P^{PV}
\]

---

### 3.2.2 新增变量

#### 1. 实时净注入变量
为清晰起见显式定义：
\[
P_\tau^{net,RT}
\]

满足
\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

#### 2. 正偏差变量（超发）
来源：**Rec 2**
\[
\Delta P_{\tau}^{+,RT}\ge 0
\]

#### 3. 负偏差变量（短缺）
来源：**Rec 2**
\[
\Delta P_{\tau}^{-,RT}\ge 0
\]

并满足偏差分解：
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_{\tau}^{+,RT}-\Delta P_{\tau}^{-,RT}
\]

其中：
- \(\Delta P_{\tau}^{+,RT}\)：高于日前承诺的超发
- \(\Delta P_{\tau}^{-,RT}\)：低于日前承诺的短缺

---

## 3.3 Stage 2 修改后的目标函数

---

### 3.3.1 原目标函数

原模型：

\[
\max Z^{RT}
=
\sum_{\tau=1}^{48}\left[
\hat\lambda_\tau^{RT}\left(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}\right)\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

---

### 3.3.2 修改后目标函数

依据 **Rec 2**，删除实时价格偏差收益项，改为**非对称偏差控制目标**：

\[
\max Z^{RT,ref}
=
-\sum_{\tau=1}^{48}
\left[
c^{dev\_short}\,\Delta P_{\tau}^{-,RT}\,\Delta t^{RT}
+
c^{dev\_long}\,\Delta P_{\tau}^{+,RT}\,\Delta t^{RT}
+
\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
+
c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

等价最小化形式：

\[
\min
\sum_{\tau=1}^{48}
\left[
c^{dev\_short}\,\Delta P_{\tau}^{-,RT}\,\Delta t^{RT}
+
c^{dev\_long}\,\Delta P_{\tau}^{+,RT}\,\Delta t^{RT}
+
\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
+
c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

且取值上要求：

\[
c^{dev\_short}>c^{dev\_long}\ge 0
\]

以体现“**短缺比超发更危险**”的业务偏好。

---

### 3.3.3 修改说明

#### 变更 7：删除实时价格偏差收益项
- **来源**：**Rec 2**
- **原因**：\(\lambda_{RT}\) 被认定 `INVALID`，继续依赖它会把实时调度推向投机性偏差。
- **修改内容**：删除
  \[
  \hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
  \]
- **预期效果**：实时调度不再主动追逐预测价格，而以“守住承诺、少走偏差”为主。

#### 变更 8：引入非对称偏差惩罚
- **来源**：**Rec 2**
- **原因**：报告明确建议 “penalize under-delivery more heavily than over-delivery”。
- **修改内容**：
  \[
  c^{dev\_short}\Delta P_{\tau}^{-,RT}
  \quad \text{和}\quad
  c^{dev\_long}\Delta P_{\tau}^{+,RT}
  \]
  且
  \[
  c^{dev\_short}>c^{dev\_long}
  \]
- **预期效果**：调度优先避免负偏差（少发、补回风险），而不是去赌正偏差赚钱。

#### 变更 9：保留退化与弃光成本
- **来源**：**Rec 2**
- **原因**：报告要求“maintain degradation and curtailment penalties”。
- **修改内容**：该两项 **unchanged**。
- **预期效果**：防止为了贴近日前承诺而出现过度循环或无意义操作。

---

## 3.4 Stage 2 修改后的约束组

---

### 3.4.1 实时 PV 约束：增加 15% safety margin

#### 原约束 C1-RT
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\overline P^{PV}
\]

---

### 修改后：C1-RT-ref

来源：**Rec 4**

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
\le
(1-pv\_margin^{RT})\hat f_\tau^{PV,RT}\overline P^{PV},
\quad \forall \tau\in\mathcal T^{RT}
\]

其中固定取：

\[
pv\_margin^{RT}=0.15
\]

即：

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
\le
0.85\,\hat f_\tau^{PV,RT}\overline P^{PV}
\]

---

### 修改说明

#### 变更 10：实时 PV 可用约束由等式改为 15% 降额上界
- **来源**：**Rec 4**
- **原因**：报告明确给出 “add a 15% safety margin”。
- **修改内容**：将原始预测直接等式约束替换为保守上界。
- **预期效果**：减少在 RT PV 尾部短缺时对电池的被动补偿。

---

### 3.4.2 实时净注入定义与偏差分解

#### **C2-RT-ref. 实时净注入定义**
来源：**Rec 2**

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT},
\quad \forall \tau
\]

#### **C3-RT-ref. 偏差分解**
来源：**Rec 2**

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_{\tau}^{+,RT}-\Delta P_{\tau}^{-,RT},
\quad \forall \tau
\]

\[
\Delta P_{\tau}^{+,RT}\ge 0,\quad \Delta P_{\tau}^{-,RT}\ge 0,\quad \forall \tau
\]

这组约束将实际偏差拆成“超发”和“短缺”两个方向，用于非对称惩罚。

---

### 3.4.3 储能功率约束

以下约束 **unchanged**：

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis},\quad \forall \tau
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau
\]

---

### 3.4.4 爬坡约束

以下约束 **unchanged**：

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\quad \forall \tau\ge 2
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},\quad \forall \tau\ge 2
\]

---

### 3.4.5 SOC 约束

以下约束 **unchanged**：

\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}
+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},
\quad \forall \tau
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\quad \forall \tau
\]

\[
SOC_0^{RT}=SOC_{init}
\]

---

### 3.4.6 POI 约束

以下约束 **unchanged**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\quad \forall \tau
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\quad \forall \tau
\]

---

### 3.4.7 非负约束

扩展为：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT}\ge 0,\quad \forall \tau
\]

\[
\Delta P_{\tau}^{+,RT}\ge 0,\quad \Delta P_{\tau}^{-,RT}\ge 0,\quad \forall \tau
\]

---

# 四、refined 两阶段完整求解逻辑

---

## 4.1 Stage 1：日前稳健承诺优化

对每个 \(t\in\mathcal T^{DA}\)：

### 输入
- 储能参数、POI 参数、\(\overline P^{PV}\)
- 日前 PV 点预测 \(\hat f_t^{PV,DA}\)
- 保守裕度 \(pv\_margin^{DA}\)
- 成本参数 \(c^{curt}, c^{cycle,DA}, c^{commit\_risk}, c^{smooth,DA}\)

### 预处理
构造稳健 PV 包络：

\[
f_{t,rob}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-pv\_margin^{DA})
\]

\[
P_t^{PV,rob,DA}=f_{t,rob}^{PV,DA}\overline P^{PV}
\]

### 优化
求解：

\[
\min
\sum_{t=1}^{24}
\left[
c^{curt}P_t^{curt,DA}\Delta t^{DA}
+\frac{c^{cycle,DA}}{2}(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA})\Delta t^{DA}
+c^{commit\_risk}R_t^{commit,DA}\Delta t^{DA}
\right]
+\sum_{t=2}^{24}c^{smooth,DA}S_t^{DA}
\]

s.t.
- 稳健 PV 上界约束
- 日前净注入定义
- 储能充放电互斥与容量约束
- SOC 约束
- POI 约束
- 承诺风险定义
- 平滑约束
- 非负与二元约束

### 输出
\[
\widetilde P_t^{DA}=P_t^{net,DA*},\quad \forall t
\]

---

## 4.2 Stage 2：实时非对称偏差控制优化

对每个 \(\tau\in\mathcal T^{RT}\)：

### 输入
- \(\widetilde P_t^{DA}\)
- 实时 PV 点预测 \(\hat f_\tau^{PV,RT}\)
- 保守裕度 \(pv\_margin^{RT}=0.15\)
- \(c^{dev\_short}, c^{dev\_long}, c^{deg}, c^{curt}\)
- 储能与 POI 参数

### 预处理
构造保守实时 PV 上界：

\[
P_\tau^{PV,rob,RT}=0.85\,\hat f_\tau^{PV,RT}\overline P^{PV}
\]

### 优化
求解：

\[
\min
\sum_{\tau=1}^{48}
\left[
c^{dev\_short}\Delta P_{\tau}^{-,RT}\Delta t^{RT}
+c^{dev\_long}\Delta P_{\tau}^{+,RT}\Delta t^{RT}
+\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
+c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

s.t.
- 实时保守 PV 上界
- 实时净注入定义
- 偏差分解
- 储能充放电互斥与功率约束
- 爬坡约束
- SOC 约束
- POI 约束
- 非负与二元约束

### 输出
\[
P_\tau^{dis,RT*},\ P_\tau^{ch,RT*},\ P_\tau^{PV,RT*},\ P_\tau^{PV2B,RT*},\ P_\tau^{curt,RT*},\ SOC_\tau^{RT*}
\]

---

# 五、修改前后对比总结

---

## 5.1 Stage 1 对比

### 原逻辑
- 用 \(\hat\lambda_t^{DA}\) 最大化日前套利收益
- 用 \(\hat f_t^{PV,DA}\) 直接构造 PV 等式平衡
- 用 \(\alpha \hat f_t^{PV,DA}\overline P^{PV}\) 作为 must-offer 下限

### 新逻辑
- **不再使用** \(\hat\lambda_t^{DA}\) 作为目标驱动  
  **来源：Rec 1**
- 目标改为：
  - 最小弃光
  - 最小日前电池循环
  - 最小承诺脆弱性
  - 可选最小承诺波动  
  **来源：Rec 1**
- PV 约束改为稳健下修后的可用上界：
  \[
  (\hat f_t^{PV,DA}-pv\_margin^{DA})^+\overline P^{PV}
  \]
  **来源：Rec 3**
- 删除原基于点预测的 must-offer 下限结构  
  **来源：Rec 3**

### 因果效果
- 由“赌 DA 价格排序”改为“形成更能交付的 firm schedule”
- 由“信任原始 PV 点预测”改为“基于保守包络承诺”
- 预期减少：
  - 脆弱 DA 承诺
  - RT 被动补能
  - SOC 被透支至下限的频率

---

## 5.2 Stage 2 对比

### 原逻辑
- 用 \(\hat\lambda_\tau^{RT}\) 奖励相对日前承诺的偏差
- 偏差可能被主动做大，只要预测价格看起来有利
- RT PV 按原始点预测等式使用

### 新逻辑
- **不再使用** \(\hat\lambda_\tau^{RT}\) 奖励偏差  
  **来源：Rec 2**
- 用 \(\Delta P_{\tau}^{+,RT},\Delta P_{\tau}^{-,RT}\) 分解偏差，并对短缺更重惩罚  
  **来源：Rec 2**
- 保留退化与弃光惩罚  
  **来源：Rec 2**
- RT PV 约束加入 15% safety margin：
  \[
  \le 0.85\,\hat f_\tau^{PV,RT}\overline P^{PV}
  \]
  **来源：Rec 4**

### 因果效果
- 由“偏差投机”改为“承诺保护”
- 由“RT PV 全额信任”改为“尾部安全裕度”
- 预期减少：
  - 不必要电池 throughput
  - 负偏差时段
  - PV 短缺引起的临时补偿压力

---

# 六、完整 refined optimization model 汇总

---

## 6.1 Stage 1：日前稳健承诺模型

### 目标函数
\[
\min
\sum_{t=1}^{24}
\left[
c^{curt}P_t^{curt,DA}\Delta t^{DA}
+\frac{c^{cycle,DA}}{2}(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA})\Delta t^{DA}
+c^{commit\_risk}R_t^{commit,DA}\Delta t^{DA}
\right]
+\sum_{t=2}^{24}c^{smooth,DA}S_t^{DA}
\]

### 约束
\[
f_{t,rob}^{PV,DA}=\max(0,\hat f_t^{PV,DA}-pv\_margin^{DA}),\quad \forall t
\]

\[
P_t^{PV,rob,DA}=f_{t,rob}^{PV,DA}\overline P^{PV},\quad \forall t
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}\le P_t^{PV,rob,DA},\quad \forall t
\]

\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA},\quad \forall t
\]

\[
R_t^{commit,DA}\ge P_t^{net,DA}-P_t^{PV,rob,DA},\quad \forall t
\]

\[
R_t^{commit,DA}\ge 0,\quad \forall t
\]

\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis},\quad \forall t
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch},\quad \forall t
\]

\[
SOC_t^{DA}=SOC_{t-1}^{DA}+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA},\quad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI},\quad \forall t
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\quad \forall t
\]

对 \(t=2,\dots,24\)：
\[
S_t^{DA}\ge P_t^{net,DA}-P_{t-1}^{net,DA}
\]

\[
S_t^{DA}\ge -(P_t^{net,DA}-P_{t-1}^{net,DA})
\]

\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA},R_t^{commit,DA}\ge 0
\]

\[
S_t^{DA}\ge 0,\quad t=2,\dots,24
\]

\[
u_t^{DA}\in\{0,1\},\quad \forall t
\]

### 输出
\[
\widetilde P_t^{DA}=P_t^{net,DA*},\quad \forall t
\]

---

## 6.2 Stage 2：实时非对称偏差控制模型

### 目标函数
\[
\min
\sum_{\tau=1}^{48}
\left[
c^{dev\_short}\Delta P_{\tau}^{-,RT}\Delta t^{RT}
+c^{dev\_long}\Delta P_{\tau}^{+,RT}\Delta t^{RT}
+\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
+c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

### 约束
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
\le (1-pv\_margin^{RT})\hat f_\tau^{PV,RT}\overline P^{PV},\quad \forall \tau
\]

\[
pv\_margin^{RT}=0.15
\]

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT},\quad \forall \tau
\]

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_{\tau}^{+,RT}-\Delta P_{\tau}^{-,RT},\quad \forall \tau
\]

\[
\Delta P_{\tau}^{+,RT}\ge 0,\quad \Delta P_{\tau}^{-,RT}\ge 0,\quad \forall \tau
\]

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis},\quad \forall \tau
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau
\]

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\quad \forall \tau\ge 2
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},\quad \forall \tau\ge 2
\]

\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},\quad \forall \tau
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\quad \forall \tau
\]

\[
SOC_0^{RT}=SOC_{init}
\]

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\quad \forall \tau
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\quad \forall \tau
\]

\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT}\ge 0,\quad \forall \tau
\]

\[
u_\tau^{RT}\in\{0,1\},\quad \forall \tau
\]

---

# 七、最终结论： refined strategy 的业务含义

该 refined strategy 严格对应 4 条建议，核心变化可概括为：

1. **Stage 1 不再做日前价格套利，而做稳健承诺形成**  
   — **Rec 1**

2. **Stage 2 不再做实时价格投机偏差，而做非对称偏差控制**  
   — **Rec 2**

3. **日前 PV 不再用原始点预测构造硬性可交付阈值，而改用保守包络**  
   — **Rec 3**

4. **实时 PV 在调度中加入 15% 安全裕度**  
   — **Rec 4**

因此，新的完整策略从“**forecast-driven arbitrage**”转为“**physical-deliverability-driven commitment protection**”。  
在当前报告给出的预测质量条件下，这是与 recommendation report **完全一致**、且对原模型改动**最小但足够完整**的 refined optimization logic。

如果你愿意，我下一步可以继续把以上内容整理成一版更适合论文/方案文档的：
1. **“模型章节正式写法”**，或  
2. **“Before vs After 对照表格式”**。