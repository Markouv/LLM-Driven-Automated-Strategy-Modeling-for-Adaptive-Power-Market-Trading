以下给出**严格依据改进建议 Rec 1–Rec 4**得到的 refined strategy。  
我将按“**改什么 / 不改什么 / 来源 recommendation ID / 原因与效果**”来描述，并保持原有两阶段框架完整可执行。  
**不输出任何代码**。

---

# 储能+光伏参与 PJM 日前市场与实时市场的两次优化模型（改进版）

## 总体说明

### 保持不变的部分
- **两阶段结构保持不变**：  
  - **Stage 1**：D-1 日 11:00 前完成日前优化；
  - **Stage 2**：运行过程中进行实时优化。
- **Stage 1 输出日前净注入承诺**  
  \[
  \widetilde{P}_t^{DA}
  \]
  并作为 Stage 2 的已知输入参数，这一点**不变**。
- **储能物理约束、SOC 约束、POI 约束、弃光变量、光伏直充储能变量等核心资产模型均保留**，除 recommendations 明确要求调整的部分外均**unchanged**。

### 核心修改概览
- **[Rec 1]** 删除 Stage 1 中基于 \(\hat{\lambda}_t^{DA}\) 的价格套利目标，改为**deliverability-first**（可交付优先）目标。
- **[Rec 2]** 将 Stage 1 的 DA 光伏约束从“点预测等式+原始预测下限”改为“**鲁棒区间约束**”。
- **[Rec 3]** 将 Stage 2 从“运行日开始时全天一次性求解”改为“**滚动时域优化**”，并删除基于 \(\hat{\lambda}_\tau^{RT}\) 的实时套利项，改为**偏差风险惩罚**。
- **[Rec 4]** 若保留日前 must-offer 下限表达，则将固定 \(\alpha\) 改为**偏差修正后的有效系数**
  \[
  \alpha_t^{eff}
  \]
  作为 C2-DA 的快速缓释修正。

---

# 第一部分：Stage 1 日前市场投标决策模型（改进版）

---

## 1. Stage 1 符号定义

## 1.1 集合与下标
**unchanged**

\[
\mathcal{T}^{DA}=\{1,2,\dots,24\},\quad t\in\mathcal{T}^{DA}
\]

---

## 1.2 已知参数（输入数据）

### 1.2.1 保持不变的参数
以下参数 **unchanged**：
- 储能参数  
  \(\overline{P}^{dis},\overline{P}^{ch},E_{max},SOC_{min},SOC_{max},SOC_{init},\eta^{ch},\eta^{dis}\)
- 光伏参数  
  \(\overline{P}^{PV},\hat{f}_t^{PV,DA},c^{curt}\)
- POI 参数  
  \(\overline{P}^{POI},\overline{P}^{POI,imp}\)
- 时间参数  
  \(\Delta t^{DA}=1\)

### 1.2.2 调整和新增参数

#### A. 保留但不再用于优化的参数
- \(\hat{\lambda}_t^{DA}\)：日前 LMP 预测  
  **修改说明**：由优化输入改为**仅用于事后分析（ex-post analytics）**，**不再进入 Stage 1 目标函数**。  
  **来源：Rec 1**

#### B. 新增可交付性权重参数
- \(w^{del} >0\)：日前可交付净注入奖励权重，推荐初值  
  \[
  w^{del}=1.0
  \]
  单位可理解为 \$/MWh 的内部排序权重。  
  **来源：Rec 1**

#### C. 新增 DA 光伏鲁棒裕度参数
- \(m^{PV}\)：日前光伏鲁棒安全裕度，推荐初值  
  \[
  m^{PV}=0.08
  \]
  对应报告建议采用 RMSE 水平。  
  **来源：Rec 2**

#### D. 新增鲁棒光伏可用系数
定义
\[
f_t^{PV,rob}=\max\left(0,\hat{f}_t^{PV,DA}-m^{PV}\right),\quad \forall t
\]
表示日前阶段用于可交付性约束的保守光伏可用系数。  
**来源：Rec 2**

#### E. 新增/替换 must-offer 修正参数
若保留 must-offer 下限，则引入：

