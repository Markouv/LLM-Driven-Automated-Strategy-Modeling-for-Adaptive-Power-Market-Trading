以下给出**基于改进建议报告、且与推荐 ID 严格一一对应**的 refined strategy。  
我只修改报告明确要求修改的部分；**未被建议修改的逻辑一律标记为“unchanged”**。  
同时保留原策略的两阶段框架：**Stage 1 仍是日前优化，Stage 2 仍是实时优化**；但按照建议 **R5**，Stage 2 从“运行日开始时全天一次性求解”调整为**滚动优化**。

---

# 一、 refined strategy 总体结构

## 1.1 保持不变的总体框架（unchanged）
- 仍采用 **PJM DA/RT 两阶段优化框架**。
- **Stage 1**：在 D-1 日 11:00 前完成日前投标优化。
- **Stage 1 输出**：日前净注入承诺
  \[
  \widetilde{P}_t^{DA},\quad t\in\mathcal T^{DA}
  \]
  并作为 Stage 2 的已知输入。
- **光伏+储能联合建模、SOC 动态、POI 约束、弃光成本、退化成本、日前与实时结算逻辑的基本形式**均保留。

## 1.2 按建议报告引入的核心变化
- **R6**：在进入 Stage 1 和 Stage 2 优化前，对价格和光伏预测做**显式偏差修正**。
- **R1**：将 Stage 1 的目标从“依赖无效 DA 电价预测的确定性套利最大化”改为“**稳健承诺目标**”：  
  使用**偏差修正后的 DA 电价**再加**收缩系数**，并加入**日前承诺风险惩罚项**。
- **R2**：对 Stage 1 的充电约束 **C4-DA** 加入**充电安全裕度**。
- **R3**：对 Stage 1 的放电与外送承诺引入**可交付性备用（deliverability reserve）**。
- **R4**：将 Stage 1 的 PV 可用量与内部 firm commitment 基线从原始点预测改为**稳健下包络（lower envelope）**。
- **R5**：将 Stage 2 目标从“投机性实时偏差套利”改为“**偏差风险控制**”，并将 Stage 2 改为**滚动时域优化**。

---

# 二、Stage 1：日前市场 refined optimization model

---

## 2.1 集合与下标

### 保持不变（unchanged）
\[
\mathcal T^{DA}=\{1,2,\dots,24\},\qquad t\in\mathcal T^{DA}
\]

---

## 2.2 Stage 1 参数定义

以下仅列出**新增或被修改使用方式的参数**；其余原参数若未提及则 **unchanged**。

### 2.2.1 原参数保留（unchanged）
以下参数定义与原模型一致，数值来源不变：
\[
\overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},
\ \eta^{ch},\ \eta^{dis},\ \overline P^{PV},\ c^{curt},\ \overline P^{POI},\ \overline P^{POI,imp},\ \Delta t^{DA}
\]

### 2.2.2 预测偏差修正参数（新增，来源：R6）
为在优化前修正系统性正偏差，引入：

\[
\lambda^{DA}_{bias} = 75.07 \quad (\$/MWh)
\]
\[
f^{PV,DA}_{bias}=0.05
\]

并定义**偏差修正后的预测输入**：

\[
\hat\lambda_t^{DA,corr}=\hat\lambda_t^{DA}-\lambda^{DA}_{bias},\qquad \forall t
\]
\[
\hat f_t^{PV,DA,corr}=\max\{0,\ \hat f_t^{PV,DA}-f^{PV,DA}_{bias}\},\qquad \forall t
\]

**修改原因与效果（R6）**：  
报告显示 DA 电价与 DA 光伏预测均存在系统性正偏差，若直接使用会使模型普遍过于激进。先做偏差修正，可在不改变框架的前提下，降低普遍高估导致的过度承诺。

---

### 2.2.3 DA 电价收缩参数（新增，来源：R1）
由于 DA 电价预测被评估为 **INVALID**，引入价格收缩系数：

\[
w^{DA}_{\lambda}\in[0,0.25]
\]

并定义**稳健有效 DA 价格系数**：

\[
\lambda_t^{DA,eff}=w^{DA}_{\lambda}\cdot \hat\lambda_t^{DA,corr},\qquad \forall t
\]

当预测质量仍为 INVALID 时，\(w^{DA}_{\lambda}\) 取接近 0 的小值，表示**弱化甚至近乎关闭 DA 套利驱动**。

**修改原因与效果（R1）**：  
原目标函数直接把无效的 DA 电价点预测当作可靠边际收益，导致过度追求外送、充电和放电。引入收缩后，DA 电价对承诺形成的驱动力显著下降，承诺将更多由“可交付性与稳健性”主导。

---

### 2.2.4 日前承诺风险惩罚参数（新增，来源：R1）
引入承诺风险惩罚系数：

\[
c^{commit}_{DA}\in[80,150]\quad (\$/MWh)
\]

并引入每小时日前承诺风险代理量参数/表达式所需的辅助结构，见后续变量定义。

