以下给出**严格基于推荐报告**的 refined strategy logic。  
我将遵循以下原则：

- **只修改被建议修改的部分**，其余明确标注为“**不变**”
- **每一项修改都标注推荐来源 ID**
- 保持原有两阶段结构：  
  - **Stage 1：日前市场优化**
  - **Stage 2：实时市场优化**
- 保持原策略的输入形式仍为**点预测**，但按照建议对价格预测先做**偏差修正、收缩与截尾**，并在目标与约束中引入稳健化机制

---

# 一、 refined strategy 总览

相对于原模型，核心变化共有 6 项，对应报告中的 6 条建议：

1. **[Rec 6]** 对 DA / RT 原始价格预测做**系统性偏差修正 + 收缩 + 极值截尾**，形成优化使用的调整后价格序列  
2. **[Rec 1]** Stage 1 不再以原始日前价格预测驱动“纯套利”，而改为**稳健日前承诺目标**
3. **[Rec 2]** Stage 1 对 POI 正向送出上限加入**日前安全裕度**
4. **[Rec 3]** Stage 1 和 Stage 2 的放电功率上限均采用**降额后的有效放电上限**
5. **[Rec 4]** Stage 2 引入**偏差正负拆分变量**，并在目标函数中加入**不对称短缺惩罚**
6. **[Rec 5]** Stage 2 将实时充电爬坡约束从硬约束改为**带罚松弛的软约束**  
   （报告允许“软约束或 rolling recourse”二选一；为保持原两阶段一次性求解结构并满足最小改动原则，这里采用**软约束**，不改成 rolling horizon）

---

# 二、价格输入预处理层（适用于两阶段）

## 2.1 新增参数定义

### 新增价格修正参数 〔来源：Rec 6〕

对日前价格：
- \(a_{DA}\in[0.5,0.7]\)：日前价格收缩系数
- \(b_{DA}=+48.40\ \$/\text{MWh}\)：日前价格偏差修正常数
- \(q^{clip}\)：价格分布截尾分位数，推荐 \(q^{clip}=0.05\)

对实时价格：
- \(a_{RT}\in[0.6,0.7]\)：实时价格收缩系数
- \(b_{RT}=+25.57\ \$/\text{MWh}\)：实时价格偏差修正常数
- 同样使用截尾分位数 \(q^{clip}=0.05\)

### 新增参考价格序列 〔来源：Rec 1, Rec 4, 依赖 Rec 6〕
- \(\lambda_t^{DA,adj}\)：日前调整后价格
- \(\lambda_\tau^{RT,adj}\)：实时调整后价格
- \(\lambda_t^{DA,ref}\)：日前稳健参考价格
- \(\lambda_\tau^{RT,ref}\)：实时参考价格

其中：
- \(\lambda^{DA,adj}\) 和 \(\lambda^{RT,adj}\) 是**经偏差修正、收缩、截尾后的价格**
- \(\lambda^{DA,ref}\)、\(\lambda^{RT,ref}\) 是用于稳健优化的**参考价格序列**，按照建议可采用“rolling realized median / clipped value / shrunk reference price”构造；在模型中将其视为**已知输入参数**

---

## 2.2 价格预处理表达式

### 日前价格修正 〔来源：Rec 6〕
先对原始日前预测 \(\hat\lambda_t^{DA}\) 做线性偏差修正与收缩：
\[
\lambda_t^{DA,rawadj}=a_{DA}\hat\lambda_t^{DA}+b_{DA},\qquad \forall t\in\mathcal T^{DA}
\]

再对 \(\lambda_t^{DA,rawadj}\) 做上下分位截尾，得到：
\[
\lambda_t^{DA,adj}=\operatorname{Clip}_{q^{clip}}\!\left(\lambda_t^{DA,rawadj}\right),\qquad \forall t
\]

### 实时价格修正 〔来源：Rec 6〕
\[
\lambda_\tau^{RT,rawadj}=a_{RT}\hat\lambda_\tau^{RT}+b_{RT},\qquad \forall \tau\in\mathcal T^{RT}
\]
\[
\lambda_\tau^{RT,adj}=\operatorname{Clip}_{q^{clip}}\!\left(\lambda_\tau^{RT,rawadj}\right),\qquad \forall \tau
\]

### 参考价格定义
- Stage 1 使用 \(\lambda_t^{DA,ref}\)，由 \(\lambda_t^{DA,adj}\) 进一步稳健化得到
- Stage 2 使用 \(\lambda_\tau^{RT,ref}\)，由 \(\lambda_\tau^{RT,adj}\) 进一步稳健化得到