- \(\alpha_0\)：原始基础 must-offer 系数（对应原模型中的 \(\alpha\)）
- \(\delta^{PV}\)：DA 光伏预测偏差修正因子
- \(\alpha_{floor}\)：\(\alpha_t^{eff}\) 的下限，推荐初值  
  \[
  \alpha_{floor}=0.75
  \]
- 有效 must-offer 系数：
  \[
  \alpha_t^{eff}=\max\left(\alpha_{floor},\alpha_0(1-\delta^{PV})\right)
  \]
  若采用统一标量，也可写作 \(\alpha^{eff}\)。  
  推荐近端取值区间：
  \[
  \alpha^{eff}\in [0.80,0.90]
  \]
  **来源：Rec 4**

> 说明：Rec 2 明确指出“若必须保留下限表达，应作用于 robust baseline 而非 raw forecast”。因此在 refined model 中，若保留 C2-DA，则其右端基于 \(f_t^{PV,rob}\) 而不是 \(\hat f_t^{PV,DA}\)。  
> **来源：Rec 2 + Rec 4**

---

## 1.3 决策变量
以下变量 **unchanged**：
\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

取值范围也 **unchanged**。

---

## 1.4 中间变量

### 保持不变
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]
**unchanged**

### 修改原“总可用光伏”表达的使用方式
原定义：
\[
P_t^{PV,total,DA}=\hat f_t^{PV,DA}\overline P^{PV}
\]
这个原始预测上界表达仍可保留作为辅助量，但在 refined model 中新增：

\[
P_t^{PV,rob,DA}=f_t^{PV,rob}\overline P^{PV}
=\max(0,\hat f_t^{PV,DA}-m^{PV})\overline P^{PV}
\]

其中：
- \( \hat f_t^{PV,DA}\overline P^{PV} \) 用于**宽上界**；
- \( P_t^{PV,rob,DA} \) 用于**保守可交付上界**及修正后的 must-offer 下限。  
**来源：Rec 2**

---

## 2. Stage 1 约束条件（改进版）

---

## 2.1 光伏相关约束

### 变更 1：替换原 C1-DA 等式约束
**原约束 C1-DA：**
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA}\overline P^{PV}
\]

**改进后：**
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
\le
\hat f_t^{PV,DA}\overline P^{PV},
\quad \forall t\in\mathcal T^{DA}
\]
**来源：Rec 2**

### 变更 2：新增鲁棒光伏可交付上界
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\le
f_t^{PV,rob}\overline P^{PV},
\quad \forall t\in\mathcal T^{DA}
\]
等价写为
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\le
P_t^{PV,rob,DA},
\quad \forall t
\]
**来源：Rec 2**

### 变更 3：保留 must-offer 表达，但作用于 robust baseline 且使用 \(\alpha_t^{eff}\)
原约束 C2-DA：
\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha\hat f_t^{PV,DA}\overline P^{PV}
\]

根据 Rec 2 与 Rec 4， refined 形式改为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha_t^{eff}\, f_t^{PV,rob}\overline P^{PV},
\quad \forall t\in\mathcal T^{DA}
\]
其中
\[
\alpha_t^{eff}=\max(\alpha_{floor},\alpha_0(1-\delta^{PV}))
\]
**来源：Rec 2 + Rec 4**

> 解释：  
> - Rec 2 要求“若保留下限，必须基于 robust baseline 而非原始点预测”；  
> - Rec 4 要求对 \(\alpha\) 做 bias-correction。  
> 因此 refined model 中 C2-DA 不是删除，而是**改为对 robust baseline 的修正下限**。

---

## 2.2 储能功率约束
以下约束 **unchanged**：

\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis},\quad \forall t
\]

\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch},\quad \forall t
\]

---

## 2.3 储能 SOC 约束
以下约束 **unchanged**：

\[
SOC_t^{DA}
=
SOC_{t-1}^{DA}
+
\frac{
\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})
-
P_t^{dis,DA}/\eta^{dis}
}{E_{max}}\Delta t^{DA},
\quad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

---

## 2.4 POI 约束
以下约束 **unchanged**：

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI},\quad \forall t
\]

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\quad \forall t
\]

---

## 2.5 非负约束
**unchanged**

\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA}\ge 0,\quad \forall t
\]

---

## 3. Stage 1 目标函数（改进版）