**修改原因与效果（R1）**：  
报告明确要求将 Stage 1 从纯套利目标改为稳健承诺目标，因此需要对“过于激进的 DA 承诺”施加显式成本。

---

### 2.2.5 DA 充电安全裕度参数（新增，来源：R2）
引入每小时充电安全裕度：

\[
m_t^{ch}\ge 0,\qquad \forall t
\]

推荐校准方式为：
\[
m_t^{ch}=m^{ch,base}+m_t^{ch,peak}
\]
其中
\[
m^{ch,base}=0.10\cdot \overline P^{ch}
\]
\[
m_t^{ch,peak}\in\{0,\ 0.05\cdot \overline P^{ch}\}
\]
在报告建议的“高价/高风险小时”取额外裕度。

**修改原因与效果（R2）**：  
原模型默认可使用全部充电功率，导致 C4-DA 高频虚假绑定并扭曲 SOC 路径。引入裕度后，DA 计划保留一部分充电余量，提高后续可行性与稳健性。

---

### 2.2.6 DA 可交付性备用参数（新增，来源：R3）
引入每小时可交付性备用下限：

\[
\underline R_t^{DA}\ge 0,\qquad \forall t
\]

其建议校准为：
\[
\underline R_t^{DA}=R^{DA,base}+R_t^{DA,peak}
\]
其中
\[
R^{DA,base}=0.05\cdot \min\{\overline P^{dis},\overline P^{POI}\}
\]
\[
R_t^{DA,peak}\in[3,7]\ \text{MW}
\]

**修改原因与效果（R3）**：  
原模型默认放电能力和 POI 外送能力全部都可作为 firm DA commitment 使用，但报告指出这种外送/放电承诺在预测误差下并不 firm。加入 deliverability reserve 后，物理能力与 firm 承诺被显式区分。

---

### 2.2.7 DA 光伏稳健下包络参数（新增，来源：R4）
引入光伏下包络裕度：

\[
m^{PV,low}=0.05
\]

定义**稳健光伏可用系数**：

\[
\hat f_t^{PV,DA,rob}=\max\{0,\ \hat f_t^{PV,DA,corr}-m^{PV,low}\},\qquad \forall t
\]

由此得到**稳健 PV 可用功率**：

\[
P_t^{PV,firm,DA}=\hat f_t^{PV,DA,rob}\cdot \overline P^{PV},\qquad \forall t
\]

**修改原因与效果（R4）**：  
原模型把 DA PV 点预测直接作为 firm 基准，但报告指出其对阈值构造是 INVALID。改为 lower envelope 后，日前内部承诺只基于更可实现的 PV 份额。

---

### 2.2.8 软稳健惩罚参数（新增，来源：R4）
若采用软化的 firm PV 承诺逻辑，则引入：

\[
c^{PV,slack}_{DA}\in[50,100]\quad (\$/MWh)
\]

---

## 2.3 Stage 1 决策变量定义

### 2.3.1 原变量保留（unchanged）
\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

### 2.3.2 新增变量：DA 可交付性备用（来源：R3）
\[
R_t^{DA}\ge 0,\qquad \forall t
\]

含义：为日前放电和外送承诺保留的**可交付性备用容量**，用于隔离“物理极限”与“firm 承诺能力”。

---

### 2.3.3 新增变量：日前承诺风险代理量（来源：R1）
引入每小时承诺风险代理变量：

\[
Q_t^{risk,DA}\ge 0,\qquad \forall t
\]

其含义是：对日前净注入承诺中“超过稳健 PV firm 基线、且会增加未来兑现风险”的部分进行惩罚的代理量。

为保持模型完整可执行，定义为：

\[
Q_t^{risk,DA}\ge P_t^{net,DA}-P_t^{PV,firm,DA},\qquad \forall t
\]
\[
Q_t^{risk,DA}\ge 0,\qquad \forall t
\]

即
\[
Q_t^{risk,DA}=\max\{0,\ P_t^{net,DA}-P_t^{PV,firm,DA}\}
\]
在优化中由线性不等式表示。

**修改原因与效果（R1）**：  
这样可将“超出稳健 PV firm 基线的净注入承诺”视为风险暴露，并在目标函数中显式惩罚，抑制脆弱外送承诺。

---

### 2.3.4 新增变量：PV firm slack（可选软约束变量，来源：R4）
为使稳健 PV 内部承诺在极端小时具有可行性，引入软约束松弛变量：

\[
S_t^{PV,DA}\ge 0,\qquad \forall t
\]

---

## 2.4 Stage 1 中间变量

### 原定义修改如下
原来：
\[
P_t^{PV,total,DA}=\hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

修改为两层定义：

1. **偏差修正后的 PV 可用量**（来源：R6）  
\[
P_t^{PV,total,DA,corr}=\hat f_t^{PV,DA,corr}\cdot \overline P^{PV}
\]

2. **稳健 firm PV 可用量**（来源：R4）  
\[
P_t^{PV,firm,DA}=\hat f_t^{PV,DA,rob}\cdot \overline P^{PV}
\]

日前净注入定义**unchanged**：
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

---

## 2.5 Stage 1 约束条件

---

### 2.5.1 光伏功率平衡约束：修改（来源：R4 + R6）

#### 修改前
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

#### 修改后
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
P_t^{PV,total,DA,corr}
=
\hat f_t^{PV,DA,corr}\cdot \overline P^{PV},\qquad \forall t
\]

