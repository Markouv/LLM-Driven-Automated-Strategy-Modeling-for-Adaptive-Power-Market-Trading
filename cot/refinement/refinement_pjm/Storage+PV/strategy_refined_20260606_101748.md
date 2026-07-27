下面给出基于改进建议报告、并严格按推荐项逐条追踪的** refined strategy logic（完整可执行的两阶段/滚动阶段优化决策逻辑）**。  
我只修改报告明确要求修改的部分；未被建议修改的部分将明确标注为**“不变”**。

---

# 一、 refined strategy 总览

## 1. 总体结构

原策略是：

- **Stage 1：** D-1 日 11:00 前，基于日前预测做一次日前优化，输出日前净注入承诺 \(\widetilde{P}_t^{DA}\)
- **Stage 2：** 运行日开始时，对全日 48 个实时时段一次性求解实时优化

## 2. 修改后结构

根据建议，调整为：

- **Stage 1：日前优化**
  - 保留“基于日前点预测输入”的形式，**不改成概率预测模型**
  - 但：
    - **移除日前价格驱动套利目标**，改为**以可行承诺保护为核心的目标**  
      来源：**Rec 1**
    - **将日前光伏可用出力从原始点预测改为鲁棒下包络约束**  
      来源：**Rec 2**

- **Stage 2：实时优化**
  - 不再在运行日开始时一次性求解全天
  - 改为**滚动时域实时优化（rolling horizon）**
  - 每个实时步长更新当前状态和未来短窗口预测，只实施当前步决策  
    来源：**Rec 4**
  - 同时：
    - **移除实时价格驱动套利目标**，改为**非对称偏差惩罚 + 退化 + 弃光成本**  
      来源：**Rec 1**
    - **对实时光伏预测统一施加 15% 安全裕度**  
      来源：**Rec 3**

---

# 二、Stage 1：日前市场优化模型（修改后）

---

## 1. 集合与下标

**不变**：

\[
\mathcal{T}^{DA} = \{1,2,\dots,24\}, \quad t \in \mathcal{T}^{DA}
\]

---

## 2. 参数定义

## 2.1 保持不变的参数

以下参数**不变**：

- 储能参数：
  \[
  \overline{P}^{dis},\ \overline{P}^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis}
  \]
- 光伏参数：
  \[
  \overline{P}^{PV},\ \hat{f}_t^{PV,DA},\ c^{curt}
  \]
- POI 参数：
  \[
  \overline{P}^{POI},\ \overline{P}^{POI,imp}
  \]
- 时间参数：
  \[
  \Delta t^{DA}=1
  \]
- 风险控制参数：
  \[
  \alpha \in [0,1]
  \]

## 2.2 不再作为目标驱动使用的参数

### 日前价格预测 \(\hat{\lambda}_t^{DA}\)

该参数**仍可作为外部输入存在，但不再进入优化目标函数**。  
来源：**Rec 1**

**原因**：报告明确认定 `lambda_DA` 为 **INVALID**，要求“remove the arbitrage term from the objective”。

## 2.3 新增参数

### （1）日前光伏鲁棒裕度  
来源：**Rec 2**

定义：

\[
m^{DA}_{PV} \ge 0
\]

推荐初始值：

\[
m^{DA}_{PV}=0.08
\]

含义：对日前光伏点预测 \(\hat{f}_t^{PV,DA}\) 施加向下修正，形成鲁棒可用出力下包络。

### （2）日前储能退化成本系数  
来源：**Rec 1**

定义：

\[
c^{deg,DA} \quad (\$/MWh)
\]

说明：报告建议日前目标改为“feasibility-oriented objective using curtailment + degradation + optional commitment smoothness penalty”。  
因此这里引入日前退化成本，使日前承诺不再鼓励无谓充放电。

### （3）日前净注入平滑惩罚系数  
来源：**Rec 1**

定义：

\[
c^{sm,DA} \quad (\$/MW)
\]

说明：用于“optional commitment smoothness penalty”，抑制日前净注入承诺 \(\widetilde{P}_t^{DA}\) 的剧烈波动，降低后续实时跟踪压力。

---

## 3. 变量定义

## 3.1 原有变量

以下变量**不变**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

## 3.2 新增变量

### 日前净注入变动绝对值辅助变量  
来源：**Rec 1**

