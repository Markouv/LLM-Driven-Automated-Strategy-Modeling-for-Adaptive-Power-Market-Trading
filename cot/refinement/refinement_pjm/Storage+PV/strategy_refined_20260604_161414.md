以下给出**基于改进建议报告、且严格可追溯到推荐ID**的 refined strategy logic。  
我将按照“**Stage 1（日前）— Stage 2（实时）— Rolling求解流程**”的结构描述，并对每一项修改明确标注来源 recommendation ID。**未被建议修改的部分将明确标注为“保持不变”**。

---

# 一、 refined strategy 总体框架

## 1. 总体时序

- **Stage 1：日前优化** 仍在 D-1 日 11:00 前完成，输出日前净注入承诺  
  \[
  \widetilde{P}_t^{DA},\quad \forall t\in\mathcal T^{DA}
  \]
- **Stage 2：实时优化** 不再采用“运行日开始时对全天 48 个时段一次性求解”的架构，改为**滚动时域优化**（Rolling Horizon RT Optimization）。  
  这是对原策略的结构性修改，来源 **Recommendation [6]**。

---

# 二、Stage 1：日前市场 refined model

---

## 2.1 集合与下标

**保持不变**：

\[
\mathcal T^{DA}=\{1,2,\dots,24\},\quad t\in\mathcal T^{DA}
\]

---

## 2.2 已知参数

### 2.2.1 保持不变的参数

以下参数**保持不变**：

- 储能物理参数  
  \[
  \overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ SOC_{init},\ \eta^{ch},\ \eta^{dis}
  \]
- 光伏参数  
  \[
  \overline P^{PV},\ \hat f_t^{PV,DA},\ c^{curt}
  \]
- POI 参数  
  \[
  \overline P^{POI},\ \overline P^{POI,imp}
  \]
- 时间参数  
  \[
  \Delta t^{DA}=1\text{ h}
  \]
- PJM 光伏必须报价相关保守系数  
  \[
  \alpha
  \]

### 2.2.2 新增参数

以下参数为新增，且均有明确推荐来源。

#### （A）稳健日前基准价格参数  
**来源：Recommendation [1]**

由于报告认定 \(\hat\lambda_t^{DA}\) 为 **INVALID**，日前目标函数不再直接用其驱动储能套利，而改用更稳健的基准价格：

\[
\lambda_{t,\text{base}}^{DA}
\]

含义：日前稳健基准价格，建议取**滚动30天对应小时中位数**。

#### （B）日前储能套利抑制系数  
**来源：Recommendation [1]**

\[
c_{arb}^{DA}\quad (\$/MWh)
\]

含义：对日前阶段储能吞吐量施加惩罚，抑制基于无效价格预测的投机性充放电。  
建议初值：\(15\ \$/MWh\)。

#### （C）日前 SOC 居中惩罚系数与参考SOC  
**来源：Recommendation [1]**

\[
\rho_{soc}\quad (\$/\text{p.u.-h}),\qquad SOC_{ref}
\]

含义：惩罚 SOC 偏离参考中枢水平，避免 Stage 1 将电池推向极端能量状态。  
建议初值：\(\rho_{soc}=2\)。

#### （D）日前放电安全裕度  
**来源：Recommendation [2]**

\[
\delta_{dis}^{DA}\in[0,1]
\]

含义：对日前放电功率上限进行统一降额，保留实时平衡余量。  
建议初值：\(\delta_{dis}^{DA}=0.08\)。

#### （E）日前出口安全裕度  
**来源：Recommendation [2]**

\[
\delta_{exp}^{DA}\in[0,1]
\]

含义：对日前 POI 正向注入能力进行统一降额。  
建议初值：\(\delta_{exp}^{DA}=0.05\)。

#### （F）偏差感知型日前价格基线与波动尺度  
**来源：Recommendation [5]**

\[
\lambda_{t,\text{base}}^{DA},\qquad \lambda_{t,\sigma}^{DA}
\]

其中 \(\lambda_{t,\text{base}}^{DA}\) 已在 Recommendation [1] 中引入，这里继续用于构造价格压力指标；\(\lambda_{t,\sigma}^{DA}\) 表示滚动价格波动尺度。

#### （G）日前充放电基础降额与压力增量系数  
**来源：Recommendation [5]**

\[
\delta_{dis,base},\quad \delta_{ch,base},\quad \delta_{stress}
\]

建议初值：

\[
\delta_{dis,base}=0.05,\qquad \delta_{ch,base}=0.05,\qquad \delta_{stress}=0.05
\]

