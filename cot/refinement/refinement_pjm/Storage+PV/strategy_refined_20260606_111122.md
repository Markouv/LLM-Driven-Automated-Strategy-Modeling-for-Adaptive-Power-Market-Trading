以下给出**严格依据改进建议 Rec 1–Rec 4** 的精炼后完整策略逻辑。  
我将遵循以下原则：

- **仅修改报告明确建议修改的部分**
- **未被建议修改的部分明确标注为“保持不变”**
- **每一处变更均标注来源 recommendation ID**
- **保留原策略的两阶段框架**：Stage 1 仍为日前优化，Stage 2 改为**滚动优化**；仍然基于预测输入，但对无效价格预测仅保留“弱次级信号”或默认移除

---

# 一、 refined strategy 总览

## 原策略
- **Stage 1**：用日前价格预测 $\hat{\lambda}_t^{DA}$ 最大化日前套利收益，形成日前净注入承诺 $\widetilde{P}_t^{DA}$
- **Stage 2**：在运行日开始时一次性对全日 48 个半小时段做确定性优化，基于实时价格预测 $\hat{\lambda}_\tau^{RT}$ 最大化实时偏差收益

## 改进后策略
- **Stage 1（Rec 1 + Rec 3 + Rec 4）**：
  - 将“**价格套利优先**”改为“**可交付性优先**”
  - 日前价格项默认置零，仅允许作为弱次级信号
  - 日前光伏可用出力输入先做**偏差修正 + 15%安全折减**
  - 固定 $\alpha$ 改为**可靠性调整后的保守 must-offer 系数**
- **Stage 2（Rec 2）**：
  - 将“**全日一次性确定性实时优化**”改为“**滚动偏差风险控制**”
  - 显式引入**正偏差/负偏差分解变量**
  - 对**负偏差（short deviation）施加更高惩罚**
  - 实时价格项默认置零，仅允许作为弱次级信号
  - 每个调度步在短滚动窗口内重优化，只执行当前时段决策

---

# 二、Stage 1：日前市场 refined model

---

## 1. Stage 1 符号定义

## 1.1 集合与下标

**保持不变**

\[
\mathcal{T}^{DA}=\{1,2,\dots,24\}, \quad t\in\mathcal{T}^{DA}
\]

---

## 1.2 已知参数

### 1.2.1 保持不变的参数
以下参数**保持不变**：

- 储能参数  
  \[
  \overline{P}^{dis},\ \overline{P}^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis}
  \]
- 光伏装机与弃光成本  
  \[
  \overline{P}^{PV},\ c^{curt}
  \]
- POI 参数  
  \[
  \overline{P}^{POI},\ \overline{P}^{POI,imp}
  \]
- 日前价格预测输入  
  \[
  \hat{\lambda}_t^{DA}
  \]
  说明：**输入形式保持不变**，但在目标函数中的作用被弱化或默认移除（Rec 1）。
- 时间参数  
  \[
  \Delta t^{DA}=1\text{ h}
  \]

### 1.2.2 新增/替换参数

#### [Rec 3] 日前光伏保守化参数
为修正日前光伏预测偏高问题，引入：

- 日前光伏系统性偏差修正值
  \[
  pv\_bias^{DA}=0.03
  \]
- 日前光伏安全折减系数
  \[
  pv\_margin^{DA}=0.15
  \]

定义**保守日前光伏预测系数**：
\[
\hat{f}_t^{PV,DA,cons}
=
\mathrm{clip}\!\left((\hat{f}_t^{PV,DA}-pv\_bias^{DA})(1-pv\_margin^{DA}),\ 0,\ 1\right)
\]

其中，$\mathrm{clip}(x,0,1)=\min\{1,\max\{0,x\}\}$。

进一步定义**保守日前光伏总可用出力**：
\[
P_t^{PV,total,DA,cons}=\hat{f}_t^{PV,DA,cons}\cdot \overline{P}^{PV}
\]