**变化说明**：  
- 结构仍是“PV 上网 + PV 充电 + 弃光 = 可用 PV”，**形式 unchanged**。  
- 唯一变化是右端不再使用原始点预测，而使用**偏差修正后的 PV 可用量**（R6）。  
- 这一步是输入修正；进一步的稳健承诺保护通过后续约束体现（R4）。

---

### 2.5.2 PJM 光伏必须报价规则：修改（来源：R4）

原来：
\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \cdot \hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

根据 R4，“保留市场规则表达，但将内部 firm commitment 建立在 robust lower envelope 上”。  
因此 refined 逻辑为：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+S_t^{PV,DA}
\ge \alpha \cdot P_t^{PV,firm,DA},
\qquad \forall t
\]

即

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+S_t^{PV,DA}
\ge
\alpha \cdot \hat f_t^{PV,DA,rob}\cdot \overline P^{PV},
\qquad \forall t
\]

并有
\[
S_t^{PV,DA}\ge 0,\qquad \forall t
\]

**变化说明**：  
- **修改原因（R4）**：原 must-offer 下限建立在无效 PV 点预测上，会把乐观 PV 当作 firm 基准。  
- **修改内容**：内部优化中的最低 PV 承诺改为基于 robust lower envelope；若为保持可行性，可允许少量 slack，并在目标中处罚。  
- **预期效果**：减少 DA PV 决策波动和因 PV 高估带来的不可交付承诺。

---

### 2.5.3 日前放电功率上限：修改为 reserve-aware（来源：R3）

#### 修改前
\[
P_t^{dis,DA}\le u_t^{DA}\cdot \overline P^{dis}
\]

#### 修改后
\[
P_t^{dis,DA}+R_t^{DA}\le u_t^{DA}\cdot \overline P^{dis},
\qquad \forall t
\]

并要求
\[
R_t^{DA}\ge \underline R_t^{DA},\qquad \forall t
\]

**变化说明**：  
- **R3 要求**在放电能力中预留一部分 headroom，不允许将全部放电物理极限都用于 DA 承诺。  
- 这样 DA 放电承诺只使用“扣除备用后”的可 firm 交付部分。

---

### 2.5.4 日前充电功率上限：加入安全裕度（来源：R2）

#### 修改前
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\cdot \overline P^{ch}
\]

#### 修改后
\[
P_t^{ch,DA}+P_t^{PV2B,DA}
\le
(1-u_t^{DA})\cdot (\overline P^{ch}-m_t^{ch}),
\qquad \forall t
\]

其中
\[
m_t^{ch}\ge 0,\qquad \forall t
\]

**变化说明**：  
- **R2** 仅要求对 C4-DA 加充电裕度，约束形式本身不删除。  
- 修改后 Stage 1 不再默认用满全部充电能力，从而降低 C4-DA 的错误高频绑定和后续 SOC 脆弱性。

---

### 2.5.5 日前 SOC 动态、边界、初值：unchanged
\[
SOC_t^{DA}=SOC_{t-1}^{DA}+
\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA},
\quad \forall t
\]

\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]

\[
SOC_0^{DA}=SOC_{init}
\]

---

### 2.5.6 日前 POI 正向注入限制：修改为 reserve-aware（来源：R3）

#### 修改前
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI}
\]

#### 修改后
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}+R_t^{DA}
\le \overline P^{POI},
\qquad \forall t
\]

**变化说明**：  
- **R3** 要求 export commitment 也要保留 deliverability reserve。  
- 这表示 POI 正向外送能力中有一部分被保留下来，不可在 DA 中全部承诺为 firm 出口。

---

### 2.5.7 日前 POI 反向取电限制：unchanged
\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\qquad \forall t
\]

报告没有建议修改该项，因此保持不变。

---

### 2.5.8 非负约束：更新
原有非负约束 **unchanged**，并扩展到新增变量：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA}\ge 0,\qquad \forall t
\]

\[
R_t^{DA}\ge 0,\quad Q_t^{risk,DA}\ge 0,\quad S_t^{PV,DA}\ge 0,\qquad \forall t
\]

\[
u_t^{DA}\in\{0,1\},\qquad \forall t
\]

---

### 2.5.9 日前承诺风险代理约束：新增（来源：R1）
为使风险惩罚可线性进入目标，加入：

\[
Q_t^{risk,DA}\ge P_t^{net,DA}-P_t^{PV,firm,DA},\qquad \forall t
\]
\[
Q_t^{risk,DA}\ge 0,\qquad \forall t
\]

这是对“超过 firm PV 基线的净注入承诺”的显式风险刻画。

---

## 2.6 Stage 1 目标函数：从确定性套利改为稳健承诺目标

---

### 2.6.1 修改前
\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_t^{DA}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\right]
\]