### 原目标
原模型为：
\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_t^{DA}P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\right]
\]

### 改进目标
根据 **Rec 1**，删除 \(\hat\lambda_t^{DA}\) 驱动的套利目标，改为**可交付优先**目标：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
w^{del} \cdot P_t^{net,DA}\cdot \Delta t^{DA}
-
c^{curt} \cdot P_t^{curt,DA}\cdot \Delta t^{DA}
\right]
\]

其中
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

**来源：Rec 1**

### 经济含义
- 第一项不再试图依据无效的日前价格预测进行时序套利排序；
- 而是鼓励在**鲁棒 PV 可用性、储能 SOC、POI 限额**约束下形成**物理上更可交付**的日前净注入承诺；
- 第二项弃光惩罚 **unchanged**。

---

## 4. Stage 1 输出
**unchanged**

求解后，传递给 Stage 2 的日前净注入承诺定义仍为：

\[
\boxed{
\widetilde P_t^{DA}
:=
P_t^{net,DA*}
=
P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},
\quad \forall t\in\mathcal T^{DA}
}
\]

---

## 5. Stage 1 改动对比总结

### 与原模型相比，变化如下

#### [Rec 1] 删除 DA 价格套利项
- **之前**：\(\hat\lambda_t^{DA}\) 直接决定日前充放电与净注入强度；
- **之后**：\(\hat\lambda_t^{DA}\) 不再参与优化，只保留用于事后分析。  
- **预期效果**：减少因无效 DA 价格预测导致的激进承诺和后续 RT 回补风险。

#### [Rec 2] 将 DA 光伏点预测硬等式改为鲁棒区间约束
- **之前**：  
  C1-DA 用原始点预测构造硬等式；  
  C2-DA 用原始点预测构造下限；
- **之后**：  
  先用
  \[
  f_t^{PV,rob}=\max(0,\hat f_t^{PV,DA}-m^{PV})
  \]
  构造保守可交付基线，再分别施加上界/下限。  
- **预期效果**：缓解 DA PV 预测正偏差和重尾误差带来的过承诺。

#### [Rec 4] 对 \(\alpha\) 做偏差修正
- **之前**：固定 \(\alpha\)；
- **之后**：使用
  \[
  \alpha_t^{eff}=\max(\alpha_{floor},\alpha_0(1-\delta^{PV}))
  \]
  并且作用在 robust baseline 上。  
- **预期效果**：降低 must-offer 下限过高而导致的短缺风险。

---

# 第二部分：Stage 2 实时市场调度模型（改进版）

---

## 1. Stage 2 总体框架修改

### 原框架
原模型在运行日开始时，基于全天 48 个半小时预测，一次性完成全日 RT 优化。

### 改进框架
根据 **Rec 3**，改为**滚动时域优化（rolling horizon control）**：

- 在每个实时决策时点 \(k\) 重新求解一次；
- 每次求解覆盖未来 \(H\) 个 RT 时段；
- 仅执行当前时段 \(k\) 的决策；
- 下一时段更新状态 \(SOC_k\)、更新滚动预测后再求解。

设：
- \(\mathcal T^{RT}=\{1,2,\dots,48\}\)
- 当前滚动时点为 \(k\in\mathcal T^{RT}\)
- 滚动窗口长度为 \(H\)，推荐：
  \[
  H=6
  \]
  即 3 小时。  
  **来源：Rec 3**

定义当前优化窗口：
\[
\mathcal H(k)=\{\tau\mid \tau=k,k+1,\dots,\min(k+H-1,48)\}
\]

---

## 2. Stage 2 符号定义

## 2.1 集合与下标

保留：
\[
\mathcal T^{RT}=\{1,2,\dots,48\},\quad
\mathcal T^{DA}=\{1,2,\dots,24\}
\]
\[
t(\tau)=\left\lceil \frac{\tau}{2}\right\rceil
\]

新增：
- \(k\)：当前滚动优化起点；
- \(\mathcal H(k)\)：当前滚动求解窗口。  
**来源：Rec 3**

---

## 2.2 已知参数

### 保持不变的参数
以下参数 **unchanged**：
- \(\widetilde P_t^{DA}\)
- 储能参数  
  \(\overline P^{dis},\overline P^{ch},E_{max},SOC_{min},SOC_{max},\eta^{ch},\eta^{dis},c^{deg},\Delta P^{ramp}\)