#### [Rec 4] 可靠性调整后的 must-offer 参数
原固定参数 $\alpha$ 被替换为：

- 基础 must-offer 系数
  \[
  \alpha_{base}=1.00
  \]
- 最小下限
  \[
  \alpha_{min}=0.80
  \]
- 可靠性调整后的 must-offer 系数
  \[
  \alpha_t^{adj}\in[\alpha_{min},\alpha_{base}]
  \]

按照报告给出的最低实现要求，采用与 15% 安全裕度一致的保守设定：
\[
\alpha_t^{adj}=\max\{\alpha_{min},\ 1-pv\_margin^{DA}\}
\]
默认即
\[
\alpha_t^{adj}=0.85
\]

说明：若后续有“近期 forecast diagnostics”，可按报告建议在高风险日进一步降低；但在当前 refined model 中，最低实现是使用上述保守常数（Rec 4）。

#### [Rec 1] 日前价格弱化权重
引入日前价格项权重：
\[
\kappa^{DA}_{price}\in[0,0.1]
\]
默认取：
\[
\kappa^{DA}_{price}=0
\]

#### [Rec 1] 可选储能吞吐惩罚系数
为体现“deliverability-first”而非价格套利优先，引入可选吞吐惩罚参数：
\[
c^{DA}_{thru}\ge 0 \quad (\$/MWh)
\]

其作用是抑制日前阶段为了形成激进承诺而进行不必要的充放电。

---

## 1.3 优化变量

### 保持不变的决策变量
以下变量**保持不变**：

\[
P_t^{dis,DA},\ 
P_t^{ch,DA},\ 
SOC_t^{DA},\ 
P_t^{PV,DA},\ 
P_t^{PV2B,DA},\ 
P_t^{curt,DA},\ 
u_t^{DA}
\]

取值范围也**保持不变**。

---

## 1.4 中间变量

### 修改项

原定义：
\[
P_t^{PV,total,DA}=\hat{f}_t^{PV,DA}\cdot \overline{P}^{PV}
\]

修改为：

#### [Rec 3]
\[
P_t^{PV,total,DA,cons}
=
\hat{f}_t^{PV,DA,cons}\cdot \overline{P}^{PV}
\]

### 保持不变
日前净注入定义**保持不变**：

\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

---

## 2. Stage 1 约束条件

---

### 2.1 光伏功率平衡约束

#### 原约束 C1-DA
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat{f}_t^{PV,DA}\cdot \overline{P}^{PV}
\]

#### 修改后 C1-DA'  [Rec 3]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
P_t^{PV,total,DA,cons}
=
\hat{f}_t^{PV,DA,cons}\cdot \overline{P}^{PV},
\quad \forall t\in\mathcal{T}^{DA}
\]

**变更原因**：日前光伏预测存在正偏差和尾部风险，原始可用出力基线过于乐观。  
**预期效果**：减少因 PV 高估导致的日前过度承诺和后续实时补回风险。

---

### 2.2 PJM 光伏 must-offer 约束

#### 原约束 C2-DA
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha\cdot \hat{f}_t^{PV,DA}\cdot \overline{P}^{PV},
\quad \forall t\in\mathcal{T}^{DA}
\]

#### 修改后 C2-DA'  [Rec 3 + Rec 4]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha_t^{adj}\cdot P_t^{PV,total,DA,cons}
=
\alpha_t^{adj}\cdot \hat{f}_t^{PV,DA,cons}\cdot \overline{P}^{PV},
\quad \forall t\in\mathcal{T}^{DA}
\]

其中
\[
\alpha_t^{adj}=\max\{\alpha_{min},1-pv\_margin^{DA}\}
\]
默认取
\[
\alpha_t^{adj}=0.85
\]

**变更原因**：原固定 $\alpha$ 在 PV 预测不可靠时过于僵硬。  
**变化内容**：
1. must-offer 的基线从原始 PV 预测改为保守 PV 基线；
2. $\alpha$ 从固定常数改为可靠性调整后的保守参数。  
**预期效果**：在保留 PJM must-offer 结构的前提下，降低高风险日的约束刚性，增加可交付裕度。