---

### 2.6.2 修改后（来源：R1，结合 R4、R6）
\[
\max Z^{DA,ref}
=
\sum_{t=1}^{24}
\Big[
\lambda_t^{DA,eff}\cdot P_t^{net,DA}\cdot \Delta t^{DA}
-c^{curt}P_t^{curt,DA}\cdot \Delta t^{DA}
-c_{DA}^{commit}\cdot Q_t^{risk,DA}\cdot \Delta t^{DA}
-c_{DA}^{PV,slack}\cdot S_t^{PV,DA}\cdot \Delta t^{DA}
\Big]
\]

其中
\[
\lambda_t^{DA,eff}=w_\lambda^{DA}\cdot (\hat\lambda_t^{DA}-\lambda^{DA}_{bias})
\]

若写成完全展开式：

\[
\max Z^{DA,ref}
=
\sum_{t=1}^{24}
\Big[
w_\lambda^{DA}\cdot (\hat\lambda_t^{DA}-\lambda^{DA}_{bias})
\cdot (P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA})\cdot \Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-c_{DA}^{commit}Q_t^{risk,DA}\Delta t^{DA}
-c_{DA}^{PV,slack}S_t^{PV,DA}\Delta t^{DA}
\Big]
\]

---

### 2.6.3 目标函数变化的逐项解释

#### 变化 1：原 DA 电价系数被“偏差修正 + 收缩”替代（R1 + R6）
- 以前：直接使用 \(\hat\lambda_t^{DA}\)
- 现在：使用
  \[
  \lambda_t^{DA,eff}=w_\lambda^{DA}(\hat\lambda_t^{DA}-75.07)
  \]
- **原因**：报告认定 DA 价格预测 unusable / INVALID。
- **效果**：显著降低错误价格信号对 DA 套利行为的驱动。

#### 变化 2：新增承诺风险惩罚项（R1）
\[
-c_{DA}^{commit}Q_t^{risk,DA}\Delta t^{DA}
\]
- **原因**：将“超出 firm renewable-led commitment 的部分”视为风险暴露。
- **效果**：抑制把储能和 POI 能力压到极限以换取脆弱 DA 收益。

#### 变化 3：新增 firm PV slack 惩罚（R4）
\[
-c_{DA}^{PV,slack}S_t^{PV,DA}\Delta t^{DA}
\]
- **原因**：若稳健 PV 下包络约束采用软形式，需要防止模型滥用 slack。
- **效果**：保持稳健约束的约束力，同时避免极端时段不可行。

#### 变化 4：弃光惩罚项 unchanged
\[
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
\]

---

## 2.7 Stage 1 输出：形式基本不变，含义更稳健

### 输出定义（unchanged in form）
\[
\boxed{
\widetilde P_t^{DA}:=P_t^{net,DA*}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},\qquad \forall t
}
\]

### 含义变化
- **形式不变**，仍然是 Stage 2 的已知常数输入。
- 但由于 **R1/R2/R3/R4/R6** 的联合修正，\(\widetilde P_t^{DA}\) 不再是强价格投机下的脆弱承诺，而是**偏向可交付、保守、可兑现**的日前承诺基线。

---

# 三、Stage 2：实时市场 refined optimization model

根据 **R5**，Stage 2 的核心修改有两点：

1. **目标函数**从“偏差套利最大化”改为“偏差风险控制优先，套利次之”；
2. **求解方式**从“运行日开始时全天一次性求解”改为“滚动时域优化”。

---

## 3.1 Stage 2 时间结构

### 修改前
- 运行日开始时，对全日 \(48\) 个 RT 时段一次性求解。

### 修改后（来源：R5）
- 在每个实时重优化时点 \(k\)，对未来长度为 \(H\) 的滚动窗口求解；
- 推荐
  \[
  H\in\{4,\dots,8\}
  \]
  即未来 \(4\sim 8\) 个 30 分钟时段；
- 执行第一个时段决策后，向前滚动一个 RT 间隔，再基于更新后的状态和预测重新求解。

### 说明
- 原集合 \(\mathcal T^{RT}=\{1,\dots,48\}\) 的全日定义**用于全日记账与承诺映射仍然保留**；
- 但单次优化求解域改为当前滚动窗口
  \[
  \mathcal H_k=\{k,k+1,\dots,\min(k+H-1,48)\}
  \]

---

## 3.2 Stage 2 参数定义

### 3.2.1 原参数保留（unchanged）
\[
\widetilde P_t^{DA},\ 
\overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},
\eta^{ch},\eta^{dis}, c^{deg}, \Delta P^{ramp},
\overline P^{PV}, c^{curt},\overline P^{POI},\overline P^{POI,imp},\Delta t^{RT}
\]

---

### 3.2.2 RT 预测偏差修正参数（新增，来源：R6）
引入：

\[
\lambda^{RT}_{bias}=21.16 \quad (\$/MWh)
\]
\[
f^{PV,RT}_{bias}=0.01
\]

并定义：