#### （H）价格压力指标与时变降额系数  
**来源：Recommendation [5]**

定义正向价格压力分数：

\[
b_t^\lambda := \max\left\{0,\ \frac{\hat\lambda_t^{DA}-\lambda_{t,\text{base}}^{DA}}{\lambda_{t,\sigma}^{DA}}\right\}
\]

并据此定义时变降额：

\[
\delta_{dis,t} = \delta_{dis,base}+\delta_{stress}\, b_t^\lambda
\]

\[
\delta_{ch,t} = \delta_{ch,base}+\delta_{stress}\, b_t^\lambda
\]

为保证可执行性，需满足：

\[
0\le \delta_{dis,t}<1,\qquad 0\le \delta_{ch,t}<1
\]

对应有效充放电上限：

\[
\overline P_{t,eff}^{dis,DA}=\overline P^{dis}(1-\delta_{dis,t})
\]

\[
\overline P_{t,eff}^{ch,DA}=\overline P^{ch}(1-\delta_{ch,t})
\]

---

## 2.3 决策变量

### 2.3.1 保持不变的变量

以下日前决策变量**保持不变**：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ SOC_t^{DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ u_t^{DA}
\]

### 2.3.2 新增辅助变量

#### （A）SOC偏差绝对值线性化变量  
**来源：Recommendation [1]**

\[
\xi_t^{soc,DA}\ge 0
\]

含义：用于表达

\[
\xi_t^{soc,DA}=|SOC_t^{DA}-SOC_{ref}|
\]

以便在线性/混合整数框架下写入目标函数。

---

## 2.4 中间变量

### 2.4.1 保持不变

\[
P_t^{net,DA}=P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\]

\[
P_t^{PV,total,DA}=\hat f_t^{PV,DA}\cdot \overline P^{PV}
\]

---

## 2.5 日前约束

---

### 2.5.1 光伏功率平衡与报价约束

**保持不变**：

\[
P_t^{PV,DA}+P_t^{PV2B,DA}+P_t^{curt,DA}
=
\hat f_t^{PV,DA}\overline P^{PV},\qquad \forall t
\]

\[
P_t^{PV,DA}+P_t^{PV2B,DA}
\ge
\alpha \hat f_t^{PV,DA}\overline P^{PV},\qquad \forall t
\]

---

### 2.5.2 储能放电约束：由固定满功率上限改为“统一安全裕度 + 偏差感知降额”的有效上限

**原逻辑：**

\[
P_t^{dis,DA}\le u_t^{DA}\overline P^{dis}
\]

**修改后：**
结合 **Recommendation [2] + Recommendation [5]**，日前放电上限改为：

\[
P_t^{dis,DA}
\le
u_t^{DA}(1-\delta_{dis}^{DA})\overline P_{t,eff}^{dis,DA},
\qquad \forall t
\]

等价展开为：

\[
P_t^{dis,DA}
\le
u_t^{DA}(1-\delta_{dis}^{DA})(1-\delta_{dis,t})\overline P^{dis},
\qquad \forall t
\]

### 修改原因与效果
- **原因**：报告显示 C3_DA_dis_limit 高频敏感，且 \(\lambda^{DA}\) 存在持续正偏，导致日前放电承诺过于贴近物理上限。
- **变化**：在原物理上限外，新增  
  1) **统一安全裕度** \((1-\delta_{dis}^{DA})\)；  
  2) **时段化偏差感知降额** \((1-\delta_{dis,t})\)。
- **预期效果**：减少 Stage 1 把放电能力“吃满”的情况，为 Stage 2 保留调节余地。

---

### 2.5.3 储能充电约束：由固定满功率上限改为偏差感知降额

**原逻辑：**

\[
P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch}
\]

**修改后：**
依据 **Recommendation [5]**：

\[
P_t^{ch,DA}+P_t^{PV2B,DA}
\le
(1-u_t^{DA})\overline P_{t,eff}^{ch,DA},
\qquad \forall t
\]

即

\[
P_t^{ch,DA}+P_t^{PV2B,DA}
\le
(1-u_t^{DA})(1-\delta_{ch,t})\overline P^{ch},
\qquad \forall t
\]

### 修改原因与效果
- **原因**：C4_DA_ch_limit 是最敏感约束之一，报告指出原模型在价格预测高偏时会过度充电。
- **变化**：仅对日前充电上限加入**时段化偏差感知降额**。
- **预期效果**：减少错误价格信号触发的满充行为，降低 \(u_t^{DA}\) 频繁翻转和 SOC 激进摆动。

---