> **与原模型对比**：原模型直接使用 \(\hat\lambda_t^{DA}\)、\(\hat\lambda_\tau^{RT}\)。  
> **修改后**：不再直接把原始价格预测送入优化器，而是先做 bias correction、shrinkage 和 clipping。  
> **未修改部分**：光伏预测输入形式仍为点预测，**不变**。

---

# 三、Stage 1： refined 日前市场投标模型

---

## 3.1 符号定义

## 3.1.1 集合与下标
**不变**：
\[
\mathcal T^{DA}=\{1,2,\dots,24\},\quad t\in\mathcal T^{DA}
\]

---

## 3.1.2 已知参数

### 原有物理参数
储能、光伏、POI、时间参数等**均不变**，包括：
- \(\overline P^{dis},\overline P^{ch},E_{max},SOC_{min},SOC_{max},SOC_{init},\eta^{ch},\eta^{dis}\)
- \(\overline P^{PV}, \hat f_t^{PV,DA}, c^{curt}\)
- \(\overline P^{POI}, \overline P^{POI,imp}\)
- \(\Delta t^{DA}=1\)
- \(\alpha\)

### 修改后的价格相关参数
原来的 \(\hat\lambda_t^{DA}\) 作为**原始输入**仍保留，但优化中不再直接使用。  
新增：

- \(\lambda_t^{DA,adj}\)：日前调整后价格，定义见上
- \(\lambda_t^{DA,ref}\)：日前稳健参考价格 〔Rec 1, Rec 6〕
- \(\gamma^{DA}\)：日前稳健惩罚系数，推荐 \(15\sim 25\ \$/\text{MWh}\) 〔Rec 1〕
- \(\rho^{safe}\)：安全承诺比例，推荐 \(0.80\sim 0.85\) 〔Rec 1〕
- \(m_{POI}^{DA}\)：日前 POI 正向送出安全裕度，推荐 \(5\%\sim 10\%\) 〔Rec 2〕
- \(m_{dis}^{DA}\)：日前放电降额比例，推荐 \(0.10\) 〔Rec 3〕

定义有效上限：
\[
\overline P^{POI,DA}_{eff}=(1-m_{POI}^{DA})\overline P^{POI}
\]
\[
\overline P^{dis,DA}_{eff}=(1-m_{dis}^{DA})\overline P^{dis}
\]

### 新增风险参考量 〔Rec 1〕
定义安全承诺基线：
\[
P_t^{safe,DA}=\rho^{safe}\,\hat f_t^{PV,DA}\,\overline P^{PV},\qquad \forall t
\]

该量表示基于日前光伏点预测构造的**保守安全承诺带中心/基线**。

---

## 3.1.3 决策变量

原有决策变量**保留不变**：
- \(P_t^{dis,DA}\)
- \(P_t^{ch,DA}\)
- \(SOC_t^{DA}\)
- \(P_t^{PV,DA}\)
- \(P_t^{PV2B,DA}\)
- \(P_t^{curt,DA}\)
- \(u_t^{DA}\in\{0,1\}\)

### 新增变量 〔Rec 1〕
- \(P_t^{com,DA}\)：日前承诺功率变量，单位 MW
- \(\phi_t^{risk}\ge 0\)：日前承诺风险惩罚辅助变量，单位 MW

---

## 3.1.4 中间变量

原定义
\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]
仍然成立，**不变**。

新增承诺定义约束后，有
\[
P_t^{com,DA}=P_t^{net,DA}
\]
因此 \(P_t^{com,DA}\) 是对日前净注入承诺的显式表示。

---

## 3.2 约束条件

---

### 3.2.1 光伏功率平衡
**不变**：
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=\hat f_t^{PV,DA}\overline P^{PV},\quad \forall t
\]

### 3.2.2 PJM 光伏必须报价规则
**不变**：
\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \hat f_t^{PV,DA}\overline P^{PV},\quad \forall t
\]

---

### 3.2.3 日前放电功率上限
**修改**：原约束 C3-DA 使用全额物理放电上限；现在改为降额上限。  
〔来源：Rec 3〕

原式：
\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis}
\]

改为：
\[
P_t^{dis,DA}\le u_t^{DA}\,\overline P^{dis,DA}_{eff}
= u_t^{DA}(1-m_{dis}^{DA})\overline P^{dis},\quad \forall t
\]

**因果解释**：  
由于报告指出日前放电承诺过于激进，导致 DA discharge ceiling 在错误时段变得边际化，因此通过放电功率降额预留备用头寸，减少将灵活性在日前阶段全部承诺出去的情况。

---

### 3.2.4 日前充电功率上限
**不变**：
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch},\quad \forall t
\]