---

### 2.3 储能功率约束

以下约束**保持不变**：

#### C3-DA 保持不变
\[
P_t^{dis,DA}\le u_t^{DA}\cdot \overline{P}^{dis},\quad \forall t
\]

#### C4-DA 保持不变
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\cdot \overline{P}^{ch},\quad \forall t
\]

---

### 2.4 储能 SOC 约束

以下约束**保持不变**：

#### C5-DA 保持不变
\[
SOC_t^{DA}
=
SOC_{t-1}^{DA}
+
\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\cdot \Delta t^{DA},
\quad \forall t
\]

#### C6-DA 保持不变
\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]

#### C7-DA 保持不变
\[
SOC_0^{DA}=SOC_{init}
\]

---

### 2.5 POI 约束

以下约束**保持不变**：

#### C8-DA 保持不变
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline{P}^{POI},\quad \forall t
\]

#### C9-DA 保持不变
\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline{P}^{POI,imp},\quad \forall t
\]

---

### 2.6 非负约束

#### C10-DA 保持不变
\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA}\ge 0,\quad \forall t
\]

---

## 3. Stage 1 目标函数

---

### 原目标
\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat{\lambda}_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
-
c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}
\right]
\]

### 修改后目标  [Rec 1]
将日前价格套利主导逻辑改为**可交付性优先**。  
日前价格项不再作为主导项，而是默认删除，仅可作为弱次级信号保留。

 refined 目标函数写为：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
\kappa^{DA}_{price}\cdot \hat{\lambda}_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
-
c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}
-
c^{DA}_{thru}\cdot \left(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA}\right)\cdot \Delta t^{DA}
\right]
\]

其中默认设置为：
\[
\kappa^{DA}_{price}=0
\]

因此默认运行时，目标退化为：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
-
c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}
-
c^{DA}_{thru}\cdot \left(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA}\right)\cdot \Delta t^{DA}
\right]
\]

### 经济含义变化

#### [Rec 1] 变更前
- 主要驱动力是“依据 $\hat{\lambda}_t^{DA}$ 做日前套利与注入承诺塑形”

#### [Rec 1] 变更后
- 主要驱动力是“减少弃光、抑制不必要储能吞吐、形成保守可交付的日前承诺”
- 日前价格只允许作为很弱的次级排序信号，且默认关闭

### 预期效果
- 切断无效日前价格预测对日前承诺 $\widetilde{P}_t^{DA}$ 的主要传导链路
- 降低过于激进的日前充放电与净注入承诺
- 为 Stage 2 留出更多 SOC 和可调节空间

---

## 4. Stage 1 输出

### 保持不变
Stage 1 输出形式**保持不变**：

\[
\boxed{
\widetilde{P}_t^{DA}:=P_t^{net,DA*}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},
\quad \forall t\in\mathcal{T}^{DA}
}
\]

但其经济含义发生变化：

#### 原来
\[
\widetilde{P}_t^{DA}
\]
是“价格套利驱动的日前财务承诺”

#### 现在 [Rec 1 + Rec 3 + Rec 4]
\[
\widetilde{P}_t^{DA}
\]
是“在保守 PV 基线和保守 must-offer 约束下形成的**可交付优先**日前财务承诺”

---

# 三、Stage 2：实时市场 refined rolling model

---

# 关键结构变化

## 原结构
- 运行日开始时一次性优化全日 48 个时段

## 新结构  [Rec 2]
- 在每个实时调度步 $k$，仅对未来短窗口进行滚动优化
- 窗口长度设为：
\[
H\in\{4,\dots,8\}
\]
单位为半小时段
- 只执行当前时段决策，下一时段根据新信息重新求解

这属于**结构性修改**，是 Rec 2 的核心要求。

---

## 1. Stage 2 符号定义

## 1.1 集合与下标

设当前滚动重优化起点为实时步 $k\in\{1,\dots,48\}$。