- 光伏参数  
  \(\overline P^{PV},\hat f_\tau^{PV,RT},c^{curt}\)
- POI 参数  
  \(\overline P^{POI},\overline P^{POI,imp}\)
- 时间参数  
  \(\Delta t^{RT}=0.5\)

### 修改参数使用方式
- \(\hat\lambda_\tau^{RT}\)：实时 LMP 预测  
  **修改说明**：不再进入 RT 优化目标，仅保留用于**事后收益分析**。  
  **来源：Rec 3**

### 新增参数
- \(H\)：滚动时域长度，推荐
  \[
  H=6
  \]
- \(c^-\)：负偏差惩罚系数，推荐
  \[
  c^- = 30\ \$/\text{MWh}
  \]
- \(c^+\)：正偏差惩罚系数，推荐
  \[
  c^+ = 5\ \$/\text{MWh}
  \]
并要求
\[
c^- > c^+
\]
以体现“少发/缺口”比“多发/超发”更有害。  
**来源：Rec 3**

---

## 2.3 决策变量

### 保持不变的变量
在每个滚动窗口 \(\mathcal H(k)\) 内，决策变量为：

\[
P_\tau^{dis,RT},\ 
P_\tau^{ch,RT},\ 
SOC_\tau^{RT},\ 
P_\tau^{PV,RT},\ 
P_\tau^{PV2B,RT},\ 
P_\tau^{curt,RT},\ 
u_\tau^{RT}
\quad \forall \tau\in\mathcal H(k)
\]

这些变量定义 **unchanged**。

### 新增偏差分解变量
根据 **Rec 3**，引入：

\[
dev_\tau^+ \ge 0,\quad dev_\tau^- \ge 0,\quad \forall \tau\in\mathcal H(k)
\]

并定义净偏差满足：
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
dev_\tau^+ - dev_\tau^-
\]

其中：
- \(dev_\tau^+\)：正偏差（相对日前承诺的超发）；
- \(dev_\tau^-\)：负偏差（相对日前承诺的少发/短缺）。  
**来源：Rec 3**

---

## 2.4 中间变量

### 保持不变
\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]
**unchanged**

\[
P_\tau^{PV,total,RT}=\hat f_\tau^{PV,RT}\overline P^{PV}
\]
**unchanged**

### 替换原偏差收入表达
原模型中的
\[
R_\tau^{energy,RT}
=
\hat\lambda_\tau^{RT}\left(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}\right)\Delta t^{RT}
\]
在 refined optimization 中**不再作为目标项**。  
改为使用偏差分解变量 \(dev_\tau^+,dev_\tau^-\) 来度量偏差风险。  
**来源：Rec 3**

---

## 3. Stage 2 约束条件（改进版）

以下所有约束均在当前滚动窗口 \(\tau\in\mathcal H(k)\) 上成立。

---

## 3.1 光伏功率平衡约束
该部分 **unchanged**：

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\overline P^{PV},
\quad \forall \tau\in\mathcal H(k)
\]

---

## 3.2 储能功率约束
以下约束 **unchanged**：

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis},\quad \forall \tau\in\mathcal H(k)
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau\in\mathcal H(k)
\]

\[
\left|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}\right|\le \Delta P^{ramp},\quad \forall \tau\in\mathcal H(k),\ \tau\ge k+1
\]

\[
\left|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}\right|\le \Delta P^{ramp},\quad \forall \tau\in\mathcal H(k),\ \tau\ge k+1
\]

> 注：在滚动求解中，\(\tau=k\) 时与前一时段的连接值来自已执行的实际上一时段状态/功率。  
> 这是 rolling-horizon 的状态传递要求。  
> **来源：Rec 3**

---

## 3.3 储能 SOC 约束
动态方程 **unchanged**：

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{
\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})
-
P_\tau^{dis,RT}/\eta^{dis}
}{E_{max}}\Delta t^{RT},
\quad \forall \tau\in\mathcal H(k)
\]

边界约束 **unchanged**：

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\quad \forall \tau\in\mathcal H(k)
\]

### 初始状态约束修改为滚动状态传递
原模型：
\[
SOC_0^{RT}=SOC_{init}
\]