> 说明：报告并**未建议**修改 Stage 1 充电功率上限本身，因此该物理约束形式**不变**。  
> Stage 1 的充电激进行为是通过**目标函数稳健化**而非修改此约束来处理。〔Rec 1〕

---

### 3.2.5 SOC 动态与边界
以下约束**均不变**：
\[
SOC_t^{DA}=SOC_{t-1}^{DA}
+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA},\quad \forall t
\]
\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]
\[
SOC_0^{DA}=SOC_{init}
\]

---

### 3.2.6 日前 POI 正向送出限制
**修改**：加入日前送出安全裕度。  
〔来源：Rec 2〕

原式：
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI}
\]

改为：
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\le \overline P^{POI,DA}_{eff}
=(1-m_{POI}^{DA})\overline P^{POI},\quad \forall t
\]

**因果解释**：  
报告表明 DA export commitment 过于贴近 POI ceiling，会放大预测误差触发的敏感性。因此保留物理约束结构不变，仅在日前投标中使用降额上限，预留送出余度。

---

### 3.2.7 日前 POI 反向取电限制
**不变**：
\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\quad \forall t
\]

---

### 3.2.8 新增：日前承诺定义约束
〔来源：Rec 1〕
\[
P_t^{com,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA},\quad \forall t
\]

---

### 3.2.9 新增：日前承诺风险线性化约束
〔来源：Rec 1〕

为了刻画“偏离安全承诺基线的风险”，引入：
\[
\phi_t^{risk}\ge P_t^{com,DA}-P_t^{safe,DA},\quad \forall t
\]
\[
\phi_t^{risk}\ge P_t^{safe,DA}-P_t^{com,DA},\quad \forall t
\]
\[
\phi_t^{risk}\ge 0,\quad \forall t
\]

于是 \(\phi_t^{risk}\) 等价于
\[
\phi_t^{risk}\ge \left|P_t^{com,DA}-P_t^{safe,DA}\right|
\]
在最大化目标中因带负号惩罚，最优时会取为绝对偏差。

**因果解释**：  
推荐中要求“引入 robustness penalty，并处罚偏离 safe commitment band 的行为”。在保持点预测输入形式不变的前提下，这里用与安全基线的绝对偏差作为风险度量，是最小改动且可执行的实现。

---

### 3.2.10 非负约束
原有功率变量非负约束**不变**，并新增：
\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA}\ge 0,\quad \forall t
\]
\[
\phi_t^{risk}\ge 0,\quad \forall t
\]

---

## 3.3 Stage 1 目标函数

### 3.3.1 原目标
原模型为：
\[
\max \sum_{t=1}^{24}\left[\hat\lambda_t^{DA}P_t^{net,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}\right]
\]

### 3.3.2 新目标
**修改为稳健日前承诺目标**。  
〔来源：Rec 1，依赖 Rec 6〕

\[
\max \ Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
\lambda_t^{DA,ref}\,P_t^{com,DA}\,\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\gamma^{DA}\phi_t^{risk}\Delta t^{DA}
\right]
\]

其中
\[
P_t^{com,DA}=P_t^{net,DA}
\]
且 \(\phi_t^{risk}\) 由上面的线性化约束给出。

### 3.3.3 与原模型的差异说明
- **删除/替换的部分**：不再直接使用原始 \(\hat\lambda_t^{DA}\) 作为套利驱动项 〔Rec 1〕
- **新增的部分**：
  1. 使用稳健参考价格 \(\lambda_t^{DA,ref}\) 代替原始日前价格预测 〔Rec 1, Rec 6〕
  2. 增加风险惩罚项 \(-\gamma^{DA}\phi_t^{risk}\Delta t^{DA}\) 〔Rec 1〕
  3. 显式引入日前承诺变量 \(P_t^{com,DA}\) 〔Rec 1〕
- **保留的部分**：弃光惩罚项仍保留，**不变**

### 3.3.4 经济含义
新的 Stage 1 不再追求“基于不可靠价格预测的纯套利最优”，而是追求：
1. 形成一个**更稳健、更可兑现的日前净注入承诺**
2. 尽量避免偏离保守安全基线过大
3. 保留弃光成本的经济权衡

---

## 3.4 Stage 1 输出
输出逻辑**形式不变，但变量来源更新**：

\[
\boxed{
\widetilde P_t^{DA}:=P_t^{com,DA*}=P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},
\quad \forall t\in\mathcal T^{DA}
}
\]

> 与原模型相比，传递到 Stage 2 的仍然是日前净注入承诺，**不变**；  
> 区别在于该承诺现在由**稳健 DA 目标 + DA 安全裕度 + DA 放电降额**共同决定。