### 2.5.4 SOC 动态、边界和初值

**保持不变**：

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

---

### 2.5.5 SOC居中惩罚的绝对值线性化约束

**新增**，来源 **Recommendation [1]**：

\[
\xi_t^{soc,DA}\ge SOC_t^{DA}-SOC_{ref},\qquad \forall t
\]

\[
\xi_t^{soc,DA}\ge -(SOC_t^{DA}-SOC_{ref}),\qquad \forall t
\]

从而有

\[
\xi_t^{soc,DA}\ge |SOC_t^{DA}-SOC_{ref}|
\]

在最优解中，目标函数会推动其取等号。

### 修改原因与效果
- **原因**：原日前模型没有约束电池停留在稳健能量区间，导致为追逐错误价格而把 SOC 推向极端。
- **变化**：增加对 SOC 偏离参考值的惩罚表达。
- **预期效果**：形成更稳健、可兑现的日前承诺路径。

---

### 2.5.6 POI 正向注入约束：加入日前出口安全裕度

**原逻辑：**

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\le \overline P^{POI}
\]

**修改后：**
依据 **Recommendation [2]**：

\[
P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}
\le
(1-\delta_{exp}^{DA})\overline P^{POI},
\qquad \forall t
\]

### 修改原因与效果
- **原因**：C8_DA_POI_export 对无效 DA 价格高度敏感，Stage 1 容易形成出口型极限承诺。
- **变化**：把日前可承诺出口能力从物理上限降到带安全裕度的有效上限。
- **预期效果**：减少日前承诺在实时阶段变得“物理脆弱”的概率。

---

### 2.5.7 POI 反向取电约束

**保持不变**：

\[
P_t^{ch,DA}-P_t^{PV,DA}-P_t^{dis,DA}
\le
\overline P^{POI,imp},\qquad \forall t
\]

---

### 2.5.8 非负约束

**保持不变**，并对新增变量补充非负性：

\[
P_t^{dis,DA},\ P_t^{ch,DA},\ P_t^{PV,DA},\ P_t^{PV2B,DA},\ P_t^{curt,DA},\ \xi_t^{soc,DA}\ge 0,\qquad \forall t
\]

---

## 2.6 日前目标函数

---

### 2.6.1 原目标函数

原模型为：

\[
\max Z^{DA}
=
\sum_{t=1}^{24}
\left[
\hat\lambda_t^{DA}\left(P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA}\right)
-c^{curt}P_t^{curt,DA}
\right]\Delta t^{DA}
\]

其核心问题是：**直接用被认定为 INVALID 的 \(\hat\lambda_t^{DA}\) 驱动储能套利**。

---

### 2.6.2 修改后目标函数

依据 **Recommendation [1]**，日前目标函数改为**稳健承诺目标**：

\[
\max Z^{DA}_{ref}
=
\sum_{t=1}^{24}
\Big[
\lambda_{t,\text{base}}^{DA} P_t^{PV,DA}
-
c^{curt}P_t^{curt,DA}
-
c_{arb}^{DA}(P_t^{ch,DA}+P_t^{dis,DA}+P_t^{PV2B,DA})
-
\rho_{soc}\,\xi_t^{soc,DA}
\Big]\Delta t^{DA}
\]

### 修改原因与效果
- **来源**：Recommendation [1]
- **为什么修改**：报告明确指出 \(\hat\lambda_t^{DA}\) 无法可信地支持套利。
- **改了什么**：  
  1. 删除原目标中基于 \(\hat\lambda_t^{DA}\) 的净注入套利项；  
  2. 仅对光伏并网电量给出稳健基准价值 \(\lambda_{t,\text{base}}^{DA}P_t^{PV,DA}\)；  
  3. 对电池吞吐量施加 \(c_{arb}^{DA}\) 惩罚；  
  4. 对 SOC 偏离参考值施加 \(\rho_{soc}\) 惩罚。
- **预期效果**：日前优化从“价格投机驱动”转为“稳健承诺形成驱动”。

---

## 2.7 Stage 1 输出

**保持输出形式不变**：

\[
\boxed{
\widetilde P_t^{DA}:=P_t^{net,DA*}
=
P_t^{PV,DA*}+P_t^{dis,DA*}-P_t^{ch,DA*},\quad \forall t
}
\]

但其经济含义发生变化：  
- **原来**：更多是“基于 DA 价格预测的套利承诺”；  
- **现在**：更多是“在安全裕度与稳健目标下形成的可兑现净注入承诺”。

---

# 三、Stage 2：实时市场 refined model