\[
\hat\lambda_\tau^{RT,corr}=\hat\lambda_\tau^{RT}-\lambda^{RT}_{bias},\qquad \forall \tau
\]
\[
\hat f_\tau^{PV,RT,corr}=\max\{0,\hat f_\tau^{PV,RT}-f^{PV,RT}_{bias}\},\qquad \forall \tau
\]

**原因与效果（R6）**：  
在 RT 中先去掉系统性高估，减少全局“过度多发/过度偏差套利”的平均冲动。

---

### 3.2.3 RT 价格权重参数（新增，来源：R5）
由于 RT 价格预测也被评为 INVALID，引入：

\[
w_\lambda^{RT}\in[0,0.2]
\]

定义有效 RT 价格系数：

\[
\lambda_\tau^{RT,eff}=w_\lambda^{RT}\cdot \hat\lambda_\tau^{RT,corr},\qquad \forall \tau
\]

---

### 3.2.4 偏差风险惩罚参数（新增，来源：R5）
引入：
\[
c^{dev,+}\in[10,20]\quad (\$/MWh)
\]
\[
c^{dev,-}\in[80,150]\quad (\$/MWh)
\]

其中：
- \(c^{dev,+}\)：正偏差（多发）惩罚；
- \(c^{dev,-}\)：负偏差（少发）惩罚，且**显著高于**正偏差惩罚，体现报告要求的**非对称风险控制**。

---

## 3.3 Stage 2 决策变量

### 3.3.1 原变量保留（unchanged）
\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT}
\]

### 3.3.2 新增偏差分解变量（来源：R5）
为把偏差风险显式区分为多发与少发，引入：

\[
\Delta P_\tau^{+}\ge 0,\qquad \Delta P_\tau^{-}\ge 0,\qquad \forall \tau
\]

并定义净偏差分解关系：

\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_\tau^{+}-\Delta P_\tau^{-},
\qquad \forall \tau
\]

其中
- \(\Delta P_\tau^{+}\)：正偏差，即 RT 净注入高于 DA 承诺；
- \(\Delta P_\tau^{-}\)：负偏差，即 RT 净注入低于 DA 承诺。

---

## 3.4 Stage 2 中间变量

### 净注入定义：unchanged
\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

### PV 可用量定义：修改（来源：R6）
原来：
\[
P_\tau^{PV,total,RT}=\hat f_\tau^{PV,RT}\cdot \overline P^{PV}
\]

修改为：
\[
P_\tau^{PV,total,RT,corr}=\hat f_\tau^{PV,RT,corr}\cdot \overline P^{PV}
\]

---

## 3.5 Stage 2 约束条件

---

### 3.5.1 实时光伏功率平衡：修改右端输入（来源：R6）

#### 修改前
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\cdot \overline P^{PV}
\]

#### 修改后
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
P_\tau^{PV,total,RT,corr}
=
\hat f_\tau^{PV,RT,corr}\cdot \overline P^{PV},
\qquad \forall \tau
\]

---

### 3.5.2 RT 放电功率上限：unchanged
\[
P_\tau^{dis,RT}\le u_\tau^{RT}\cdot \overline P^{dis},\qquad \forall \tau
\]

报告并未建议修改 RT 物理放电上限本身，只建议修改 RT 目标结构，因此该约束保持不变。

---

### 3.5.3 RT 充电功率上限：unchanged
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\cdot \overline P^{ch},\qquad \forall \tau
\]

---

### 3.5.4 RT 爬坡约束：unchanged
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\qquad \forall \tau\ge 2
\]
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},\qquad \forall \tau\ge 2
\]

---

### 3.5.5 RT SOC 动态、边界、初值：unchanged
\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},\qquad \forall \tau
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\qquad \forall \tau
\]

\[
SOC_0^{RT}=SOC_{init}
\]

在滚动优化中，当前窗口的初始 SOC 取上一个已执行时段后的实际/更新 SOC。

---

### 3.5.6 RT POI 正向/反向限制：unchanged
\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\qquad \forall \tau
\]
\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\qquad \forall \tau
\]

---

### 3.5.7 偏差分解约束：新增（来源：R5）
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_\tau^{+}-\Delta P_\tau^{-},
\qquad \forall \tau
\]

\[
\Delta P_\tau^{+}\ge 0,\qquad \Delta P_\tau^{-}\ge 0,\qquad \forall \tau
\]

**修改原因与效果（R5）**：  
原模型只通过单一偏差项进行套利，无法表达“少发的风险远大于多发”。引入正负偏差分解后，可在目标中设置非对称惩罚，优先控制负偏差风险。

---

### 3.5.8 非负约束：扩展
原有功率变量非负约束 **unchanged**，并新增：

\[
\Delta P_\tau^{+}\ge 0,\quad \Delta P_\tau^{-}\ge 0,\qquad \forall \tau
\]

---

## 3.6 Stage 2 目标函数：从投机性偏差套利改为偏差风险控制优先

---

### 3.6.1 修改前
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

---

### 3.6.2 修改后（来源：R5，结合 R6）
在每个滚动窗口 \(\mathcal H_k\) 内，求解：