---

# 四、Stage 2： refined 实时市场调度模型

---

## 4.1 符号定义

## 4.1.1 集合与下标
**不变**：
\[
\mathcal T^{RT}=\{1,2,\dots,48\},\qquad
t(\tau)=\lceil \tau/2\rceil
\]

---

## 4.1.2 已知参数

### 原有参数
除以下被替换或新增者外，其余参数**不变**：
- \(\widetilde P_t^{DA}\)
- \(\overline P^{dis},\overline P^{ch},E_{max},SOC_{min},SOC_{max},SOC_{init},\eta^{ch},\eta^{dis},c^{deg},\Delta P^{ramp}\)
- \(\overline P^{PV},\hat f_\tau^{PV,RT},c^{curt}\)
- \(\overline P^{POI},\overline P^{POI,imp}\)
- \(\Delta t^{RT}=0.5\)

### 新增/替换参数

#### 价格参数 〔Rec 4, Rec 6〕
- \(\lambda_\tau^{RT,adj}\)：实时调整后价格
- \(\lambda_\tau^{RT,ref}\)：实时参考价格

#### 偏差风险参数 〔Rec 4〕
- \(\pi^{-}\)：实时短缺惩罚系数，推荐 \(50\sim 80\ \$/\text{MWh}\)
- \(\pi^{+}\)：实时超发/过量偏差惩罚系数，推荐 \(5\sim 15\ \$/\text{MWh}\)
- 且要求
\[
\pi^{-}>\pi^{+}
\]

#### 放电降额参数 〔Rec 3〕
- \(m_{dis}^{RT}\)：实时放电降额比例，推荐 \(0.05\)

定义有效实时放电上限：
\[
\overline P^{dis,RT}_{eff}=(1-m_{dis}^{RT})\overline P^{dis}
\]

#### 充电爬坡软约束参数 〔Rec 5〕
- \(\kappa^{ru}\)：充电爬坡上升松弛罚系数，单位 \$/MW
- \(\kappa^{rd}\)：充电爬坡下降松弛罚系数，单位 \$/MW  
  推荐起始可统一设为
\[
\kappa^{ru}=\kappa^{rd}=\kappa^{ramp}\in[20,40]\ \$/\text{MW}
\]

---

## 4.1.3 决策变量

原有变量**保留不变**：
- \(P_\tau^{dis,RT}\)
- \(P_\tau^{ch,RT}\)
- \(SOC_\tau^{RT}\)
- \(P_\tau^{PV,RT}\)
- \(P_\tau^{PV2B,RT}\)
- \(P_\tau^{curt,RT}\)
- \(u_\tau^{RT}\in\{0,1\}\)

### 新增变量 〔Rec 4, Rec 5〕
- \(d_\tau^{+}\ge 0\)：相对日前承诺的正偏差（超发）MW
- \(d_\tau^{-}\ge 0\)：相对日前承诺的负偏差（短缺）MW
- \(s_\tau^{ru}\ge 0\)：实时充电爬坡上升方向松弛 MW
- \(s_\tau^{rd}\ge 0\)：实时充电爬坡下降方向松弛 MW

---

## 4.1.4 中间变量

原中间变量
\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]
**不变**。

原偏差量 \(\Delta P_\tau^{net}\) 的定义被**显式拆分**为正负偏差变量，见下。

---

## 4.2 约束条件

---

### 4.2.1 光伏功率平衡
**不变**：
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=\hat f_\tau^{PV,RT}\overline P^{PV},\quad \forall \tau
\]

---

### 4.2.2 实时放电功率上限
**修改**：加入实时放电降额。  
〔来源：Rec 3〕

原式：
\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis}
\]

改为：
\[
P_\tau^{dis,RT}\le u_\tau^{RT}\,\overline P^{dis,RT}_{eff}
=u_\tau^{RT}(1-m_{dis}^{RT})\overline P^{dis},\quad \forall \tau
\]

**因果解释**：  
报告指出实际场景比预测场景更经常打满放电上限，因此通过保留一部分放电头寸，提高短缺时段的纠偏能力。

---

### 4.2.3 实时充电功率上限
**不变**：
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau
\]

> 说明：报告未要求修改实时充电功率上限的物理结构；对其脆弱性的修复来自  
> - RT 目标函数改造〔Rec 4〕  
> - 充电爬坡软化〔Rec 5〕  
> 因此该约束形式保持**不变**。

---

### 4.2.4 实时放电功率爬坡约束
**不变**：
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\quad \forall \tau\ge 2
\]