> 这里先给出**单次 RT 子问题**的模型形式；随后再给出 **Recommendation [6]** 要求的滚动时域执行逻辑。

---

## 3.1 集合与下标

### 3.1.1 原实时集合形式的变化

原模型使用全天集合：

\[
\mathcal T^{RT}=\{1,2,\dots,48\}
\]

在 refined strategy 中，依据 **Recommendation [6]**，实时阶段改为在每个滚动时点 \(k\) 上，对未来有限窗口求解。

定义：

\[
\mathcal H_k=\{k,k+1,\dots,\min(k+H-1,48)\}
\]

其中：
- \(k\) 为当前实时滚动起点；
- \(H\) 为滚动预测时域长度，建议初值  
  \[
  H=8
  \]
  即未来 8 个 RT 时段（4 小时）。

映射函数**保持不变**：

\[
t(\tau)=\lceil \tau/2\rceil
\]

---

## 3.2 已知参数

### 3.2.1 保持不变的参数

以下参数**保持不变**：

- \(\widetilde P_t^{DA}\)
- \(\overline P^{dis},\ \overline P^{ch},\ E_{max},\ SOC_{min},\ SOC_{max},\ \eta^{ch},\ \eta^{dis}\)
- \(\overline P^{PV},\ \hat f_\tau^{PV,RT},\ c^{curt}\)
- \(\overline P^{POI},\ \overline P^{POI,imp}\)
- \(c^{deg}\)
- \(\Delta t^{RT}=0.5\text{ h}\)

### 3.2.2 不再作为核心驱动使用的参数

\[
\hat\lambda_\tau^{RT}
\]

该参数可以保留为输入数据，但**不再作为实时目标函数中的投机性失衡收益驱动项**。  
这是依据 **Recommendation [3]** 的结构性修改。

### 3.2.3 新增参数

#### （A）实时基准失衡价格  
**来源：Recommendation [3]**

\[
\lambda_{\tau,\text{base}}^{RT}
\]

报告建议**立即部署时令其取 0**：

\[
\lambda_{\tau,\text{base}}^{RT}=0,\qquad \forall \tau
\]

这意味着实时目标函数以**纯偏差控制**为主，而非基于 RT 价格预测进行失衡投机。

#### （B）实时偏差风险惩罚系数  
**来源：Recommendation [3]**

\[
\gamma_{dev}\quad (\$/MWh)
\]

含义：对日前承诺偏差的绝对值进行惩罚。  
建议初值：

\[
\gamma_{dev}=25\ \$/MWh
\]

#### （C）方向性放电爬坡参数  
**来源：Recommendation [4]**

\[
\Delta P^{up},\qquad \Delta P^{down}
\]

建议初值：

\[
\Delta P^{up}=0.8\,\Delta P^{ramp},\qquad
\Delta P^{down}=1.2\,\Delta P^{ramp}
\]

即相较原模型的单一对称爬坡上限，改为方向区分。

#### （D）软爬坡松弛惩罚参数（若采用 soft-ramp 版本）
**来源：Recommendation [4]**

\[
c^{ramp}\quad (\$/MW)
\]

建议初值：

\[
c^{ramp}=50\ \$/MW
\]

---

## 3.3 决策变量

### 3.3.1 保持不变的变量

在每个滚动子问题 \(\mathcal H_k\) 内，以下变量**保持不变**：

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ SOC_\tau^{RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},\ u_\tau^{RT}
\quad \forall \tau\in\mathcal H_k
\]

### 3.3.2 新增偏差分解变量

**来源：Recommendation [3]**

定义净偏差：

\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
\]

为线性表示绝对值，引入：

\[
\Delta P_\tau^{+}\ge 0,\qquad \Delta P_\tau^{-}\ge 0,\qquad \forall \tau\in\mathcal H_k
\]

使得

\[
\Delta P_\tau^{net}=\Delta P_\tau^{+}-\Delta P_\tau^{-}
\]

从而

\[
|\Delta P_\tau^{net}|=\Delta P_\tau^{+}+\Delta P_\tau^{-}
\]

### 3.3.3 新增软爬坡松弛变量（若采用 soft-ramp 版本）

**来源：Recommendation [4]**

\[
s_\tau^{up}\ge 0,\qquad s_\tau^{down}\ge 0,\qquad \forall \tau\in\mathcal H_k,\ \tau\ge k+1
\]

---

## 3.4 中间变量

### 3.4.1 保持不变

\[
P_\tau^{net,RT}=P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\]

\[
P_\tau^{PV,total,RT}=\hat f_\tau^{PV,RT}\overline P^{PV}
\]