改进后，在每个滚动时点 \(k\) 使用当前已知状态：
\[
SOC_{k-1}^{RT}=SOC_{k-1}^{obs}
\]
其中 \(SOC_{k-1}^{obs}\) 为上一已执行时段结束后的观测/更新状态。  
当 \(k=1\) 时，
\[
SOC_0^{RT}=SOC_{init}
\]
**来源：Rec 3**

---

## 3.4 POI 约束
以下约束 **unchanged**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\quad \forall \tau\in\mathcal H(k)
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\quad \forall \tau\in\mathcal H(k)
\]

---

## 3.5 偏差分解约束（新增）
根据 **Rec 3**，新增：

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
dev_\tau^+ - dev_\tau^-,
\quad \forall \tau\in\mathcal H(k)
\]

\[
dev_\tau^+\ge 0,\quad dev_\tau^-\ge 0,\quad \forall \tau\in\mathcal H(k)
\]

这组约束将实时偏差拆分为非负的正偏差与负偏差，以便在目标中施加不对称惩罚。  
**来源：Rec 3**

---

## 3.6 非负约束
原功率非负约束 **unchanged**：

\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT}\ge 0,\quad \forall \tau\in\mathcal H(k)
\]

并补充：
\[
dev_\tau^+,dev_\tau^-\ge 0,\quad \forall \tau\in\mathcal H(k)
\]

---

## 4. Stage 2 目标函数（改进版）

### 原目标
原模型目标为：
\[
\max
\sum_{\tau=1}^{48}
\left[
\hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
-\frac{c^{deg}}{2}(\cdots)\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

### 改进目标
根据 **Rec 3**，删除实时价格套利项，改为滚动窗口内的**偏差风险最小化 / 等价收益最大化**。  
可写成最大化负成本形式：

\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H(k)}
\left[
- c^- dev_\tau^- \Delta t^{RT}
- c^+ dev_\tau^+ \Delta t^{RT}
- \frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
- c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

等价地，也可写成最小化形式：

\[
\min
\sum_{\tau\in\mathcal H(k)}
\left[
c^- dev_\tau^- \Delta t^{RT}
+ c^+ dev_\tau^+ \Delta t^{RT}
+ \frac{c^{deg}}{2}\left(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\right)\Delta t^{RT}
+ c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]

其中要求
\[
c^- > c^+
\]
以体现负偏差风险更高。  
**来源：Rec 3**

### 经济含义
- 模型不再相信 \(\hat\lambda_\tau^{RT}\) 的价格排序；
- 储能调度改为优先控制对日前承诺的偏差风险，尤其严惩负偏差；
- 同时继续考虑电池退化成本和弃光成本；
- 这样可以避免在错误价格信号下过早耗尽 SOC 灵活性。

---

## 5. Stage 2 滚动执行流程（完整可执行）

根据 **Rec 3**，Stage 2 的完整执行逻辑为：

### Step 1：初始化
在 \(\tau=0\) 时已知
\[
SOC_0^{RT}=SOC_{init}
\]

### Step 2：对每个实时时点 \(k=1,2,\dots,48\)
1. 获取当前状态 \(SOC_{k-1}^{obs}\)；
2. 获取窗口 \(\mathcal H(k)\) 上的 RT 光伏预测 \(\hat f_\tau^{PV,RT}\)；
3. 以 \(\widetilde P_{t(\tau)}^{DA}\) 为固定基线；
4. 求解上述滚动窗口优化模型；
5. 仅执行当前时段 \(k\) 的最优决策：
   \[
   P_k^{dis,RT*},P_k^{ch,RT*},P_k^{PV,RT*},P_k^{PV2B,RT*},P_k^{curt,RT*}
   \]
6. 根据实际执行结果更新 \(SOC_k^{obs}\)；
7. \(k\leftarrow k+1\)，继续下一滚动窗口。

这使 Stage 2 在所有时段和所有滚动场景下均具备完整决策闭环。  
**来源：Rec 3**

---

# 第三部分：事后收益核算（与优化分离）

虽然 Rec 1 和 Rec 3 要求将 \(\hat\lambda^{DA}\)、\(\hat\lambda^{RT}\) 从优化目标中移除，但**市场事后收益核算逻辑不删除**，只是与优化求解分离。

---

## 1. 日前结算
日前实际财务承诺收入仍按市场机制核算：
\[
Revenue^{DA}
=
\sum_{t=1}^{24}
\lambda_t^{DA,real}\,\widetilde P_t^{DA}\,\Delta t^{DA}
\]

## 2. 实时偏差结算
实时偏差结算仍按实际实时价格核算：
\[
Revenue^{RT}
=
\sum_{\tau=1}^{48}
\lambda_\tau^{RT,real}\left(P_\tau^{net,real}-\widetilde P_{t(\tau)}^{DA}\right)\Delta t^{RT}
\]

## 3. 总收益
\[
Profit^{total}
=
Revenue^{DA}+Revenue^{RT}
-\sum_{\tau=1}^{48} C_\tau^{deg}
-\sum_{\tau=1}^{48} c^{curt}P_\tau^{curt,real}\Delta t^{RT}
\]

其中
\[
C_\tau^{deg}
=
\frac{c^{deg}}{2}\left(P_\tau^{dis,real}+P_\tau^{ch,real}+P_\tau^{PV2B,real}\right)\Delta t^{RT}
\]

> 说明：  
> 这里是**事后核算**，不是优化目标。  
> 这与 Rec 1、Rec 3 的要求一致：价格预测不再驱动决策，但真实市场收益仍需按 PJM 结算规则统计。

---

# 第四部分：完整 refined strategy 的数学汇总

---

## Stage 1：日前优化

### 目标函数
\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
w^{del}(P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA})\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\right]
\]
**来源：Rec 1**