> 说明：Rec 5 指出多个 ramp 约束敏感，但建议“先从 charging ramps softening 开始”。因此在最小修改原则下，放电爬坡约束先保持**不变**。

---

### 4.2.5 实时充电功率爬坡约束：由硬约束改为软约束
〔来源：Rec 5〕

原硬约束：
\[
P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}\le \Delta P^{ramp},\quad \forall \tau\ge2
\]
\[
P_{\tau-1}^{ch,RT}-P_\tau^{ch,RT}\le \Delta P^{ramp},\quad \forall \tau\ge2
\]

改为带松弛变量的软约束：
\[
P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}
\le \Delta P^{ramp}+s_\tau^{ru},\quad \forall \tau\ge2
\]
\[
P_{\tau-1}^{ch,RT}-P_\tau^{ch,RT}
\le \Delta P^{ramp}+s_\tau^{rd},\quad \forall \tau\ge2
\]
\[
s_\tau^{ru}\ge0,\quad s_\tau^{rd}\ge0,\quad \forall \tau\ge2
\]

**因果解释**：  
问题不在于简单调大/调小 ramp 数值，而在于当前是全天一次性求解，若预测路径有误，硬性 ramp-down 会使 recourse 集合过早收缩。通过加入带罚松弛，可以保留物理 ramp 作为主导约束，同时允许模型在必要时为纠偏支付代价。

---

### 4.2.6 实时 SOC 动态与边界
以下约束**不变**：
\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}
+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},\quad \forall \tau
\]
\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},\quad \forall \tau
\]
\[
SOC_0^{RT}=SOC_{init}
\]

---

### 4.2.7 实时 POI 约束
以下约束**不变**：
\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}\le \overline P^{POI},\quad \forall \tau
\]
\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}\le \overline P^{POI,imp},\quad \forall \tau
\]

> 说明：报告没有建议对 RT POI 物理上限做降额，因此**不变**。

---

### 4.2.8 新增：实时偏差正负拆分约束
〔来源：Rec 4〕

将相对日前承诺的偏差从单个净偏差拆为正负两部分：
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=d_\tau^{+}-d_\tau^{-},\quad \forall \tau
\]
即
\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde P_{t(\tau)}^{DA}
=d_\tau^{+}-d_\tau^{-},\quad \forall \tau
\]
并有
\[
d_\tau^{+}\ge0,\qquad d_\tau^{-}\ge0,\quad \forall \tau
\]

**经济含义**：
- \(d_\tau^{+}\)：超出日前承诺的净超发
- \(d_\tau^{-}\)：低于日前承诺的净短缺

这一步是引入**非对称短缺风险定价**的必要结构。

---

### 4.2.9 非负约束
原有变量非负约束**不变**，并增加：
\[
d_\tau^{+},d_\tau^{-},s_\tau^{ru},s_\tau^{rd}\ge0,\quad \forall \tau
\]

---

## 4.3 Stage 2 目标函数

---

### 4.3.1 原目标
原模型：
\[
\max \sum_{\tau=1}^{48}\Big[
\hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
\Big]
\]

### 4.3.2 新目标
根据建议，改为“**参考价格 + 偏差不对称风险惩罚 + 退化成本 + 弃光成本 + ramp 松弛罚**”。  
〔来源：Rec 4，Rec 5，依赖 Rec 6〕

\[
\max \ Z^{RT}_{ref}
=
\sum_{\tau=1}^{48}
\Big[
\lambda_\tau^{RT,ref}(d_\tau^{+}-d_\tau^{-})\Delta t^{RT}
-\pi^{-}d_\tau^{-}\Delta t^{RT}
-\pi^{+}d_\tau^{+}\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
-\kappa^{ru}s_\tau^{ru}
-\kappa^{rd}s_\tau^{rd}
\Big]
\]

其中：
\[
\pi^{-}>\pi^{+}\ge0
\]

如果采用统一 ramp 罚系数，也可写成：
\[
-\kappa^{ramp}(s_\tau^{ru}+s_\tau^{rd})
\]

### 4.3.3 与原模型的差异说明

#### 变化 1：不再直接使用原始 \(\hat\lambda_\tau^{RT}\)
〔来源：Rec 6, Rec 4〕  
原来直接用原始 RT 价格预测。现在改为使用经过修正且更稳健的 \(\lambda_\tau^{RT,ref}\)。

#### 变化 2：偏差由单一净值改为正负拆分
〔来源：Rec 4〕  
原来：
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
\]
只是一项净偏差。  
现在：
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=d_\tau^{+}-d_\tau^{-}
\]
从而能对短缺与超发采用不同经济权重。