### 3.4.2 更新后的偏差表达

**修改后**：

\[
\Delta P_\tau^{net}=P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_\tau^+-\Delta P_\tau^-
\]

---

## 3.5 实时约束

---

### 3.5.1 光伏功率平衡

**保持不变**：

\[
P_\tau^{PV,RT}+P_\tau^{PV2B,RT}+P_\tau^{curt,RT}
=
\hat f_\tau^{PV,RT}\overline P^{PV},
\qquad \forall \tau\in\mathcal H_k
\]

---

### 3.5.2 储能功率上限

**保持不变**：

\[
P_\tau^{dis,RT}\le u_\tau^{RT}\overline P^{dis},\qquad \forall \tau\in\mathcal H_k
\]

\[
P_\tau^{ch,RT}+P_\tau^{PV2B,RT}\le (1-u_\tau^{RT})\overline P^{ch},\qquad \forall \tau\in\mathcal H_k
\]

> 说明：报告并**未建议**修改 RT 充放电功率物理上限的形式，因此这里**保持不变**。  
> Recommendation [3] 的重点是**目标函数从投机转向偏差控制**，而不是改 RT 功率边界形式。

---

### 3.5.3 放电爬坡约束：由对称硬约束改为方向性约束

**原逻辑：**

\[
|P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp}
\]

---

### 3.5.4 修改后：方向性 hard-ramp 版本

依据 **Recommendation [4]**，将其拆分为：

\[
P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}\le \Delta P^{up},
\qquad \forall \tau\in\mathcal H_k,\ \tau\ge k+1
\]

\[
P_{\tau-1}^{dis,RT}-P_\tau^{dis,RT}\le \Delta P^{down},
\qquad \forall \tau\in\mathcal H_k,\ \tau\ge k+1
\]

### 修改原因与效果
- **原因**：报告显示 ramp-up 与 ramp-down 的敏感性和额外绑定区间并不对称。
- **变化**：不再用单一 \(\Delta P^{ramp}\) 同时约束两个方向。
- **预期效果**：减少由预测误差导致的“假性爬坡拥堵”。

---

### 3.5.5 可选修改后：方向性 soft-ramp 版本

Recommendation [4] 允许使用 soft-ramp。若采用该版本，则约束改为：

\[
P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}
\le
\Delta P^{up}+s_\tau^{up},
\qquad \forall \tau\in\mathcal H_k,\ \tau\ge k+1
\]

\[
P_{\tau-1}^{dis,RT}-P_\tau^{dis,RT}
\le
\Delta P^{down}+s_\tau^{down},
\qquad \forall \tau\in\mathcal H_k,\ \tau\ge k+1
\]

并在目标函数中加入：

\[
-c^{ramp}(s_\tau^{up}+s_\tau^{down})
\]

> 为保证模型完整可执行，下文将以**soft-ramp 版本**给出完整目标函数，因为该版本同时涵盖方向性与柔性修正；若运营方更重视物理严格性，可令 \(s_\tau^{up}=s_\tau^{down}=0\) 即退化为方向性 hard-ramp。

---

### 3.5.6 充电爬坡约束

**保持不变**：

\[
|P_\tau^{ch,RT}-P_{\tau-1}^{ch,RT}|\le \Delta P^{ramp},
\qquad \forall \tau\in\mathcal H_k,\ \tau\ge k+1
\]

> 说明：推荐报告仅明确要求修改**放电爬坡约束**，未建议改变充电爬坡结构，因此该部分**保持不变**。

---

### 3.5.7 SOC 动态、边界、初值

SOC 动态和边界**保持不变**：

\[
SOC_\tau^{RT}
=
SOC_{\tau-1}^{RT}
+
\frac{\eta^{ch}(P_\tau^{ch,RT}+P_\tau^{PV2B,RT})-P_\tau^{dis,RT}/\eta^{dis}}{E_{max}}\Delta t^{RT},
\qquad \forall \tau\in\mathcal H_k
\]

\[
SOC_{min}\le SOC_\tau^{RT}\le SOC_{max},
\qquad \forall \tau\in\mathcal H_k
\]

但**初值定义发生变化**，来源 **Recommendation [6]**：

在每个滚动时点 \(k\)，实时优化的初始 SOC 不再是日初固定值，而是**当前测量值**：

\[
SOC_{k-1}^{RT}=SOC_{k-1}^{meas}
\]

这替代了原先“全天一次性求解”中的：

\[
SOC_0^{RT}=SOC_{init}
\]