定义：

\[
s_t^{DA} \ge 0 \qquad (\forall t=2,\dots,24)
\]

含义：表示相邻小时日前净注入的绝对变化量，用于平滑惩罚。

---

## 4. 中间变量

## 4.1 保持不变的中间变量

\[
P_t^{net,DA} = P_t^{PV,DA} + P_t^{dis,DA} - P_t^{ch,DA}
\]

## 4.2 修改后的鲁棒光伏可用出力

原定义：

\[
P_t^{PV,total,DA}=\hat{f}_t^{PV,DA}\cdot \overline{P}^{PV}
\]

修改为：  
来源：**Rec 2**

先定义鲁棒光伏系数

\[
f_t^{PV,DA,rob} = \max\left(0,\hat{f}_t^{PV,DA}-m^{DA}_{PV}\right)
\]

则鲁棒可用光伏功率为

\[
P_t^{PV,avail,DA} = f_t^{PV,DA,rob}\cdot \overline{P}^{PV}
\]

**变化原因**：原始日前 PV 点预测被认定为 INVALID，不能再作为硬约束阈值直接使用。  
**预期效果**：缩小日前可行域，降低过度承诺概率。

---

## 5. 约束条件

---

## 5.1 光伏约束

### 原约束 C1-DA：日前光伏功率平衡

原式为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat{f}_t^{PV,DA}\cdot \overline{P}^{PV}
\]

### 修改后 C1-DA-R：日前鲁棒光伏可用出力约束  
来源：**Rec 2**

改为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
\le
P_t^{PV,avail,DA},
\quad \forall t \in \mathcal{T}^{DA}
\]

### 变化说明

- **之前**：把日前 PV 点预测当成精确可用物理出力，用等式锁死
- **之后**：仅要求计划使用的 PV（上网、充电、弃光总和）不超过鲁棒可用上界

### 因果逻辑

- 报告指出原始 \(\hat{f}_t^{PV,DA}\) 存在**正偏差 + heavy tail**
- 若仍用等式，会把高估 PV 直接写入物理可行域
- 改成鲁棒上界后，日前承诺空间按下侧风险收缩，更符合“commitment protection”

---

### 原约束 C2-DA：PJM 光伏必须报价规则

原式为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha \cdot \hat{f}_t^{PV,DA}\cdot \overline{P}^{PV}
\]

### 修改后 C2-DA-R：基于鲁棒可用出力的 must-offer 约束  
来源：**Rec 2**

改为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha \cdot P_t^{PV,avail,DA},
\quad \forall t \in \mathcal{T}^{DA}
\]

### 变化说明

- **之前**：must-offer 下限建立在原始点预测上
- **之后**：must-offer 下限建立在鲁棒下包络上

### 因果逻辑

仅调整 \(\alpha\) 不足以修复结构问题，因为原来的硬阈值本身就不可靠。  
必须先把 PV 可用量定义改成鲁棒量，再在此基础上施加 must-offer 约束。

---

## 5.2 储能功率约束

以下约束**不变**：

\[
P_t^{dis,DA} \le u_t^{DA}\cdot \overline{P}^{dis}, \quad \forall t
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA} \le (1-u_t^{DA})\cdot \overline{P}^{ch}, \quad \forall t
\]

---

## 5.3 SOC 约束

以下约束**不变**：

\[
SOC_t^{DA} = SOC_{t-1}^{DA} + \frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA}) - P_t^{dis,DA}/\eta^{dis}}{E_{max}} \cdot \Delta t^{DA}, \quad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max}, \quad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

---

## 5.4 POI 约束

以下约束**不变**：

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA} \le \overline{P}^{POI}, \quad \forall t
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA} \le \overline{P}^{POI,imp}, \quad \forall t
\]

---

## 5.5 非负约束

以下约束**不变**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA}\ge 0,\quad \forall t
\]

---

## 5.6 新增：日前净注入平滑约束  
来源：**Rec 1**

为定义平滑惩罚变量 \(s_t^{DA}\)，增加：

\[
s_t^{DA} \ge P_t^{net,DA} - P_{t-1}^{net,DA}, \quad \forall t=2,\dots,24
\]

\[
s_t^{DA} \ge -(P_t^{net,DA} - P_{t-1}^{net,DA}), \quad \forall t=2,\dots,24
\]