#### 变化 3：增加显式不对称偏差惩罚
〔来源：Rec 4〕
\[
-\pi^{-}d_\tau^{-}\Delta t^{RT}-\pi^{+}d_\tau^{+}\Delta t^{RT}
\]
且 \(\pi^{-}>\pi^{+}\)，体现“**短缺比超发更危险**”。

#### 变化 4：加入充电 ramp 软约束罚项
〔来源：Rec 5〕
\[
-\kappa^{ru}s_\tau^{ru}-\kappa^{rd}s_\tau^{rd}
\]

#### 保留部分
- 电池退化成本项**保留不变**
- 弃光惩罚项**保留不变**
- Stage 2 仍然是**运行日开始时全天一次性求解**，**不变**

---

## 4.4 经济解释

新的 Stage 2 决策优先级变为：

1. **首先保护日前承诺兑现能力**  
   因为短缺 \(d_\tau^{-}\) 会遭受更高惩罚 \(\pi^{-}\)

2. **其次在稳健参考价格下处理偏差价值**  
   不再将不可靠的 RT 原始价格预测作为主要套利驱动

3. **再平衡退化、弃光和 ramp 应急灵活性成本**

这与原模型相比，已从“纯 deviation spread trading”转为“**commitment protection + controlled deviation management**”。

---

# 五、完整 refined 两阶段模型汇总

---

## 5.1 Stage 1：日前优化

### 目标函数
\[
\max \ Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\left[
\lambda_t^{DA,ref}P_t^{com,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\gamma^{DA}\phi_t^{risk}\Delta t^{DA}
\right]
\]

### 约束
\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=\hat f_t^{PV,DA}\overline P^{PV},\quad \forall t
\]
\[
P_t^{PV,DA}+P_t^{PV2B,DA}\ge \alpha \hat f_t^{PV,DA}\overline P^{PV},\quad \forall t
\]
\[
P_t^{dis,DA}\le u_t^{DA}(1-m_{dis}^{DA})\overline P^{dis},\quad \forall t
\]
\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch},\quad \forall t
\]
\[
SOC_t^{DA}=SOC_{t-1}^{DA}
+\frac{\eta^{ch}(P_t^{ch,DA}+P_t^{PV2B,DA})-P_t^{dis,DA}/\eta^{dis}}{E_{max}}\Delta t^{DA},\quad \forall t
\]
\[
SOC_{min}\le SOC_t^{DA}\le SOC_{max},\quad \forall t
\]
\[
SOC_0^{DA}=SOC_{init}
\]
\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\le (1-m_{POI}^{DA})\overline P^{POI},\quad \forall t
\]
\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}\le \overline P^{POI,imp},\quad \forall t
\]
\[
P_t^{com,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA},\quad \forall t
\]
\[
\phi_t^{risk}\ge P_t^{com,DA}-\rho^{safe}\hat f_t^{PV,DA}\overline P^{PV},\quad \forall t
\]
\[
\phi_t^{risk}\ge \rho^{safe}\hat f_t^{PV,DA}\overline P^{PV}-P_t^{com,DA},\quad \forall t
\]
\[
P_t^{dis,DA},P_t^{ch,DA},P_t^{PV,DA},P_t^{PV2B,DA},P_t^{curt,DA},\phi_t^{risk}\ge 0,\quad \forall t
\]
\[
u_t^{DA}\in\{0,1\},\quad \forall t
\]

输出：
\[
\widetilde P_t^{DA}=P_t^{com,DA*},\quad \forall t
\]

---

## 5.2 Stage 2：实时优化

### 目标函数
\[
\max \ Z^{RT}_{ref}
=
\sum_{\tau=1}^{48}
\Big[
\lambda_\tau^{RT,ref}(d_\tau^{+}-d_\tau^{-})\Delta t^{RT}
-\pi^{-}d_\tau^{-}\Delta t^{RT}
-\pi^{+}d_\tau^{+}\Delta t^{RT}
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})\Delta t^{RT}
-c^{curt}P_\tau^{curt,RT}\Delta t^{RT}
-\kappa^{ru}s_\tau^{ru}
-\kappa^{rd}s_\tau^{rd}
\Big]
\]