### 修改原因与效果
- **原因**：原 one-shot RT 求解会把早期误差传导到全天。
- **变化**：每次滚动重优化时，以最新实测 SOC 为初始条件。
- **预期效果**：形成真正 recourse，减少早间误差对后续时段的路径锁定。

---

### 3.5.8 POI 约束

**保持不变**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}
\le
\overline P^{POI},\qquad \forall \tau\in\mathcal H_k
\]

\[
P_\tau^{ch,RT}-P_\tau^{PV,RT}-P_\tau^{dis,RT}
\le
\overline P^{POI,imp},\qquad \forall \tau\in\mathcal H_k
\]

---

### 3.5.9 偏差分解约束

**新增**，来源 **Recommendation [3]**：

\[
P_\tau^{PV,RT}+P_\tau^{dis,RT}-P_\tau^{ch,RT}-\widetilde P_{t(\tau)}^{DA}
=
\Delta P_\tau^{+}-\Delta P_\tau^{-},
\qquad \forall \tau\in\mathcal H_k
\]

\[
\Delta P_\tau^{+}\ge 0,\qquad \Delta P_\tau^{-}\ge 0,\qquad \forall \tau\in\mathcal H_k
\]

从而：

\[
|\Delta P_\tau^{net}|=\Delta P_\tau^{+}+\Delta P_\tau^{-}
\]

### 修改原因与效果
- **原因**：原模型没有对偏离日前承诺的绝对值进行显式惩罚。
- **变化**：引入绝对偏差的线性化表示。
- **预期效果**：使 RT 电池优先承担“承诺跟踪”角色，而不是追逐无效 RT 价格预测。

---

### 3.5.10 非负约束

\[
P_\tau^{dis,RT},\ P_\tau^{ch,RT},\ P_\tau^{PV,RT},\ P_\tau^{PV2B,RT},\ P_\tau^{curt,RT},
\Delta P_\tau^{+},\Delta P_\tau^{-}, s_\tau^{up}, s_\tau^{down}\ge 0
\]

若采用 hard-ramp 版本，则删除 \(s_\tau^{up},s_\tau^{down}\) 即可。  
二元变量约束**保持不变**：

\[
u_\tau^{RT}\in\{0,1\}
\]

---

## 3.6 实时目标函数

---

### 3.6.1 原目标函数

原模型：

\[
\max Z^{RT}
=
\sum_{\tau=1}^{48}
\left[
\hat\lambda_\tau^{RT}(P_\tau^{net,RT}-\widetilde P_{t(\tau)}^{DA})
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})
-c^{curt}P_\tau^{curt,RT}
\right]\Delta t^{RT}
\]

问题在于：它仍然把 **INVALID 的 RT 价格预测**当作失衡套利信号使用。

---

### 3.6.2 修改后目标函数

依据 **Recommendation [3]**，在每个滚动窗口 \(\mathcal H_k\) 内，实时目标函数改为：

\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H_k}
\Big[
\lambda_{\tau,\text{base}}^{RT}(\Delta P_\tau^{+}-\Delta P_\tau^{-})
-\gamma_{dev}(\Delta P_\tau^{+}+\Delta P_\tau^{-})
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})
-c^{curt}P_\tau^{curt,RT}
-c^{ramp}(s_\tau^{up}+s_\tau^{down})
\Big]\Delta t^{RT}
\]

其中，**立即部署建议**为：

\[
\lambda_{\tau,\text{base}}^{RT}=0
\]

因此可简化为：

\[
\max Z_k^{RT}
=
\sum_{\tau\in\mathcal H_k}
\Big[
-\gamma_{dev}(\Delta P_\tau^{+}+\Delta P_\tau^{-})
-\frac{c^{deg}}{2}(P_\tau^{dis,RT}+P_\tau^{ch,RT}+P_\tau^{PV2B,RT})
-c^{curt}P_\tau^{curt,RT}
-c^{ramp}(s_\tau^{up}+s_\tau^{down})
\Big]\Delta t^{RT}
\]

### 修改原因与效果
- **来源**：Recommendation [3]
- **为什么修改**：\(\hat\lambda_\tau^{RT}\) 已被认定为 INVALID，不适合作为失衡交易驱动。
- **改了什么**：  
  1. 删除原先基于 \(\hat\lambda_\tau^{RT}\) 的投机性偏差收益项；  
  2. 新增绝对偏差惩罚 \(\gamma_{dev}|\Delta P_\tau^{net}|\)；  
  3. 保留退化成本与弃光成本；  
  4. 若采用 soft-ramp，再加入爬坡松弛惩罚。