定义滚动窗口：
\[
\mathcal{H}(k)=\{k,k+1,\dots,\min(k+H-1,48)\}
\]

保留日前时段映射：

\[
\mathcal{T}^{DA}=\{1,\dots,24\},\qquad t(\tau)=\lceil \tau/2\rceil
\]

其中：
- $\tau$ 为滚动窗口内的实时时段索引
- 每次求解只覆盖 $\tau\in\mathcal{H}(k)$

---

## 1.2 已知参数

### 1.2.1 保持不变的参数

以下参数**保持不变**：

- Stage 1 输出  
  \[
  \widetilde{P}_t^{DA}
  \]
- 储能物理参数  
  \[
  \overline{P}^{dis},\ \overline{P}^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ \eta^{ch},\ \eta^{dis},\ c^{deg},\ \Delta P^{ramp}
  \]
- 实时光伏预测输入  
  \[
  \hat{f}_\tau^{PV,RT}
  \]
- 弃光成本  
  \[
  c^{curt}
  \]
- POI 参数  
  \[
  \overline{P}^{POI},\ \overline{P}^{POI,imp}
  \]
- 实时价格预测输入  
  \[
  \hat{\lambda}_\tau^{RT}
  \]
  说明：输入形式**保持不变**，但在目标函数中的作用被弱化或默认移除（Rec 2）。
- 时间长度  
  \[
  \Delta t^{RT}=0.5\text{ h}
  \]

### 1.2.2 新增参数  [Rec 2]

#### 实时价格弱化权重
\[
\kappa^{RT}_{price}\in[0,0.1]
\]
默认：
\[
\kappa^{RT}_{price}=0
\]

#### 偏差惩罚系数
- 正偏差惩罚系数
  \[
  \rho^{long}\ge 0
  \]
- 负偏差惩罚系数
  \[
  \rho^{short}>\rho^{long}
  \]

根据报告建议：
\[
\rho^{short}=3\sim 5\times \rho^{long}
\]

其含义是：**少发/短缺** 比 **多发/超发** 更应被强烈抑制。

#### 滚动窗口长度
\[
H\in\{4,\dots,8\}
\]

#### 当前滚动优化初始 SOC
在滚动时点 $k$ 的求解中，初始 SOC 由前一时段执行结果给定，为已知常数：
\[
SOC_{k-1}^{act}
\]

---

## 1.3 优化变量

### 保持不变的实时物理变量
对于每次滚动求解中的 $\tau\in\mathcal{H}(k)$，以下变量**保持不变**：

\[
P_\tau^{dis,RT},\ 
P_\tau^{ch,RT},\ 
SOC_\tau^{RT},\ 
P_\tau^{PV,RT},\ 
P_\tau^{PV2B,RT},\ 
P_\tau^{curt,RT},\ 
u_\tau^{RT}
\]

### 新增偏差分解变量  [Rec 2]
对每个滚动窗口内时段 $\tau$，引入：

- 正偏差变量（多发）
  \[
  dev_\tau^{+}\ge 0
  \]
- 负偏差变量（少发）
  \[
  dev_\tau^{-}\ge 0
  \]

用于分解净偏差：
\[
P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
=
dev_\tau^{+}-dev_\tau^{-}
\]

---

## 1.4 中间变量

### 保持不变
实时净注入仍定义为：

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

实时光伏总可用出力仍定义为：

\[
P_\tau^{PV,total,RT}=\hat{f}_\tau^{PV,RT}\cdot \overline{P}^{PV}
\]

### 替换原偏差表达  [Rec 2]
原来：
\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
\]

现在保留该定义，但在优化中进一步显式分解为：
\[
\Delta P_\tau^{net}=dev_\tau^{+}-dev_\tau^{-}
\]
且
\[
dev_\tau^{+}\ge 0,\qquad dev_\tau^{-}\ge 0
\]

---

## 2. Stage 2 约束条件

---

### 2.1 光伏功率平衡