### 约束
\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=\hat f_\tau^{PV,RT}\overline P^{PV},\quad \forall \tau
\]
\[
P_\tau^{dis,RT}\le u_\tau^{RT}(1-m_{dis}^{RT})\overline P^{dis},\quad \forall \tau
\]
\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\quad \forall \tau
\]
\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp},\quad \forall \tau\ge2
\]
\[
P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}\le \Delta P^{ramp}+s_\tau^{ru},\quad \forall \tau\ge2
\]
\[
P_{\tau-1}^{ch,RT}-P_\tau^{ch,RT}\le \Delta P^{ramp}+s_\tau^{rd},\quad \forall \tau\ge2
\]
\[
SOC_\tau^{RT}=SOC_{\tau-1}^{RT}
+\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},\quad \forall \tau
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
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde P_{t(\tau)}^{DA}
=d_\tau^{+}-d_\tau^{-},\quad \forall \tau
\]
\[
P_\tau^{dis,RT},P_\tau^{ch,RT},P_\tau^{PV,RT},P_\tau^{PV2B,RT},P_\tau^{curt,RT}\ge0,\quad \forall \tau
\]
\[
d_\tau^{+},d_\tau^{-},s_\tau^{ru},s_\tau^{rd}\ge0,\quad \forall \tau
\]
\[
u_\tau^{RT}\in\{0,1\},\quad \forall \tau
\]

---

# 六、逐条推荐的可追溯修改说明

---

## [Rec 1] Replace Stage 1 pure price-arbitrage objective with a robust DA commitment objective

### 为什么修改
报告明确指出：
- \(\lambda^{DA}\) 预测 **INVALID**
- 现有日前套利逻辑“cannot be trusted”
- C4_DA_ch_limit 与 C8_DA_POI_export 的高敏感性根源在于目标函数本身被错误价格驱动

### 改了什么
- **删除原始日前价格 \(\hat\lambda_t^{DA}\) 直接驱动的纯套利目标**
- 新增显式承诺变量 \(P_t^{com,DA}\)
- 新增风险变量 \(\phi_t^{risk}\)
- 新目标改为
\[
\max \sum_t \lambda_t^{DA,ref}P_t^{com,DA}\Delta t^{DA}
-c^{curt}P_t^{curt,DA}\Delta t^{DA}
-\gamma^{DA}\phi_t^{risk}\Delta t^{DA}
\]

### 预期效果
- 降低日前充电和送出贴边行为
- 减少脆弱承诺进入 Stage 2
- 降低 C4_DA_ch_limit、C8_DA_POI_export 的灵敏度

---

## [Rec 2] Add a DA export safety margin on C8_DA_POI_export

### 为什么修改
报告指出日前承诺过于贴近 POI ceiling，导致 forecast-driven fragility 被放大。

### 改了什么
原：
\[
P_t^{net,DA}\le \overline P^{POI}
\]
改为：
\[
P_t^{net,DA}\le (1-m_{POI}^{DA})\overline P^{POI}
\]

### 预期效果
- 预留送出余度
- 降低 C8 的 active-set flips
- 缓和后续 RT 纠偏压力

---

## [Rec 3] Derate DA and RT discharge power to create reserve headroom

### 为什么修改
报告显示实际情景更常打满放电上限，说明模型没有预留足够放电备用。

### 改了什么
Stage 1：
\[
P_t^{dis,DA}\le u_t^{DA}(1-m_{dis}^{DA})\overline P^{dis}
\]
Stage 2：
\[
P_\tau^{dis,RT}\le u_\tau^{RT}(1-m_{dis}^{RT})\overline P^{dis}
\]

### 预期效果
- 避免把全部放电能力前置承诺掉
- 提升短缺时段可纠偏性
- 降低 C2_RT_dis_limit 与 C3_DA_dis_limit 敏感性

---

## [Rec 4] Add explicit RT deviation-risk terms with asymmetric shortfall penalty

### 为什么修改
原 Stage 2 仍是基于不可靠 RT 价格的 spread-trading 逻辑，没有显式保护日前承诺。

### 改了什么
新增：
\[
P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}=d_\tau^{+}-d_\tau^{-}
\]
并在目标中加入：
\[
-\pi^{-}d_\tau^{-}\Delta t^{RT}-\pi^{+}d_\tau^{+}\Delta t^{RT},
\qquad \pi^{-}>\pi^{+}
\]

### 预期效果
- 显式提高短缺规避优先级
- 让实时调度优先兑现 DA commitment
- 减少激进 deviation trading 对充电/放电上限的挤压

---

## [Rec 5] Convert RT ramp constraints into soft constraints or rolling recourse

### 为什么修改
问题不是 ramp 数值本身，而是“全天一次性求解 + 错误预测路径”下，硬 ramp-down 过于脆弱。

### 改了什么
在保持 Stage 2 一次性求解结构不变的前提下，采用推荐中的“soft constraints”分支：

\[
P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}\le \Delta P^{ramp}+s_\tau^{ru}
\]
\[
P_{\tau-1}^{ch,RT}-P_\tau^{ch,RT}\le \Delta P^{ramp}+s_\tau^{rd}
\]
并在目标中处罚：
\[
-\kappa^{ru}s_\tau^{ru}-\kappa^{rd}s_\tau^{rd}
\]