- **预期效果**：实时调度从“失衡套利”转为“优先跟踪日前承诺并稳健消纳光伏”。

---

# 四、Stage 2 的 rolling-horizon 执行逻辑

**来源：Recommendation [6]**

---

## 4.1 原执行方式

原策略为：运行日开始时，使用全日预测一次性求解全部 \(48\) 个实时时段。

---

## 4.2 修改后执行方式

对每个实时时段 \(k=1,2,\dots,48\)，执行以下流程：

### Step 1：更新状态与预测
在时段 \(k\) 开始时获取：
- 当前实测 SOC：
  \[
  SOC_{k-1}^{meas}
  \]
- 更新后的实时光伏预测：
  \[
  \hat f_\tau^{PV,RT},\quad \tau\in\mathcal H_k
  \]
- 如需要保留基准偏差价值项，则更新：
  \[
  \lambda_{\tau,\text{base}}^{RT},\quad \tau\in\mathcal H_k
  \]
  但立即部署可取 \(0\)。

### Step 2：求解滚动子问题
在窗口

\[
\mathcal H_k=\{k,k+1,\dots,\min(k+H-1,48)\}
\]

上求解上述 refined RT optimization problem。

### Step 3：仅执行第一个时段决策
只执行 \(\tau=k\) 的决策：
\[
P_k^{dis,RT*},\ P_k^{ch,RT*},\ P_k^{PV,RT*},\ P_k^{PV2B,RT*},\ P_k^{curt,RT*}
\]

### Step 4：时钟前移
进入 \(k+1\) 时段，重新读取实测 SOC 和更新预测，再重复上述流程。

---

## 4.3 数学表述

在每个滚动时点 \(k\)，求解：

\[
\max Z_k^{RT}
\]

subject to all RT constraints over \(\mathcal H_k\)，并满足初值：

\[
SOC_{k-1}^{RT}=SOC_{k-1}^{meas}
\]

然后仅实施窗口首时段控制量。

### 修改原因与效果
- **原因**：报告指出 one-shot RT 求解缺乏 recourse，早期误差会贯穿全天。
- **变化**：把 Stage 2 从一次性全日求解改为滚动重优化。
- **预期效果**：显著缩短预测暴露长度，使后续时段可以纠偏。

---

# 五、完整 refined strategy 的收益核算

---

## 5.1 优化内部目标与事后收益核算的区别

这一点在 refined strategy 中仍需保留：

- **优化模型中的目标函数**用于形成更稳健的决策；
- **PJM 事后总收益核算**仍应按真实 DA/RT 结算规则计算。

因此，尽管：
- Stage 1 不再用 \(\hat\lambda_t^{DA}\) 直接驱动套利；
- Stage 2 不再用 \(\hat\lambda_\tau^{RT}\) 驱动失衡投机；

但事后真实收益仍按市场结算：

\[
\Pi^{realized}
=
\sum_{t=1}^{24}\lambda_t^{DA,real}\widetilde P_t^{DA}\Delta t^{DA}
+
\sum_{\tau=1}^{48}\lambda_\tau^{RT,real}\left(P_\tau^{net,RT,real}-\widetilde P_{t(\tau)}^{DA}\right)\Delta t^{RT}
-\text{degradation cost}
-\text{curtailment cost}
-\text{(如采用soft ramp则可记录内部惩罚但非市场现金流)}
\]

> 说明：这不是对策略逻辑的新增修改，而是对现有“优化目标 vs 事后收益核算”关系的延续说明，因此不构成额外未授权改动。

---

# 六、与原模型的逐项对比总结

---

## 6.1 Stage 1 对比

### （1）日前目标函数
- **原来**：  
  \[
  \hat\lambda_t^{DA}(P_t^{PV,DA}+P_t^{dis,DA}-P_t^{ch,DA})
  \]
  直接驱动 DA 套利。
- **现在**：  
  \[
  \lambda_{t,\text{base}}^{DA}P_t^{PV,DA}
  -c_{arb}^{DA}(P_t^{ch,DA}+P_t^{dis,DA}+P_t^{PV2B,DA})
  -\rho_{soc}|SOC_t^{DA}-SOC_{ref}|
  \]
  形成稳健承诺。  
- **来源**：Recommendation [1]

### （2）日前放电上限
- **原来**：满功率物理上限  
  \[
  P_t^{dis,DA}\le u_t^{DA}\overline P^{dis}
  \]
- **现在**：统一安全裕度 + 时变偏差降额  
  \[
  P_t^{dis,DA}\le u_t^{DA}(1-\delta_{dis}^{DA})(1-\delta_{dis,t})\overline P^{dis}
  \]