即：

\[
s_t^{DA} \ge |P_t^{net,DA} - P_{t-1}^{net,DA}|
\]

### 变化说明

这是报告中“optional commitment smoothness penalty”的显式化。  
它不改变物理可行性，但会减少为了追逐无效价格信号而产生的尖峰式日前承诺。

---

## 6. 日前目标函数

### 原目标函数

原来为：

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

### 修改后目标函数  
来源：**Rec 1**

改为**最小化可行承诺成本**：

\[
\min Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
c^{curt}\cdot P_t^{curt,DA}\cdot \Delta t^{DA}
+
\frac{c^{deg,DA}}{2}\cdot
\left(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA}\right)\cdot \Delta t^{DA}
\right]
+
\sum_{t=2}^{24}
c^{sm,DA}\cdot s_t^{DA}
\]

### 变化说明

- **删除项**：
  \[
  \hat{\lambda}_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
  \]
  来源：**Rec 1**
- **保留/新增项**：
  - 弃光成本
  - 储能 throughput 退化成本
  - 日前承诺平滑成本

### 因果逻辑

- 报告认定 \(\hat{\lambda}_t^{DA}\) 无效，不能再作为优化的一阶驱动力
- 因此日前阶段不再“投机性套利最大化”
- 而是转为：  
  **在鲁棒 PV 可用量约束下，形成更平稳、更易兑现、对实时短缺暴露更小的日前承诺**

### 预期效果

- 降低基于错误价格信号的激进充放电
- 降低脆弱的日前净注入承诺
- 为实时阶段留下更健康的 SOC 与偏差缓冲

---

## 7. 日前阶段输出

输出定义形式**不变**：

\[
\boxed{
\widetilde{P}_t^{DA} := P_t^{net,DA*}
= P_t^{PV,DA*} + P_t^{dis,DA*} - P_t^{ch,DA*},
\quad \forall t \in \mathcal{T}^{DA}
}
\]

但其形成逻辑已改变：

- **之前**：由价格套利目标驱动
- **现在**：由鲁棒 PV 可行域 + 可行承诺保护目标驱动  
  来源：**Rec 1, Rec 2**

---

# 三、Stage 2：实时市场滚动优化模型（修改后）

---

# 1. 实时求解架构修改

## 原架构

原 Stage 2 为：

- 在运行日开始时
- 基于全日 48 个实时时段预测
- **一次性求解全天**

## 修改后架构：滚动时域实时优化  
来源：**Rec 4**

定义实时决策时点集合：

\[
\mathcal{K} = \{1,2,\dots,48\}
\]

在每一个实时决策时点 \(k \in \mathcal{K}\)：

1. 观测当前实际/最新状态：
   - 当前 SOC：\(SOC_{k-1}^{act}\)
   - 已锁定的日前承诺：\(\widetilde{P}_{t(\tau)}^{DA}\)
2. 更新未来窗口预测：
   - 光伏预测：\(\hat{f}_{\tau|k}^{PV,RT}\)
   - （价格预测可以保留为输入，但**不进入目标函数**）
3. 在滚动窗口
   \[
   \mathcal{H}(k)=\{k,k+1,\dots,\min(k+H-1,48)\}
   \]
   上求解优化
4. 仅执行当前时段 \(k\) 的最优控制
5. 到 \(k+1\) 时重新更新并再优化

其中滚动窗口长度参数为：  
来源：**Rec 4**

\[
H \in \{6,7,8\}
\]

推荐初始取值：3–4 小时，即 6–8 个半小时段。

### 因果逻辑

报告指出各类预测误差具有 serial correlation。  
因此：
- 早间的误差会对后续时段预测具有信息价值
- 一次性全日 open-loop 求解无法利用这些新信息
- 滚动优化可将 stale forecast 的影响限制在短窗口内

---

## 2. 实时集合与下标

在每次滚动优化 \(k\) 中，定义：

\[
\tau \in \mathcal{H}(k)
\]

并保持日前小时映射函数**不变**：

\[
t(\tau)=\lceil \tau/2 \rceil
\]

---

## 3. 参数定义

## 3.1 保持不变的参数

以下参数**不变**：