### 约束
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
\le
\hat f_t^{PV,DA}\overline P^{PV},\quad \forall t
\]
**来源：Rec 2**

\[
f_t^{PV,rob}=\max(0,\hat f_t^{PV,DA}-m^{PV}),\quad \forall t
\]
**来源：Rec 2**

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\le
f_t^{PV,rob}\overline P^{PV},\quad \forall t
\]
**来源：Rec 2**

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha_t^{eff}f_t^{PV,rob}\overline P^{PV},\quad \forall t
\]
其中
\[
\alpha_t^{eff}=\max(\alpha_{floor},\alpha_0(1-\delta^{PV}))
\]
**来源：Rec 2 + Rec 4**

其余约束 **unchanged**：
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
\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA}\ge 0,\quad \forall t
\]

### 输出
\[
\widetilde P_t^{DA}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},\quad \forall t
\]

---

## Stage 2：实时滚动优化

对每个 \(k=1,\dots,48\)，在窗口 \(\mathcal H(k)\) 上求解：

### 目标函数
\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H(k)}
\left[
- c^- dev_\tau^- \Delta t^{RT}
- c^+ dev_\tau^+ \Delta t^{RT}
- \frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
- c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\right]
\]
**来源：Rec 3**

### 约束
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\overline P^{PV},\quad \forall \tau\in\mathcal H(k)
\]
**unchanged**

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis},\quad \forall \tau\in\mathcal H(k)
\]
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau\in\mathcal H(k)
\]
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\quad \forall \tau\in\mathcal H(k),\tau\ge k+1
\]
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},\quad \forall \tau\in\mathcal H(k),\tau\ge k+1
\]
**unchanged except rolling application; source of framework change: Rec 3**

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},
\quad \forall \tau\in\mathcal H(k)
\]
\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\quad \forall \tau\in\mathcal H(k)
\]
\[
SOC_{k-1}^{RT}=SOC_{k-1}^{obs}
\]
当 \(k=1\) 时：
\[
SOC_0^{RT}=SOC_{init}
\]
**来源：Rec 3（滚动状态传递）**

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\quad \forall \tau\in\mathcal H(k)
\]
\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\quad \forall \tau\in\mathcal H(k)
\]
**unchanged**

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT},\quad \forall \tau\in\mathcal H(k)
\]

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
dev_\tau^+ - dev_\tau^-,
\quad \forall \tau\in\mathcal H(k)
\]
\[
dev_\tau^+\ge 0,\quad dev_\tau^-\ge 0,\quad \forall \tau\in\mathcal H(k)
\]
**来源：Rec 3**