\[
\max Z_k^{RT,ref}
=
\sum_{\tau\in\mathcal H_k}
\Big[
\lambda_\tau^{RT,eff}\cdot (\Delta P_\tau^{+}-\Delta P_\tau^{-})\cdot \Delta t^{RT}
-c^{dev,+}\Delta P_\tau^{+}\Delta t^{RT}
-c^{dev,-}\Delta P_\tau^{-}\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Big]
\]

其中
\[
\lambda_\tau^{RT,eff}=w_\lambda^{RT}\cdot (\hat\lambda_\tau^{RT}-\lambda_{bias}^{RT})
\]

若代回偏差分解关系，也可写为：

\[
\max Z_k^{RT,ref}
=
\sum_{\tau\in\mathcal H_k}
\Big[
w_\lambda^{RT}(\hat\lambda_\tau^{RT}-\lambda_{bias}^{RT})
\cdot (P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
-c^{dev,+}\Delta P_\tau^{+}\Delta t^{RT}
-c^{dev,-}\Delta P_\tau^{-}\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Big]
\]

---

### 3.6.3 目标函数变化解释

#### 变化 1：RT 价格套利权重被削弱（R5 + R6）
- 以前：直接使用 \(\hat\lambda_\tau^{RT}\)
- 现在：使用
  \[
  \lambda_\tau^{RT,eff}=w_\lambda^{RT}(\hat\lambda_\tau^{RT}-21.16)
  \]
  且 \(w_\lambda^{RT}\) 很小。
- **效果**：RT 不再积极追逐预测价差带来的投机性偏差机会。

#### 变化 2：新增正偏差惩罚（R5）
\[
-c^{dev,+}\Delta P_\tau^{+}\Delta t^{RT}
\]
- 正偏差仍有成本，但较轻。
- 含义：不鼓励为追逐预测高价而盲目多发。

#### 变化 3：新增负偏差惩罚，且明显更重（R5）
\[
-c^{dev,-}\Delta P_\tau^{-}\Delta t^{RT}
\]
- 体现“少发补回”的不对称下行风险更大。
- 这是报告要求的核心结构变化之一。

#### 变化 4：退化成本、弃光惩罚 unchanged
\[
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\]

---

# 四、Stage 2 滚动优化执行逻辑（完整可执行决策流）

该部分是 **R5** 明确要求的完整执行逻辑补充。

## 4.1 初始化
在运行日开始时给定：
- Stage 1 输出的 \(\widetilde P_t^{DA}\)
- 初始 SOC
- 当前时点及未来滚动窗口内的 RT 价格预测、PV 预测

并先做 **R6** 偏差修正：
\[
\hat\lambda_\tau^{RT,corr}=\hat\lambda_\tau^{RT}-21.16
\]
\[
\hat f_\tau^{PV,RT,corr}=\max(0,\hat f_\tau^{PV,RT}-0.01)
\]

## 4.2 对每个实时时段 \(k=1,2,\dots,48\)
构造滚动窗口：
\[
\mathcal H_k=\{k,k+1,\dots,\min(k+H-1,48)\}
\]

在窗口内求解上述 Stage 2 refined model，得到窗口最优解。

## 4.3 执行与更新
- 仅执行当前时段 \(k\) 的决策：
  \[
  P_k^{dis,RT*},\ P_k^{ch,RT*},\ P_k^{PV,RT*},\ P_k^{PV2B,RT*},\ P_k^{curt,RT*}
  \]
- 根据执行结果更新 SOC；
- 进入下一个时段 \(k+1\)，刷新预测并重求解。

## 4.4 全日收益核算
尽管优化目标已重构为风险控制优先，事后总收益仍可按 PJM DA+RT 结算规则核算：
- DA 财务承诺收益；
- RT 相对于 \(\widetilde P_t^{DA}\) 的偏差结算；
- 减去退化和弃光成本。

这一点与原模型的**事后核算逻辑 unchanged**。

---

# 五、 refined model 的完整对比说明

---

## 5.1 与原 Stage 1 的差异总结

### 差异 A：预测输入不再直接使用原始值
- **原模型**：直接使用 \(\hat\lambda_t^{DA},\hat f_t^{PV,DA}\)
- **新模型**：先做偏差修正  
  \[
  \hat\lambda_t^{DA,corr}=\hat\lambda_t^{DA}-75.07,\quad
  \hat f_t^{PV,DA,corr}=\max(0,\hat f_t^{PV,DA}-0.05)
  \]
- **来源**：R6

### 差异 B：DA 目标由套利驱动改为稳健承诺驱动
- **原模型**：  
  \[
  \max \sum_t \hat\lambda_t^{DA}P_t^{net,DA}\Delta t
  \]
- **新模型**：  
  用收缩后的有效价格
  \[
  \lambda_t^{DA,eff}=w_\lambda^{DA}\hat\lambda_t^{DA,corr}
  \]
  替代直接价格系数，并新增
  \[
  -c_{DA}^{commit}Q_t^{risk,DA}
  \]
- **来源**：R1

### 差异 C：DA 充电约束增加安全裕度
- **原模型**：可用满全部 \(\overline P^{ch}\)
- **新模型**：只能用
  \[
  \overline P^{ch}-m_t^{ch}
  \]
- **来源**：R2

### 差异 D：DA 放电与外送能力加入 deliverability reserve
- **原模型**：全部物理能力都可拿来承诺
- **新模型**：必须留出 \(R_t^{DA}\)
  \[
  P_t^{dis,DA}+R_t^{DA}\le u_t^{DA}\overline P^{dis}
  \]
  \[
  P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}+R_t^{DA}\le \overline P^{POI}
  \]