- \(\widetilde{P}_t^{DA}\)
- \(\overline{P}^{dis},\ \overline{P}^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ \eta^{ch},\ \eta^{dis},\ c^{deg},\ \Delta P^{ramp}\)
- \(\overline{P}^{PV},\ c^{curt}\)
- \(\overline{P}^{POI},\ \overline{P}^{POI,imp}\)
- \(\Delta t^{RT}=0.5\)

## 3.2 不再作为目标驱动使用的参数

### 实时价格预测 \(\hat{\lambda}_\tau^{RT}\)

该参数可以保留为外部记录量，但**不再进入实时优化目标函数**。  
来源：**Rec 1**

---

## 3.3 新增参数

### （1）实时短缺偏差惩罚系数  
来源：**Rec 1**

\[
\pi^{short} \quad (\$/MWh)
\]

推荐初始值：

\[
\pi^{short}=150
\]

含义：对“低于日前承诺”的实时短缺偏差施加较高惩罚。

### （2）实时超发偏差惩罚系数  
来源：**Rec 1**

\[
\pi^{long} \quad (\$/MWh)
\]

推荐初始值：

\[
\pi^{long}=20
\]

含义：对“高于日前承诺”的实时超发偏差施加较低惩罚。

### （3）实时光伏安全裕度  
来源：**Rec 3**

\[
m^{RT}_{PV}=0.15
\]

含义：对实时光伏点预测统一降额 15%。

### （4）滚动窗口长度  
来源：**Rec 4**

\[
H \in \{6,7,8\}
\]

---

## 4. 变量定义

## 4.1 原有变量

在每次滚动窗口 \(\mathcal{H}(k)\) 内，以下变量**保留**：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT}
\]

## 4.2 新增偏差分解变量  
来源：**Rec 1**

为实现非对称偏差惩罚，引入：

\[
\delta_\tau^{short} \ge 0,\qquad \delta_\tau^{long} \ge 0
\]

其中：

- \(\delta_\tau^{short}\)：相对日前承诺的短缺量
- \(\delta_\tau^{long}\)：相对日前承诺的超发量

---

## 5. 中间变量

## 5.1 保持不变

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

## 5.2 修改后的实时安全光伏可用出力  
来源：**Rec 3**

定义安全光伏预测系数：

\[
f_{\tau|k}^{PV,RT,safe} = (1-m^{RT}_{PV})\cdot \hat{f}_{\tau|k}^{PV,RT}
\]

由于 \(m^{RT}_{PV}=0.15\)，即

\[
f_{\tau|k}^{PV,RT,safe} = 0.85 \cdot \hat{f}_{\tau|k}^{PV,RT}
\]

对应安全可用光伏功率：

\[
P_{\tau|k}^{PV,avail,RT}
=
f_{\tau|k}^{PV,RT,safe}\cdot \overline{P}^{PV}
\]

### 变化说明

- **之前**：直接使用 \(\hat{f}_\tau^{PV,RT}\)
- **之后**：统一按 85% 计入 RT 可用光伏

---

## 6. 实时约束条件

---

## 6.1 光伏约束

### 原约束 C1-RT：实时光伏功率平衡

原式：

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat{f}_\tau^{PV,RT}\cdot \overline{P}^{PV}
\]

### 修改后 C1-RT-S：带安全裕度的实时光伏约束  
来源：**Rec 3**

改为：

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
\le
P_{\tau|k}^{PV,avail,RT},
\quad \forall \tau \in \mathcal{H}(k)
\]

### 因果逻辑

报告给出明确动作：“add a 15% safety margin”。  
因此所有 RT 依赖 PV 可用量的调度基础都应建立在降额后的安全 PV 上，而非原始点预测上。

---

## 6.2 储能功率约束

以下约束**不变**：

\[
P_\tau^{dis,RT} \le u_\tau^{RT}\cdot \overline{P}^{dis}, \quad \forall \tau \in \mathcal{H}(k)
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\cdot \overline{P}^{ch}, \quad \forall \tau \in \mathcal{H}(k)
\]

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}| \le \Delta P^{ramp}, \quad \forall \tau \in \mathcal{H}(k),\ \tau\ge k+1
\]

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}| \le \Delta P^{ramp}, \quad \forall \tau \in \mathcal{H}(k),\ \tau\ge k+1
\]

其中，对窗口首时段 \(\tau=k\)，应以上一已执行时段的实际功率作为爬坡基准。  
这是 **Rec 4** 下滚动实现所必需的状态衔接说明。