#### C1-RT 保持不变
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat{f}_\tau^{PV,RT}\cdot \overline{P}^{PV},
\quad \forall \tau\in\mathcal{H}(k)
\]

---

### 2.2 储能功率约束

以下约束**保持不变**：

#### C2-RT 保持不变
\[
P_\tau^{dis,RT}\le u_\tau^{RT}\cdot \overline{P}^{dis},
\quad \forall \tau\in\mathcal{H}(k)
\]

#### C3-RT 保持不变
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\cdot \overline{P}^{ch},
\quad \forall \tau\in\mathcal{H}(k)
\]

#### C4-RT 保持不变
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},
\quad \forall \tau\in\mathcal{H}(k),\ \tau\ge k+1
\]

#### C5-RT 保持不变
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},
\quad \forall \tau\in\mathcal{H}(k),\ \tau\ge k+1
\]

说明：在每次滚动求解中，窗口首时段 $\tau=k$ 的爬坡约束应相对于“上一已执行时段的实际出力”施加；这是滚动实现的自然延伸，属于 Rec 2 下的结构调整。

---

### 2.3 储能 SOC 约束

#### SOC 动态方程保持不变
\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\cdot \Delta t^{RT},
\quad \forall \tau\in\mathcal{H}(k)
\]

#### SOC 边界保持不变
\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},
\quad \forall \tau\in\mathcal{H}(k)
\]

#### 初始值约束修改  [Rec 2]
原来：
\[
SOC_0^{RT}=SOC_{init}
\]

现在在每次滚动求解起点 $k$ 使用当前已知实际 SOC：

\[
SOC_{k-1}^{RT}=SOC_{k-1}^{act}
\]

若 $k=1$，则
\[
SOC_0^{act}=SOC_{init}
\]

这是从“全日一次性求解”切换到“逐步滚动重优化”的必要结构变化。

---

### 2.4 POI 约束

以下约束**保持不变**：

#### C9-RT 保持不变
\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline{P}^{POI},
\quad \forall \tau\in\mathcal{H}(k)
\]

#### C10-RT 保持不变
\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline{P}^{POI,imp},
\quad \forall \tau\in\mathcal{H}(k)
\]

---

### 2.5 偏差分解约束  [Rec 2]

这是 Stage 2 新增的核心约束。

对每个 $\tau\in\mathcal{H}(k)$：

\[
P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
=
dev_\tau^{+}-dev_\tau^{-}
\]

即

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde{P}_{t(\tau)}^{DA}
=
dev_\tau^{+}-dev_\tau^{-},
\quad \forall \tau\in\mathcal{H}(k)
\]

并且

\[
dev_\tau^{+}\ge 0,\qquad dev_\tau^{-}\ge 0,
\quad \forall \tau\in\mathcal{H}(k)
\]

**变更原因**：将偏差暴露从“价格驱动的收益项”改为“显式风险控制对象”。  
**预期效果**：允许模型区别对待“多发”和“少发”，特别是更强惩罚高风险 short deviation。

---

### 2.6 非负约束

原功率变量非负约束**保持不变**，并新增偏差变量非负约束：

\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT}\ge 0,
\quad \forall \tau\in\mathcal{H}(k)
\]

\[
dev_\tau^{+}\ge 0,\quad dev_\tau^{-}\ge 0,
\quad \forall \tau\in\mathcal{H}(k)
\]

---

## 3. Stage 2 目标函数

---