- **来源**：R3

### 差异 E：DA PV internal commitment 改为 robust lower envelope
- **原模型**：must-offer 和可用量都围绕原始点预测
- **新模型**：内部承诺基于
  \[
  \hat f_t^{PV,DA,rob}=\max(0,\hat f_t^{PV,DA,corr}-0.05)
  \]
- **来源**：R4

---

## 5.2 与原 Stage 2 的差异总结

### 差异 A：RT 预测输入先做偏差修正
\[
\hat\lambda_\tau^{RT,corr}=\hat\lambda_\tau^{RT}-21.16
\]
\[
\hat f_\tau^{PV,RT,corr}=\max(0,\hat f_\tau^{PV,RT}-0.01)
\]
- **来源**：R6

### 差异 B：RT 目标从单一偏差套利改为偏差风险控制
- **原模型**：只根据
  \[
  \hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})
  \]
  决定偏差价值
- **新模型**：使用偏差分解
  \[
  \Delta P_\tau^{+},\Delta P_\tau^{-}
  \]
  并加入非对称风险惩罚
  \[
  -c^{dev,+}\Delta P_\tau^{+}-c^{dev,-}\Delta P_\tau^{-}
  \]
- **来源**：R5

### 差异 C：RT 从全天一次性优化改为滚动时域优化
- **原模型**：全日一次性
- **新模型**：每个 RT 时段都对未来 \(H\) 个时段重优化
- **来源**：R5

### 差异 D：RT 物理约束基本保持不变
- 放电、充电、SOC、POI、ramp 等物理约束**unchanged**
- 这符合“只改报告要求的部分”的原则。

---

# 六、 refined strategy 的完整数学汇总

---

## 6.1 Stage 1：日前优化

### 输入修正（R6）
\[
\hat\lambda_t^{DA,corr}=\hat\lambda_t^{DA}-75.07
\]
\[
\hat f_t^{PV,DA,corr}=\max(0,\hat f_t^{PV,DA}-0.05)
\]

### 稳健参数（R1, R2, R3, R4）
\[
\lambda_t^{DA,eff}=w_\lambda^{DA}\hat\lambda_t^{DA,corr},\qquad w_\lambda^{DA}\in[0,0.25]
\]
\[
\hat f_t^{PV,DA,rob}=\max(0,\hat f_t^{PV,DA,corr}-0.05)
\]
\[
P_t^{PV,firm,DA}=\hat f_t^{PV,DA,rob}\overline P^{PV}
\]

### 目标函数（R1, R4）
\[
\max Z^{DA,ref}
=
\sum_t
\Big[
\lambda_t^{DA,eff}P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-c_{DA}^{commit}Q_t^{risk,DA}\Delta t^{DA}
-c_{DA}^{PV,slack}S_t^{PV,DA}\Delta t^{DA}
\Big]
\]

### 约束
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA,corr}\overline P^{PV}
\]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+S_t^{PV,DA}
\ge
\alpha \hat f_t^{PV,DA,rob}\overline P^{PV}
\]
\[
P_t^{dis,DA}+R_t^{DA}\le u_t^{DA}\overline P^{dis}
\]
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})(\overline P^{ch}-m_t^{ch})
\]
\[
SOC_t^{DA}=SOC_{t-1}^{DA}+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA}
\]
\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max}
\]
\[
SOC_0^{DA}=SOC_{init}
\]
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}+R_t^{DA}\le \overline P^{POI}
\]
\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp}
\]
\[
R_t^{DA}\ge \underline R_t^{DA}
\]
\[
Q_t^{risk,DA}\ge P_t^{net,DA}-P_t^{PV,firm,DA}
\]
\[
Q_t^{risk,DA}\ge 0,\quad S_t^{PV,DA}\ge 0,\quad R_t^{DA}\ge 0
\]
\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA}\ge 0,\quad u_t^{DA}\in\{0,1\}
\]

并输出
\[
\widetilde P_t^{DA}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*}
\]

---

## 6.2 Stage 2：实时滚动优化

### 输入修正（R6）
\[
\hat\lambda_\tau^{RT,corr}=\hat\lambda_\tau^{RT}-21.16
\]
\[
\hat f_\tau^{PV,RT,corr}=\max(0,\hat f_\tau^{PV,RT}-0.01)
\]

### 有效价格（R5）
\[
\lambda_\tau^{RT,eff}=w_\lambda^{RT}\hat\lambda_\tau^{RT,corr},\qquad w_\lambda^{RT}\in[0,0.2]
\]