---

## 6.3 SOC 约束

SOC 动态方程**形式不变**：

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT}) - P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\cdot \Delta t^{RT},
\quad \forall \tau \in \mathcal{H}(k)
\]

SOC 边界**不变**：

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max}, \quad \forall \tau \in \mathcal{H}(k)
\]

### 初始条件修改  
来源：**Rec 4**

原式：

\[
SOC_0^{RT}=SOC_{init}
\]

修改为滚动形式：

- 当 \(k=1\) 时：
  \[
  SOC_{k-1}^{RT}=SOC_{init}
  \]
- 当 \(k\ge 2\) 时：
  \[
  SOC_{k-1}^{RT}=SOC_{k-1}^{act}
  \]

即每次滚动优化都以**当前实际 SOC**作为初始状态。

### 因果逻辑

这正是 rolling recourse 的核心：状态随实际执行结果不断刷新，而不是全天固定在日初设定。

---

## 6.4 POI 约束

以下约束**不变**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline{P}^{POI}, \quad \forall \tau \in \mathcal{H}(k)
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline{P}^{POI,imp}, \quad \forall \tau \in \mathcal{H}(k)
\]

---

## 6.5 非负约束

以下约束**不变**：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT}\ge 0
\]

并新增：

\[
\delta_\tau^{short}\ge 0,\qquad \delta_\tau^{long}\ge 0
\]

---

## 6.6 新增：偏差分解约束  
来源：**Rec 1**

定义实时偏差：

\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
\]

采用正负分解：

\[
P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
=
\delta_\tau^{long}-\delta_\tau^{short},
\quad \forall \tau \in \mathcal{H}(k)
\]

其中：

- 若 \(P_\tau^{net,RT} > \widetilde{P}_{t(\tau)}^{DA}\)，则体现为超发 \(\delta_\tau^{long}\)
- 若 \(P_\tau^{net,RT} < \widetilde{P}_{t(\tau)}^{DA}\)，则体现为短缺 \(\delta_\tau^{short}\)

### 因果逻辑

报告要求：
- “add explicit deviation variables”
- “penalize RT shortfall more heavily than over-delivery”

因此必须把偏差显式拆成 short / long 两部分，以支持非对称惩罚。

---

## 7. 实时目标函数

### 原目标函数

原来为：

\[
\max Z^{RT}
=
\sum_{\tau=1}^{48}
\left[
\hat{\lambda}_\tau^{RT}\cdot (P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA})\cdot \Delta t^{RT}
-
C_\tau^{deg}
-
c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

### 修改后目标函数：非对称偏差风险最小化  
来源：**Rec 1**

在每次滚动窗口 \(\mathcal{H}(k)\) 上求解：

\[
\min Z_k^{RT,ref}
=
\sum_{\tau \in \mathcal{H}(k)}
\Bigg[
\pi^{short}\cdot \delta_\tau^{short}\cdot \Delta t^{RT}
+
\pi^{long}\cdot \delta_\tau^{long}\cdot \Delta t^{RT}
+
\frac{c^{deg}}{2}\cdot
\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\cdot \Delta t^{RT}
+
c^{curt}\cdot P_\tau^{curt,RT}\cdot \Delta t^{RT}
\Bigg]
\]

推荐初始参数：

\[
\pi^{short}=150\ \$/MWh,\qquad \pi^{long}=20\ \$/MWh
\]

### 变化说明

- **删除**：实时价格偏差结算项
  \[
  \hat{\lambda}_\tau^{RT}\cdot (P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA})\cdot \Delta t^{RT}
  \]
- **新增**：
  - 短缺偏差惩罚
  - 超发偏差惩罚
- **保留**：
  - 退化成本
  - 弃光成本

### 因果逻辑

这是报告最核心的结构修正：

- 原策略把无效 RT 价格预测当成可靠边际价值
- 导致实时调度追逐错误价格信号
- 修改后，实时优化目标从“套利最大化”转为“承诺跟踪保护”
- 且短缺惩罚远高于超发惩罚，体现：
  \[
  \pi^{short} \gg \pi^{long}
  \]
  从而优先避免“低于日前承诺”的高成本风险

### 预期效果