### 原目标
\[
\max Z^{RT}
=
\sum_{\tau=1}^{48}
\left[
\hat{\lambda}_\tau^{RT}\cdot
\left(P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}\right)\cdot \Delta t^{RT}
-
\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
-
c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

### 修改后滚动目标  [Rec 2]
在每个滚动窗口 $\mathcal{H}(k)$ 中，求解：

\[
\max Z_k^{RT,roll}
=
\sum_{\tau\in\mathcal{H}(k)}
\Bigg[
\kappa^{RT}_{price}\cdot \hat{\lambda}_\tau^{RT}\cdot (dev_\tau^{+}-dev_\tau^{-})\cdot \Delta t^{RT}
-
\rho^{long}\cdot dev_\tau^{+}\cdot \Delta t^{RT}
-
\rho^{short}\cdot dev_\tau^{-}\cdot \Delta t^{RT}
-
\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\cdot \Delta t^{RT}
-
c^{curt}\cdot P_\tau^{curt,RT}\cdot \Delta t^{RT}
\Bigg]
\]

默认设置：
\[
\kappa^{RT}_{price}=0
\]

则默认运行时，目标函数为：

\[
\max Z_k^{RT,roll}
=
\sum_{\tau\in\mathcal{H}(k)}
\Bigg[
-
\rho^{long}\cdot dev_\tau^{+}\cdot \Delta t^{RT}
-
\rho^{short}\cdot dev_\tau^{-}\cdot \Delta t^{RT}
-
\frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\cdot \Delta t^{RT}
-
c^{curt}\cdot P_\tau^{curt,RT}\cdot \Delta t^{RT}
\Bigg]
\]

且满足
\[
\rho^{short}>\rho^{long}
\]

---

## 4. Stage 2 滚动执行逻辑  [Rec 2]

这是 refined strategy 成为“完整可执行决策逻辑”所必需的部分。

对每个实时调度步
\[
k=1,2,\dots,48
\]
执行以下流程：

### Step 1：读取当前状态与短期预测
输入：
- 当前实际 SOC：\[
SOC_{k-1}^{act}
\]
- 当前至未来 $H$ 个时段的实时光伏预测：
\[
\hat{f}_\tau^{PV,RT},\quad \tau\in\mathcal{H}(k)
\]
- 当前至未来 $H$ 个时段的实时价格预测：
\[
\hat{\lambda}_\tau^{RT},\quad \tau\in\mathcal{H}(k)
\]
- 日前锁定承诺：
\[
\widetilde{P}_{t(\tau)}^{DA}
\]

### Step 2：求解滚动优化问题
在窗口
\[
\mathcal{H}(k)
\]
上，最大化上述
\[
Z_k^{RT,roll}
\]
并满足所有实时约束。

### Step 3：只执行当前时段决策
仅实施窗口首时段 $\tau=k$ 的决策：
\[
P_k^{dis,RT*},\ P_k^{ch,RT*},\ P_k^{PV,RT*},\ P_k^{PV2B,RT*},\ P_k^{curt,RT*}
\]

### Step 4：状态更新并滚动前移
根据已执行结果和实际系统演化，更新：
\[
SOC_k^{act}
\]
然后令 $k\leftarrow k+1$，重复上述过程，直到 $k=48$。

---

# 四、事后收益核算

## 1. 日前收益核算

**保持不变**：日前承诺仍按日前市场结算。  
事后日前收益仍为：

\[
\Pi^{DA}
=
\sum_{t=1}^{24}
\lambda_t^{DA,real}\cdot \widetilde{P}_t^{DA}\cdot \Delta t^{DA}
\]

说明：这是实际结算核算，不是优化时的驱动项。  
该区分正是 Rec 1 的核心：**可以保留市场结算事实，但不再让无效价格预测主导决策**。

---

## 2. 实时偏差收益核算

**保持不变的结算逻辑**：实时偏差仍按 PJM 规则结算。  
实际实时结算收益：

\[
\Pi^{RT}
=
\sum_{\tau=1}^{48}
\lambda_\tau^{RT,real}\cdot
\left(P_\tau^{net,RT,real}-\widetilde{P}_{t(\tau)}^{DA}\right)\cdot \Delta t^{RT}
\]

其中
\[
P_\tau^{net,RT,real}=P_\tau^{PV,RT,real}+P_\tau^{dis,RT,real}-P_\tau^{ch,RT,real}
\]

---

## 3. 总收益核算

总收益仍可写为：

\[
\Pi^{total}
=
\Pi^{DA}+\Pi^{RT}
-
\sum_{\tau=1}^{48}\frac{c^{deg}}{2}\left(P_\tau^{dis,RT,real}+P_\tau^{ch,RT,real}+P_\tau^{PV2B,RT,real}\right)\Delta t^{RT}
-
\sum_{\tau=1}^{48}c^{curt}P_\tau^{curt,RT,real}\Delta t^{RT}
\]

**保持不变之处**：市场结算核算结构未被建议修改，因此保持不变。  
**变化之处**：优化不再追求基于无效价格预测的套利，而是追求更稳健地降低偏差损失和可交付风险。

---

# 五、与原模型的逐项对比说明

---

## 变更 1：Stage 1 目标从“日前价格套利”改为“可交付性优先”
**来源：Rec 1**

### 原逻辑
\[
\max \sum_t \hat{\lambda}_t^{DA}P_t^{net,DA}\Delta t^{DA}-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\]

### 新逻辑
\[
\max \sum_t
\left[
\kappa^{DA}_{price}\hat{\lambda}_t^{DA}P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-c^{DA}_{thru}(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA})\Delta t^{DA}
\right]
\]
且默认
\[
\kappa^{DA}_{price}=0
\]