### 偏差分解（R5）
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=\Delta P_\tau^{+}-\Delta P_\tau^{-}
\]
\[
\Delta P_\tau^{+}\ge 0,\quad \Delta P_\tau^{-}\ge 0
\]

### 滚动窗口目标（R5）
对每个窗口 \(\mathcal H_k\) 求解：
\[
\max Z_k^{RT,ref}
=
\sum_{\tau\in\mathcal H_k}
\Big[
\lambda_\tau^{RT,eff}(\Delta P_\tau^{+}-\Delta P_\tau^{-})\Delta t^{RT}
-c^{dev,+}\Delta P_\tau^{+}\Delta t^{RT}
-c^{dev,-}\Delta P_\tau^{-}\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Big]
\]

### 约束
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT,corr}\overline P^{PV}
\]
\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis}
\]
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch}
\]
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp}
\]
\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp}
\]
\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT}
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
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=\Delta P_\tau^{+}-\Delta P_\tau^{-}
\]
\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT},\Delta P_\tau^{+},\Delta P_\tau^{-}\ge 0
\]
\[
u_\tau^{RT}\in\{0,1\}
\]

---

# 七、 recommendation-by-recommendation traceability

## R1：Replace deterministic DA arbitrage objective with robust DA commitment objective
**落实位置：**
- Stage 1 目标函数修改；
- 新增 \(w_\lambda^{DA}\)、\(c_{DA}^{commit}\)、\(Q_t^{risk,DA}\)。

**为什么改：** DA 电价预测 INVALID，不能继续直接驱动套利承诺。  
**改了什么：** 用收缩后的有效价格替代原始价格，并加入承诺风险惩罚。  
**预期效果：** 降低 C4-DA、C8-DA、C3-DA 的边界冲击与高敏感性。

---

## R2：Add calibrated DA charging safety margin to C4_DA_ch_limit
**落实位置：**
- Stage 1 充电约束修改为
  \[
  P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})(\overline P^{ch}-m_t^{ch})
  \]

**为什么改：** 充电能力在预测误差下被过度用满，SOC 路径脆弱。  
**改了什么：** 在 DA 充电上限中扣除每小时安全裕度。  
**预期效果：** 减少 C4-DA 的错误高频绑定。

---

## R3：Introduce DA deliverability reserve for export and discharge commitments
**落实位置：**
- 新增 \(R_t^{DA}\)；
- 修改放电约束与 POI 外送约束。

**为什么改：** 物理能力不等于 firm 可承诺能力。  
**改了什么：** 对放电和外送均保留可交付性备用。  
**预期效果：** 降低 DA 过度外送承诺，提高 \(\widetilde P_t^{DA}\) 可兑现性。

---

## R4：Replace DA PV point-forecast commitment logic with robust lower-envelope PV commitment
**落实位置：**
- PV 可用量改为偏差修正输入；
- must-offer/internal commitment 基线改为 robust lower envelope；
- 新增 \(S_t^{PV,DA}\) 软松弛。

**为什么改：** 原 DA PV 点预测不适合做 firm commitment threshold。  
**改了什么：** 用 lower envelope 构造内部稳健 PV 承诺基线。  
**预期效果：** 降低 PV 决策波动与 PV 高估导致的 DA/RT 错配。

---

## R5：Redesign RT objective from speculative deviation arbitrage to deviation-risk control with rolling optimization
**落实位置：**
- Stage 2 目标函数重构；
- 新增 \(\Delta P_\tau^{+},\Delta P_\tau^{-}\)；
- Stage 2 从全日一次性求解改为滚动优化。

**为什么改：** RT 价格预测 INVALID，原模型会追逐投机性偏差。  
**改了什么：** 用偏差风险控制替代纯套利，并使用滚动窗口持续更新。  
**预期效果：** 减少 C3-RT、C2-RT 以及 ramp 约束的频繁翻转。

---

## R6：Add explicit forecast-bias correction layer before Stage 1 and Stage 2 optimization
**落实位置：**
- Stage 1 输入修正：
  \[
  \hat\lambda_t^{DA,corr}=\hat\lambda_t^{DA}-75.07,\quad
  \hat f_t^{PV,DA,corr}=\max(0,\hat f_t^{PV,DA}-0.05)
  \]
- Stage 2 输入修正：
  \[
  \hat\lambda_\tau^{RT,corr}=\hat\lambda_\tau^{RT}-21.16,\quad
  \hat f_\tau^{PV,RT,corr}=\max(0,\hat f_\tau^{PV,RT}-0.01)
  \]

**为什么改：** 系统性正偏差会在优化开始前就把约束和目标推向过度乐观。  
**改了什么：** 对 DA/RT 价格与 PV 预测全部先做一阶偏差修正。  
**预期效果：** 全局降低过激性，为 R1-R5 提供更可校准的输入基础。

---

如果你愿意，我下一步可以把以上 refined strategy 再整理成一个更正式的“**论文/方案文档格式**”，例如按“符号—模型—约束编号—目标编号—流程图”的规范排版。