- 明显降低高价时段的短缺暴露
- 减少无效价格驱动的高频充放电
- 提高 SOC 资源对承诺履约的服务能力

---

# 四、滚动执行流程（完整决策逻辑）

---

## Step 1：日前阶段（D-1 11:00 前）

使用输入：

- \(\hat{f}_t^{PV,DA}\)
- \(SOC_{init}\)
- 系统参数、POI 参数、成本参数

求解：

\[
\min Z^{DA}_{ref}
\]

满足：

- 鲁棒日前 PV 可用约束
- must-offer 约束（基于鲁棒 PV）
- 储能功率/SOC/POI/非负约束
- 日前承诺平滑约束

输出：

\[
\widetilde{P}_t^{DA}=P_t^{net,DA*},\quad \forall t=1,\dots,24
\]

---

## Step 2：实时阶段（运行日内滚动执行）

对每个实时时段 \(k=1,2,\dots,48\)：

### 2.1 读取当前信息

- 当前实际 SOC：\(SOC_{k-1}^{act}\)
- 上一步实际执行功率（用于 ramp 初值）
- 日前承诺：\(\widetilde{P}_{t(\tau)}^{DA}\)
- 最新 RT 光伏预测轨迹：
  \[
  \hat{f}_{\tau|k}^{PV,RT},\quad \tau \in \mathcal{H}(k)
  \]

### 2.2 构造安全光伏输入  
来源：**Rec 3**

\[
f_{\tau|k}^{PV,RT,safe}=0.85\cdot \hat{f}_{\tau|k}^{PV,RT}
\]

\[
P_{\tau|k}^{PV,avail,RT}=f_{\tau|k}^{PV,RT,safe}\cdot \overline{P}^{PV}
\]

### 2.3 在窗口 \(\mathcal{H}(k)\) 上求解

\[
\min Z_k^{RT,ref}
\]

满足：

- 安全光伏约束
- 储能功率/爬坡/SOC/POI/非负约束
- 偏差分解约束
- 当前实际 SOC 初始条件

### 2.4 仅执行当前时段 \(k\) 的最优动作

实施：

\[
P_k^{dis,RT*},\ P_k^{ch,RT*},\ P_k^{PV,RT*},\ P_k^{PV2B,RT*},\ P_k^{curt,RT*}
\]

### 2.5 进入下一时段并重复

这一步正是 **Rec 4** 的“implement only the first control action”。

---

# 五、与原策略的逐项对比说明

---

## 修改 1：移除价格套利目标，改为承诺保护目标  
**来源：Rec 1**

### 原逻辑
- Stage 1 用 \(\hat{\lambda}_t^{DA}\) 最大化日前收入
- Stage 2 用 \(\hat{\lambda}_\tau^{RT}\) 最大化实时偏差收益

### 新逻辑
- Stage 1 不再使用 \(\hat{\lambda}_t^{DA}\)，改为最小化：
  - 弃光成本
  - 储能退化成本
  - 日前净注入平滑成本
- Stage 2 不再使用 \(\hat{\lambda}_\tau^{RT}\)，改为最小化：
  - 短缺偏差惩罚
  - 超发偏差惩罚
  - 储能退化成本
  - 弃光成本

### 为什么改
因为报告明确把 `lambda_DA` 与 `lambda_RT` 判为 **INVALID**。  
继续让它们驱动优化，会把错误价格信号直接传导为错误充放电与承诺决策。

### 预期效果
- 降低投机性套利
- 降低短缺风险
- 调度更稳健

---

## 修改 2：日前 PV 约束改为鲁棒/区间式  
**来源：Rec 2**

### 原逻辑
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat{f}_t^{PV,DA}\overline{P}^{PV}
\]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge \alpha \hat{f}_t^{PV,DA}\overline{P}^{PV}
\]

### 新逻辑
\[
f_t^{PV,DA,rob}=\max(0,\hat{f}_t^{PV,DA}-0.08)
\]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
\le f_t^{PV,DA,rob}\overline{P}^{PV}
\]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge \alpha f_t^{PV,DA,rob}\overline{P}^{PV}
\]

### 为什么改
原始 DA PV 点预测被判定为 **INVALID**，不能再作为硬等式和 must-offer 阈值基础。

### 预期效果
- 降低 DA 过度承诺
- 降低 RT 被迫补缺的概率
- 缓解电池放空压力