### 因果解释
- **为什么改**：$\hat{\lambda}_t^{DA}$ 被报告认定为 `INVALID`，不能可靠指导日前套利
- **改了什么**：删除/强烈抑制日前价格项，改由弃光控制和吞吐抑制主导
- **预期效果**：减少错误价格排序导致的激进日前承诺

---

## 变更 2：Stage 1 的 PV 可用出力基线改为“偏差修正 + 15%安全折减”
**来源：Rec 3**

### 原逻辑
\[
P_t^{PV,total,DA}=\hat{f}_t^{PV,DA}\overline{P}^{PV}
\]

### 新逻辑
\[
\hat{f}_t^{PV,DA,cons}
=
\mathrm{clip}\left((\hat{f}_t^{PV,DA}-0.03)\cdot 0.85,\ 0,\ 1\right)
\]
\[
P_t^{PV,total,DA,cons}=\hat{f}_t^{PV,DA,cons}\overline{P}^{PV}
\]

### 因果解释
- **为什么改**：PV 日前预测存在正偏差和尾部风险，原基线乐观
- **改了什么**：在进入 C1-DA 和 C2-DA 前先做保守化处理
- **预期效果**：减少 PV 支撑下的日前过度承诺

---

## 变更 3：固定 $\alpha$ 改为可靠性调整后的保守参数
**来源：Rec 4**

### 原逻辑
\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \hat{f}_t^{PV,DA}\overline{P}^{PV}
\]

### 新逻辑
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha_t^{adj}\hat{f}_t^{PV,DA,cons}\overline{P}^{PV}
\]
其中
\[
\alpha_t^{adj}=\max\{\alpha_{min},1-pv\_margin^{DA}\}
\]
默认
\[
\alpha_t^{adj}=0.85
\]

### 因果解释
- **为什么改**：固定 must-offer 系数不能反映 forecast reliability
- **改了什么**：保留约束结构，但降低其刚性
- **预期效果**：提高高风险日的操作灵活度，减少被 C2-DA 推动的过度报量

---

## 变更 4：Stage 2 从全日一次性确定性优化改为滚动偏差风险控制
**来源：Rec 2**

### 原逻辑
- 一次性优化全日 48 段
- 依赖完整实时价格预测路径

### 新逻辑
- 每个时段重优化未来 $H=4\sim 8$ 段
- 只执行首段
- 以偏差惩罚而不是价格套利为主导

### 因果解释
- **为什么改**：$\hat{\lambda}_\tau^{RT}$ 被认定为 `INVALID`，全日确定性优化会把错误 RT 价格路径放大为 SOC 错配
- **改了什么**：用短窗口滚动控制替代全日一次求解
- **预期效果**：缩短预测暴露期，持续纠偏，降低极端 short deviation 损失

---