- **来源**：Recommendation [2], [5]

### （3）日前充电上限
- **原来**：  
  \[
  P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})\overline P^{ch}
  \]
- **现在**：  
  \[
  P_t^{ch,DA}+P_t^{PV2B,DA}\le (1-u_t^{DA})(1-\delta_{ch,t})\overline P^{ch}
  \]
- **来源**：Recommendation [5]

### （4）日前出口上限
- **原来**：  
  \[
  P_t^{net,DA}\le \overline P^{POI}
  \]
- **现在**：  
  \[
  P_t^{net,DA}\le (1-\delta_{exp}^{DA})\overline P^{POI}
  \]
- **来源**：Recommendation [2]

### （5）其余日前约束
- 光伏平衡、PJM 必报约束、SOC 动态、SOC 边界、POI 反向取电、非负约束：
  **保持不变**。

---

## 6.2 Stage 2 对比

### （1）实时目标函数
- **原来**：按 \(\hat\lambda_\tau^{RT}\) 追逐失衡收益。
- **现在**：按 \(\gamma_{dev}|\Delta P_\tau^{net}|\) 进行偏差风险控制，必要时加 soft-ramp 惩罚。  
- **来源**：Recommendation [3], [4]

### （2）实时偏差处理
- **原来**：只有偏差收入项，没有绝对偏差惩罚。
- **现在**：新增  
  \[
  \Delta P_\tau^+,\ \Delta P_\tau^-
  \]
  并显式惩罚
  \[
  \gamma_{dev}(\Delta P_\tau^++\Delta P_\tau^-)
  \]
- **来源**：Recommendation [3]

### （3）实时放电爬坡
- **原来**：  
  \[
  |P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}|\le \Delta P^{ramp}
  \]
- **现在**：方向性上/下爬坡，且可加入软松弛  
  \[
  P_\tau^{dis,RT}-P_{\tau-1}^{dis,RT}\le \Delta P^{up}+s_\tau^{up}
  \]
  \[
  P_{\tau-1}^{dis,RT}-P_\tau^{dis,RT}\le \Delta P^{down}+s_\tau^{down}
  \]
- **来源**：Recommendation [4]

### （4）实时求解架构
- **原来**：日初一次性求解全天。
- **现在**：每个实时时段进行滚动时域优化，只执行首时段动作。  
- **来源**：Recommendation [6]

### （5）其余实时约束
- 光伏平衡、储能功率上限、充电爬坡、SOC 动态、SOC 边界、POI 约束、非负约束：
  除滚动初值外，**保持不变**。

---

# 七、refined strategy 的完整可执行决策逻辑

最后用自然语言概括整个改进后的执行规则：

---

## Stage 1：日前承诺形成
在 D-1 日 11:00 前，基于日前光伏预测和稳健价格基线，求解一个**非投机型日前优化模型**：
1. 光伏仍按 PJM 规则进行可用出力分配与必须报价；
2. 储能充放电仍满足互斥、SOC、POI 等物理约束；
3. 但日前目标函数**不再依赖无效 DA 价格预测做套利**，而是：
   - 给光伏注入稳健价值；
   - 惩罚储能吞吐；
   - 惩罚 SOC 偏离中枢；
4. 同时对日前放电能力、出口能力加入明确安全裕度；
5. 对充放电能力再施加基于价格预测偏差压力的时段化降额。

由此得到更稳健的日前净注入承诺：

\[
\widetilde P_t^{DA},\quad t=1,\dots,24
\]

---

## Stage 2：实时承诺跟踪
进入运行日后，在每个实时时段 \(k\)：
1. 读取当前实测 SOC 和更新后的短时光伏预测；
2. 在未来 \(H=8\) 个实时时段上求解一个**滚动时域 RT 优化模型**；
3. 该模型的核心目标是：
   - 尽量跟踪日前承诺 \(\widetilde P_t^{DA}\)；
   - 最小化绝对偏差；
   - 同时控制电池退化、弃光和过度爬坡；
4. 实时模型**不再使用无效 RT 价格预测进行失衡投机**；
5. 放电爬坡采用方向区分的约束，必要时允许少量软松弛并付出惩罚；
6. 只执行当前时段的决策，然后滚动到下一时段重新求解。

---

如果你愿意，我下一步可以把以上内容进一步整理成一版**“正式论文/方案文档体例”**，即按“符号表—模型—约束编号—目标函数—算法流程图说明”的格式输出，便于直接替换你当前策略说明书。