---

## 修改 3：实时 PV 统一增加 15% 安全裕度  
**来源：Rec 3**

### 原逻辑
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat{f}_\tau^{PV,RT}\overline{P}^{PV}
\]

### 新逻辑
\[
f_{\tau|k}^{PV,RT,safe}=0.85\hat{f}_{\tau|k}^{PV,RT}
\]
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
\le
0.85\hat{f}_{\tau|k}^{PV,RT}\overline{P}^{PV}
\]

### 为什么改
RT PV 虽优于 DA PV，但仍被判为 **UNRELIABLE**，且报告明确建议“add a 15% safety margin”。

### 预期效果
- 降低 RT 调度对 PV 的高估依赖
- 改善 SOC 稳定性
- 为日前承诺跟踪留缓冲

---

## 修改 4：实时阶段改为滚动优化  
**来源：Rec 4**

### 原逻辑
- 运行日开始时
- 一次性求解全日 48 个时段
- 后续不更新

### 新逻辑
- 每个 RT 时段 \(k\)：
  - 更新当前状态与短期预测
  - 在 \(\mathcal{H}(k)\) 上重新优化
  - 仅执行第一个动作

### 为什么改
报告指出 forecast error 存在 serial correlation。  
因此早期误差会携带后续修正信息，必须通过 rolling recourse 利用。

### 预期效果
- 减少 stale forecast 造成的后续失真
- 缓解晚间 SOC 卡边界与 ramp 压力
- 提升实时履约稳定性

---

# 六、修改后完整模型摘要

---

## Stage 1：日前优化

### 目标
\[
\min Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
c^{curt}P_t^{curt,DA}\Delta t^{DA}
+
\frac{c^{deg,DA}}{2}(P_t^{dis,DA}+P_t^{ch,DA}+P_t^{PV2B,DA})\Delta t^{DA}
\right]
+
\sum_{t=2}^{24}c^{sm,DA}s_t^{DA}
\]

### 核心约束
\[
f_t^{PV,DA,rob}=\max(0,\hat{f}_t^{PV,DA}-m_{PV}^{DA}),\quad m_{PV}^{DA}=0.08
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}\le f_t^{PV,DA,rob}\overline{P}^{PV}
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha f_t^{PV,DA,rob}\overline{P}^{PV}
\]

其余储能、SOC、POI、非负约束**不变**，并新增净注入平滑约束。

### 输出
\[
\widetilde{P}_t^{DA}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*}
\]

---

## Stage 2：实时滚动优化

### 每个滚动窗口的目标
\[
\min Z_k^{RT,ref}
=
\sum_{\tau \in \mathcal{H}(k)}
\left[
\pi^{short}\delta_\tau^{short}\Delta t^{RT}
+
\pi^{long}\delta_\tau^{long}\Delta t^{RT}
+
\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
+
c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

其中

\[
\pi^{short}=150,\qquad \pi^{long}=20
\]

### 核心约束
\[
f_{\tau|k}^{PV,RT,safe}=0.85\hat{f}_{\tau|k}^{PV,RT}
\]

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
\le
f_{\tau|k}^{PV,RT,safe}\overline{P}^{PV}
\]

\[
P_\tau^{net,RT}-\widetilde{P}_{t(\tau)}^{DA}
=
\delta_\tau^{long}-\delta_\tau^{short}
\]

其余储能、爬坡、SOC、POI、非负约束**不变**，但初始 SOC 改为当前实际 SOC，求解方式改为滚动窗口。

---

# 七、最终结论

本次 refined strategy 严格对应 4 条建议，且仅做必要修改：

1. **Rec 1**：移除 DA/RT 价格套利项，改为承诺保护型目标  
2. **Rec 2**：DA PV 约束改为鲁棒下包络约束，must-offer 也基于鲁棒 PV  
3. **Rec 3**：RT PV 统一施加 15% 安全裕度  
4. **Rec 4**：RT 从全日一次性优化改为滚动时域优化

未被建议修改的储能物理约束、SOC 动力学、POI 上下限、非负性等部分均**保持不变**。

如果你愿意，我下一步可以把上述内容再整理成一版更适合论文/技术文档的正式章节格式，例如：
- “修改前/修改后”对照表
- “完整数学模型”规范排版版
- “适合直接放到方案书中的文字版”