### 预期效果
- 减少 forecast error 导致的 recourse collapse
- 降低 C5_RT_ch_ramp_down 敏感性
- 缓解 SOC 路径僵化

---

## [Rec 6] Apply systematic bias correction and shrinkage to DA/RT price forecasts before optimization

### 为什么修改
价格预测存在显著负偏差和 heavy-tail，直接入模会放大目标系数畸变。

### 改了什么
对 DA / RT 均引入：
\[
\lambda^{adj}=a\hat\lambda+b
\]
再进行分位截尾，形成调整后价格；  
在 Stage 1、Stage 2 中进一步使用 \(\lambda^{DA,ref}\)、\(\lambda^{RT,ref}\) 作为稳健参考价格。

### 预期效果
- 降低价格输入噪声对 active-set 和 dual 的放大作用
- 为 Rec 1 与 Rec 4 提供更稳定的价格基础

---

# 七、未修改部分汇总

为满足“最小修改原则”，以下逻辑明确保持**不变**：

1. **两阶段时序结构不变**  
   - Stage 1 在 D-1 日前完成
   - Stage 2 在运行日开始时全天一次性求解

2. **光伏预测输入形式不变**  
   仍使用点预测 \(\hat f_t^{PV,DA}\)、\(\hat f_\tau^{PV,RT}\)

3. **储能 SOC 动态形式不变**

4. **PV 功率平衡与 PJM must-offer 约束不变**

5. **POI 反向取电约束不变**

6. **Stage 2 的 POI 正向送出物理上限不变**

7. **退化成本与弃光成本项保留不变**  
   只是 Stage 2 目标中新增了偏差风险与 ramp slack 代价

8. **不采用 probabilistic forecast，也不新增场景树**
   因为推荐报告没有要求改变输入预测范式，只要求在当前点预测框架上做稳健化修正

---

# 八、 refined 决策流程

## Step 0：价格预处理
先根据 Rec 6 对输入价格进行处理：

\[
\hat\lambda_t^{DA}\rightarrow \lambda_t^{DA,adj}\rightarrow \lambda_t^{DA,ref}
\]
\[
\hat\lambda_\tau^{RT}\rightarrow \lambda_\tau^{RT,adj}\rightarrow \lambda_\tau^{RT,ref}
\]

---

## Step 1：Stage 1 日前优化
输入：
- \(\lambda_t^{DA,ref}\)
- \(\hat f_t^{PV,DA}\)
- \(SOC_{init}\)
- \(m_{POI}^{DA},m_{dis}^{DA},\gamma^{DA},\rho^{safe}\)

求解稳健日前承诺模型，得到：
\[
\widetilde P_t^{DA}=P_t^{com,DA*}
\]

---

## Step 2：Stage 2 实时优化
输入：
- \(\widetilde P_t^{DA}\)
- \(\lambda_\tau^{RT,ref}\)
- \(\hat f_\tau^{PV,RT}\)
- \(SOC_{init}\)
- \(m_{dis}^{RT},\pi^{-},\pi^{+},\kappa^{ru},\kappa^{rd}\)

求解 commitment-protection 型 RT 调度模型，得到全天实时充放电、PV 上网、弃光与偏差轨迹。

---

# 九、最终策略的自然语言描述

** refined strategy 的交易思想如下：**

- **日前阶段**不再相信原始 DA 价格预测所暗示的套利机会，而是先对价格做偏差修正、收缩和截尾，再以稳健参考价格作为信号，围绕一个保守的安全承诺基线来决定日前净注入承诺。  
- 日前投标时，不使用全部物理放电能力，也不把 POI 正向送出能力全部报满，而是分别保留放电余度和 POI 余度，以减少预测误差导致的承诺脆弱性。
- **实时阶段**以日前承诺兑现为优先目标。模型将偏差拆分为“超发”和“短缺”，并对短缺施加显著高于超发的惩罚，从而使储能优先用于防止 under-delivery，而不是追逐基于不可靠实时价格预测的偏差套利。
- 同时，为避免全天一次性求解下的预测路径误差使充电 ramp-down 过早卡死，实时充电爬坡约束被改为带罚松弛的软约束，以保留必要的再调度弹性。

---

如果你愿意，我下一步可以把上面内容进一步整理成一个**论文/方案文档风格的“正式模型章节”版本**，用更统一的编号体系（如“C1’‑DA, C2’‑DA …”和“Obj‑DA‑R, Obj‑RT‑R”）排版。