\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT}\ge 0,\quad \forall \tau\in\mathcal H(k)
\]

---

# 第五部分：按 recommendation ID 的可追溯说明

## [Rec 1] Remove the day-ahead price-arbitrage objective
### 为什么改
DA 价格预测 \(\hat\lambda_t^{DA}\) 被判定为 **INVALID**，继续用于目标函数会放大错误价格信号，导致日前承诺过激。

### 改了什么
将 Stage 1 目标中的
\[
\hat\lambda_t^{DA}P_t^{net,DA}
\]
替换为
\[
w^{del}P_t^{net,DA}
\]

### 预期效果
使日前承诺由物理可交付性主导，而不是由失真的价格预测主导，降低 RT 高价回补尾部损失。

---

## [Rec 2] Replace point-forecast-based DA PV thresholds with robust interval-based PV constraints
### 为什么改
DA 光伏点预测存在正偏差和重尾风险，不能直接作为 C1-DA/C2-DA 的可靠阈值。

### 改了什么
1. 将原 C1-DA 从等式改为上界：
   \[
   P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}\le \hat f_t^{PV,DA}\overline P^{PV}
   \]
2. 新增鲁棒光伏基线：
   \[
   f_t^{PV,rob}=\max(0,\hat f_t^{PV,DA}-m^{PV})
   \]
3. 新增保守可交付上界：
   \[
   P_t^{PV,DA}+P_t^{PV2B,DA}\le f_t^{PV,rob}\overline P^{PV}
   \]

### 预期效果
减少光伏可用量被高估时对日前可行域的上移，降低过承诺概率。

---

## [Rec 3] Replace full-day RT optimization with rolling-horizon control and remove forecast-price arbitrage from RT dispatch
### 为什么改
RT 价格预测 \(\hat\lambda_\tau^{RT}\) 无效，且全日一次性优化会把日初错误传播到全日 SOC 轨迹。

### 改了什么
1. Stage 2 从全日一次性求解改为滚动时域求解；
2. 删除 RT 目标中的
   \[
   \hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})
   \]
3. 新增偏差分解变量 \(dev_\tau^+,dev_\tau^-\)；
4. 用不对称偏差惩罚替代价格套利收益。

### 预期效果
保留储能灵活性，减少在假套利机会下错误消耗 SOC，降低负偏差风险。

---

## [Rec 4] Bias-correct the DA must-offer coefficient \(\alpha\)
### 为什么改
固定 \(\alpha\) 会把 DA 光伏正偏差直接传递到 must-offer 下限。

### 改了什么
将固定 \(\alpha\) 替换为：
\[
\alpha_t^{eff}=\max(\alpha_{floor},\alpha_0(1-\delta^{PV}))
\]
并使 must-offer 作用在 robust baseline 上：
\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha_t^{eff}f_t^{PV,rob}\overline P^{PV}
\]

### 预期效果
进一步降低 must-offer 约束在偏高水平上绑定的概率，缓解 RT 缺口压力。

---

# 第六部分：最终 refined strategy 的自然语言决策逻辑

1. **日前阶段**不再尝试依据 DA 价格预测做套利，而是优先形成**物理上可交付、对光伏预测误差更稳健**的净注入承诺。  
2. 光伏日前可用量不再被硬性等同于点预测值，而是通过“原始预测上界 + 鲁棒可交付基线”双层约束控制。  
3. 如果需要保留 must-offer 下限，则下限不再直接基于原始 PV 预测，而是基于经裕度修正后的鲁棒 PV 基线，并采用偏差修正后的 \(\alpha_t^{eff}\)。  
4. **实时阶段**不再在日初锁定全日电池策略，而是在每个实时时点基于更新状态和短期预测进行**滚动优化**。  
5. 实时调度目标不再追逐不可靠的 RT 价格套利，而是优先**控制相对日前承诺的偏差风险**，尤其避免负偏差；同时兼顾电池退化成本与弃光成本。  
6. 整体上，策略从“基于无效价格预测的套利型两阶段模型”转为“**日前稳健可交付 + 实时滚动偏差风险管理**”的两阶段模型。

如果你需要，我可以下一步把以上内容整理成一版**论文/报告风格的正式模型描述**，或者进一步做成**“修改前 vs 修改后”对照表**。