## 变更 5：Stage 2 显式引入正/负偏差变量并对负偏差加重惩罚
**来源：Rec 2**

### 原逻辑
\[
\hat{\lambda}_\tau^{RT}(P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA})
\]

### 新逻辑
\[
P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}=dev_\tau^{+}-dev_\tau^{-}
\]
并在目标中使用
\[
-\rho^{long}dev_\tau^{+}-\rho^{short}dev_\tau^{-},\qquad \rho^{short}>\rho^{long}
\]

### 因果解释
- **为什么改**：策略重点从“预测价格下的偏差获利”改为“偏差风险控制”
- **改了什么**：将偏差显式建模，并对 short deviation 更严格惩罚
- **预期效果**：更稳健地保护 against 高价短缺补回损失

---

# 六、精炼后的完整可执行决策逻辑

---

## Stage 1：日前优化

给定：
- 日前 PV 预测 $\hat{f}_t^{PV,DA}$
- 日前价格预测 $\hat{\lambda}_t^{DA}$（仅作弱次级信号，默认不启用）
- 初始 SOC

先计算：

\[
\hat{f}_t^{PV,DA,cons}
=
\mathrm{clip}\!\left((\hat{f}_t^{PV,DA}-pv\_bias^{DA})(1-pv\_margin^{DA}),0,1\right)
\]

\[
P_t^{PV,total,DA,cons}
=
\hat{f}_t^{PV,DA,cons}\overline{P}^{PV}
\]

\[
\alpha_t^{adj}
=
\max\{\alpha_{min},1-pv\_margin^{DA}\}
\]

然后求解：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
\kappa^{DA}_{price}\hat{\lambda}_t^{DA}P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-c^{DA}_{thru}(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA})\Delta t^{DA}
\right]
\]

s.t.
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
P_t^{PV,total,DA,cons}
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha_t^{adj}P_t^{PV,total,DA,cons}
\]

以及其余储能、SOC、POI、非负约束均保持不变。

输出：
\[
\widetilde{P}_t^{DA}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*}
\]

---

## Stage 2：实时滚动优化

对每个调度步
\[
k=1,\dots,48
\]
在窗口
\[
\mathcal{H}(k)=\{k,\dots,\min(k+H-1,48)\}
\]
上求解：

\[
\max Z_k^{RT,roll}
=
\sum_{\tau\in\mathcal{H}(k)}
\Big[
\kappa^{RT}_{price}\hat{\lambda}_\tau^{RT}(dev_\tau^{+}-dev_\tau^{-})\Delta t^{RT}
-\rho^{long}dev_\tau^{+}\Delta t^{RT}
-\rho^{short}dev_\tau^{-}\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Big]
\]

s.t.
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat{f}_\tau^{PV,RT}\overline{P}^{PV}
\]

\[
P_\tau^{net,RT}
=
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

\[
P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
=
dev_\tau^{+}-dev_\tau^{-}
\]

\[
dev_\tau^{+}\ge 0,\qquad dev_\tau^{-}\ge 0
\]

以及其余储能、爬坡、SOC、POI、非负约束均保持不变，但初始 SOC 改为：
\[
SOC_{k-1}^{RT}=SOC_{k-1}^{act}
\]

每次仅执行 $\tau=k$ 的最优决策，再滚动到下一时段。

---

# 七、最终结论

依据 **Rec 1–Rec 4**， refined strategy 的核心不是再依赖失效价格预测做 DA/RT 套利，而是：

1. **Stage 1：用保守 PV 基线 + 保守 must-offer 形成可交付优先的日前承诺**  
2. **Stage 2：用滚动偏差风险控制来防止 short deviation，尤其防止高价补回损失**  
3. **DA 与 RT 价格预测仍可作为输入保留，但默认只作为弱次级信号，权重为 0 或接近 0**

如果你愿意，我下一步可以把以上 refined strategy 再整理成一版**“论文/报告可直接引用的正式模型表述”**，用更统一的编号格式（如 C1’, C2’, Obj-DA’, Obj-RT’）。