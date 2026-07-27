以下给出**基于改进建议报告、且严格按建议编号逐项对应**的改进后完整优化模型。  
说明遵循以下原则：

- **只改动建议中明确要求改动的部分**；
- **未被建议要求修改的部分，明确标注“保持不变”**；
- **每一处改动均标注来源建议编号**；
- **不输出代码，只输出自然语言与数学模型**；
- **在保持原有预测输入形式仍为单点预测值的基础上，通过鲁棒区间、偏差校正、折减系数等方式改进策略**。

---

# 非供热燃煤机组现货+调频联合报价优化模型（改进版）

---

# 0. 改进总览

相对当前模型，改进版仅对以下部分做结构或参数修正：

1. **实时交付逻辑**由“实时出力等于预测值”改为“以预测值为中心的鲁棒区间交付约束”  
   ——来源：**建议[1]**

2. **日前出清逻辑**由“基于单点预测价格的二元阈值切换”改为“带价格不确定带的鲁棒出清逻辑”  
   ——来源：**建议[2]**

3. **调频量价补偿收益**由确定性全额计入改为**保守折减计入**  
   ——来源：**建议[3]**

4. **出清容差参数**由极小值 \(0.01\) 调整为具有实际安全死区含义的 \(\epsilon^{new}\)  
   ——来源：**建议[4]**

5. **收益项中的电价预测值**加入系统性偏差校正，并对日前收益施加保守折扣  
   ——来源：**建议[5]**

6. **不实施情景鲁棒优化升级**  
   虽然建议报告提出了建议[6]，但其定位为 **P2 下旬执行** 的后续升级方案。当前任务是在现有单场景框架下对策略逻辑做精确改进，因此**模型主体仍保持单场景优化形式不变**，仅保留建议[6]作为后续扩展方向，不纳入本次数学模型正式约束与目标。  
   ——说明：这是因为当前策略仍需输出一个与原模型同一范式下、可直接执行的优化模型；建议[6]属于范式升级，不宜与当前基础模型混合描述。  
   ——来源：**建议[6]**

---

# 1. 符号定义

---

## 1.1 集合与下标

以下集合与下标**保持不变**：

- 现货时段集合：
\[
\mathcal T=\{1,2,\dots,24\}
\]

- 调频时段集合：
\[
\mathcal S=\{1,2,3,4,5\}
\]

- 第 \(s\) 个调频时段对应的现货子集：
\[
\mathcal T_s\subset \mathcal T
\]

- 报价分段集合：
\[
\mathcal M=\{1,2,\dots,M\},\quad M=10
\]

---

## 1.2 已知参数

### 1.2.1 原有参数

原模型中的以下参数**保持不变**：

- 机组物理参数：
\[
\overline P^{rated},\; P_s^{min},\; P_s^{max},\; W_m,\; UT,\; DT,\; RU,\; RD,\; \Delta t
\]

- 成本参数：
\[
C^{SU},\; C^{NL},\; MC_m,\; P_{base},\; \overline c^E
\]

- 市场预测参数：
\[
\hat \pi_t^{DA},\; \hat \pi_t^{RT},\; \hat p_t^{RT},\; \hat f_s^{FR},\; \hat D_s^R,\; \hat K_s
\]

- 初始状态参数：
\[
u_0=1,\quad T^{on,init}\ge UT
\]

---

### 1.2.2 新增参数

#### （1）实时交付鲁棒参数  
**来源：建议[1]**

- 实时出力允许偏差带：
\[
\Delta_t^p \ge 0,\quad \forall t\in\mathcal T
\]
表示第 \(t\) 时段实时交付相对预测值 \(\hat p_t^{RT}\) 的最大允许偏差。  
推荐初值：
\[
\Delta_t^p = 110\ \text{MW}
\]
也可取区间建议值 \(100\sim120\) MW。

- 全天实时偏差预算：
\[
\Gamma_p \ge 0
\]
表示全天允许出现“偏离预测中心”的总强度预算。  
推荐初值：
\[
\Gamma_p=8
\]

---

#### （2）日前价格鲁棒出清带参数  
**来源：建议[2]**

- 日前价格不确定带宽：
\[
\Delta_t^{DA}\ge 0,\quad \forall t\in\mathcal T
\]
表示第 \(t\) 时段日前电价预测 \(\hat\pi_t^{DA}\) 的不利偏移安全带。  
推荐初值：
\[
\Delta_t^{DA}=60\ \text{元/MWh}
\]
在高波动时段可提升至 \(80\sim100\) 元/MWh。

---

#### （3）出清死区参数  
**来源：建议[4]**

- 改进后的出清容差：
\[
\epsilon>0
\]
其含义仍为“中标判定死区”，但取值从原模型的近零值改为具有抗噪作用的正安全裕量。  
推荐初值：
\[
\epsilon=10\ \text{元/MWh}
\]

---

#### （4）收益偏差校正与保守折扣参数  
**来源：建议[5]**

- 日前电价偏差校正项：
\[
b_{DA}\ge 0
\]
推荐初值：
\[
b_{DA}=2.08\ \text{元/MWh}
\]

- 实时电价保守校正项：
\[
b_{RT}\ge 0
\]
推荐初值：
\[
b_{RT}=5.0\ \text{元/MWh}
\]

- 日前收益保守折扣系数：
\[
\eta_{DA}\in(0,1]
\]
推荐初值：
\[
\eta_{DA}=0.98
\]

---

#### （5）调频补偿收益折减系数  
**来源：建议[3]**

- 调频量价补偿可兑现折减系数：
\[
\eta_{comp}\in(0,1]
\]
推荐初值：
\[
\eta_{comp}=0.5
\]

---

## 1.3 决策变量

### 1.3.1 保持不变的决策变量

以下变量**保持不变**：

- 机组状态变量：
\[
u_t,\; v_t,\; w_t
\]

- 报价变量：
\[
c_m^E
\]

- 调频变量：
\[
x_s,\; r_s^{up},\; r_s^{dn}
\]

- 日前出清辅助变量：
\[
z_{t,m},\; \delta_{t,m},\; p_t^m,\; p_t
\]

---

### 1.3.2 新增决策变量

#### （1）实时实际交付电量变量  
**来源：建议[1]**

原模型中虽在收益与补偿中隐含使用实时量，但当前逻辑将其硬绑定为预测值。改进后显式定义：

\[
p_t^{rt}\ge 0,\quad \forall t\in\mathcal T
\]

表示第 \(t\) 时段机组实时实际交付上网电力。

---

#### （2）实时偏差分解变量  
**来源：建议[1]**

为将“预测中心 + 有界偏差 + 预算控制”线性化，引入：

\[
\xi_t^+\ge 0,\quad \xi_t^-\ge 0,\quad \forall t\in\mathcal T
\]

其中：
- \(\xi_t^+\)：相对预测实时出力的正偏差；
- \(\xi_t^-\)：相对预测实时出力的负偏差。

于是：
\[
p_t^{rt}=\hat p_t^{RT}u_t+\xi_t^+-\xi_t^-
\]

---

### 1.3.3 与补偿相关变量

原模型中补偿收益辅助量若已存在，则其定义**保持不变**；为保证模型完整性，写成：

\[
Q_t^{over}\ge 0,\quad Q_t^{under}\ge 0,\quad \forall t
\]

分别表示：

- 超发偏差电量：
\[
Q_t^{over}=\max(0,p_t^{rt}-p_t)\Delta t
\]

- 欠发偏差电量：
\[
Q_t^{under}=\max(0,p_t-p_t^{rt})\Delta t
\]

补偿收益分项：
\[
R_t^{comp,up}\ge 0,\quad R_t^{comp,dn}\ge 0,\quad \forall t
\]

这一部分的结构**保持不变**，仅对其在目标函数中的计入方式做折减。  
——来源：建议[3]

---

# 2. 目标函数

---

## 2.1 改进后的总目标

\[
\boxed{
\max\ \Pi
=
\Pi^{DA,new}
+\Pi^{RT,new}
+\Pi^{FR}
+\Pi^{comp,new}
-C^{gen}
-C^{start}
-C^{NL,total}
}
\]

与原模型相比：

- \(\Pi^{FR}, C^{gen}, C^{start}, C^{NL,total}\) 的结构**保持不变**；
- \(\Pi^{DA}\) 改为带偏差校正与保守折扣的 \(\Pi^{DA,new}\)；  
  ——来源：建议[5]
- \(\Pi^{RT}\) 改为使用鲁棒实时交付量 \(p_t^{rt}\) 且实时价格做保守校正的 \(\Pi^{RT,new}\)；  
  ——来源：建议[1]、建议[5]
- \(\Pi^{comp}\) 改为保守折减计入的 \(\Pi^{comp,new}\)。  
  ——来源：建议[3]

---

## 2.2 日前电能量收益

### 改动前
\[
\Pi^{DA}=\sum_{t=1}^{24}\hat\pi_t^{DA}p_t\Delta t
\]

### 改动后
\[
\Pi^{DA,new}
=
\eta_{DA}\sum_{t=1}^{24}\left(\hat\pi_t^{DA}-b_{DA}\right)p_t\Delta t
\]

**来源：建议[5]**

### 经济含义

- \(\hat\pi_t^{DA}-b_{DA}\)：将日前价格点预测做向下偏差修正，反映历史上价格预测存在乐观偏差；
- \(\eta_{DA}\)：对日前收益再施加统一保守折扣，避免模型对点预测收益过度精算；
- \(p_t\)：仍表示日前出清电量，受报价与机组约束共同决定。

该项仍然是日前市场的主体收入，但不再把预测价视为可无误兑现的确定值，而是按“**修正后的有效价格**”计入。

---

## 2.3 实时偏差结算收益

### 改动前
\[
\Pi^{RT}
=
\sum_{t=1}^{24}\hat\pi_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]

该式隐含将实时量硬等于预测值。

### 改动后
\[
\Pi^{RT,new}
=
\sum_{t=1}^{24}\left(\hat\pi_t^{RT}-b_{RT}\right)\left(p_t^{rt}-p_t\right)\Delta t
\]

**来源：建议[1]、建议[5]**

### 经济含义

- \(p_t^{rt}\) 不再被视为等于 \(\hat p_t^{RT}\)，而是由鲁棒区间交付约束内生决定；
- \(\hat\pi_t^{RT}-b_{RT}\) 是保守修正后的实时结算价格；
- \((p_t^{rt}-p_t)\Delta t\) 表示实时相对日前计划的偏差电量：
  - 若 \(p_t^{rt}>p_t\)，为超发偏差；
  - 若 \(p_t^{rt}<p_t\)，为欠发偏差。

该改动的因果逻辑是：  
由于 \(\hat p_t^{RT}\) 预测失效，继续硬绑定将系统性高估偏差收益，因此必须先把实时交付改为鲁棒可交付集合，再对实时电价做保守修正。预期效果是削弱对错误实时路径的套利依赖。

---

## 2.4 调频里程收益

\[
\Pi^{FR}
=
\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

**保持不变。**

原因：改进建议中未要求修改调频里程收益本身的结构，仅指出补偿收益和实时交付逻辑存在高估问题。  
因此该项**严格保持原模型不变**。

---

## 2.5 调频量价补偿收益

### 改动前
\[
\Pi^{comp}
=
\sum_{t=1}^{24}\left(R_t^{comp,up}+R_t^{comp,dn}\right)
\]

### 改动后
\[
\Pi^{comp,new}
=
\eta_{comp}\sum_{t=1}^{24}\left(R_t^{comp,up}+R_t^{comp,dn}\right)
\]

其中
\[
\eta_{comp}\in[0.4,0.7],\quad \text{推荐 } \eta_{comp}=0.5
\]

**来源：建议[3]**

### 经济含义

原模型把补偿收益视为可精确套利、可全额兑现的确定收入；改进后仅把其中
\[
\eta_{comp}
\]
比例计入目标函数，表示：

- 补偿收益的实现依赖于实时价格、实时交付偏差、边际段识别等多个高误差环节；
- 因此日前优化不应把其作为100%可兑现收益；
- 折减系数 \(\eta_{comp}\) 代表补偿收益的**可兑现概率修正/保守实现比例**。

注意：  
**补偿收益的计算公式本身保持不变**，仅改变其在目标中的权重。这样符合“最小改动原则”。  
——来源：建议[3]

---

## 2.6 成本项

以下成本项**保持不变**：

### 发电燃料成本
\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t
\]

### 启动费用
\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

### 空载费用
\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

---

# 3. 约束条件

---

## 3.1 机组启停逻辑

以下约束**保持不变**：

\[
v_t-w_t=u_t-u_{t-1},\quad \forall t
\tag{C1}
\]

\[
v_t+w_t\le 1,\quad \forall t
\tag{C2}
\]

---

## 3.2 最小开停机时间

以下约束**保持不变**：

\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau \ge UT\cdot v_t,\quad \forall t
\tag{C3}
\]

\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT\cdot w_t,\quad \forall t
\tag{C4}
\]

\[
u_0=1,\quad T^{on,init}\ge UT
\tag{C5}
\]

---

## 3.3 日前出力上下限

以下约束**保持不变**：

\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\quad \forall t
\tag{C6}
\]

\[
P_s^{min}=0.30\cdot \overline P^{rated},\quad \forall s
\tag{C7}
\]

\[
P_s^{max}=\overline P^{rated},\quad \forall s
\tag{C8}
\]

---

## 3.4 爬坡约束

以下约束**保持不变**：

\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}\cdot v_t,\quad \forall t
\tag{C9}
\]

\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}\cdot w_t,\quad \forall t
\tag{C10}
\]

---

## 3.5 报价曲线单调约束

\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\tag{C11}
\]

**保持不变。**

说明：建议[2]指出该约束与单点出清逻辑叠加后导致敏感性高，但**并未要求删除或改变单调报价约束本身**，因此此处必须保持不变。

---

## 3.6 固定段宽参数约束

以下约束**保持不变**：

\[
W_m>0,\quad \forall m
\tag{C12}
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\quad \forall s
\tag{C12a}
\]

---

## 3.7 日前出清逻辑约束（改进）

这一部分是本次核心改动之一。

---

### 3.7.1 改动前逻辑

原模型采用单点阈值判定：

\[
z_{t,m}=1 \Leftrightarrow \hat\pi_t^{DA}-c_m^E\ge \epsilon
\]

本质上是“**预测价高于报价即中标**”，对 \(\hat\pi_t^{DA}\) 误差高度敏感。

---

### 3.7.2 改动后逻辑：鲁棒区间出清  
**来源：建议[2]，并结合建议[4]更新 \(\epsilon\)**

引入日前价格不确定带：

\[
\pi_t^{DA}\in[\hat\pi_t^{DA}-\Delta_t^{DA},\ \hat\pi_t^{DA}+\Delta_t^{DA}]
\]

建模思想改为：

- 只有当**即使价格向不利方向下降一个误差带**后，仍然高于报价时，该段才视为“稳健全中标”；
- 边际段只允许出现在预测价附近的不确定带内。

---

### 3.7.3 鲁棒完全中标判定

将原约束 (C13) 替换为：

\[
\hat\pi_t^{DA}-\Delta_t^{DA}-c_m^E \le \overline c^E\cdot z_{t,m},\quad \forall t,m
\tag{C13-R1}
\]

\[
\hat\pi_t^{DA}-\Delta_t^{DA}-c_m^E
\ge
\epsilon+(\epsilon-\overline c^E)(1-z_{t,m}),\quad \forall t,m
\tag{C13-R2}
\]

其含义是：

若 \(z_{t,m}=1\)，则必须满足
\[
\hat\pi_t^{DA}-\Delta_t^{DA}-c_m^E\ge \epsilon
\]
即在最不利价格偏移下仍留有死区裕量，才允许该段认定为全中标。

---

### 3.7.4 边际段约束

原边际段约束保留其基本结构：

\[
\delta_{t,m}\le 1-z_{t,m},\quad \forall t,m
\tag{C14a}
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\quad \forall t
\tag{C14b}
\]

并增加“边际段只能处于不确定带内”的鲁棒辅助约束：  
**来源：建议[2]**

\[
\delta_{t,m}=1 \Rightarrow |\hat\pi_t^{DA}-c_m^E|\le \Delta_t^{DA}+\epsilon
\tag{C14c-logic}
\]

为便于模型表达，可写成等价的双边大M形式：

\[
\hat\pi_t^{DA}-c_m^E \le \Delta_t^{DA}+\epsilon + \overline c^E(1-\delta_{t,m}),\quad \forall t,m
\tag{C14c1}
\]

\[
c_m^E-\hat\pi_t^{DA} \le \Delta_t^{DA}+\epsilon + \overline c^E(1-\delta_{t,m}),\quad \forall t,m
\tag{C14c2}
\]

这样可确保只有当报价与预测价格足够接近、位于不确定带内时，某段才可被视为边际段。

---

### 3.7.5 各段中标出力

以下结构**保持不变**：

\[
p_t^m \ge W_m(z_{t,m}+u_t-1),\quad \forall t,m
\tag{C15a}
\]

\[
p_t^m \le W_m(z_{t,m}+\delta_{t,m}),\quad \forall t,m
\tag{C15b}
\]

\[
p_t^m \le W_m u_t,\quad \forall t,m
\tag{C15c}
\]

---

### 3.7.6 报价段连续性

以下约束**保持不变**：

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\quad \forall t,\; m=1,\dots,M-1
\tag{C16}
\]

---

### 3.7.7 日前出清总出力

以下约束**保持不变**：

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\tag{C17}
\]

---

## 3.8 实时交付约束（改进）

这一部分替代原模型“实时出力硬绑定”为预测值的做法，是本次最重要结构改动。

---

### 3.8.1 改动前逻辑

原模型隐含：
\[
p_t^{rt}=\hat p_t^{RT}\cdot u_t
\]

即只要开机，实时交付就必须精确等于预测值。这一做法已被建议报告认定为不合理。

---

### 3.8.2 改动后逻辑：鲁棒区间交付  
**来源：建议[1]**

引入偏差分解关系：

\[
p_t^{rt}=\hat p_t^{RT}u_t+\xi_t^+-\xi_t^-,\quad \forall t
\tag{C17b-R1}
\]

其含义是：实时交付以预测值为中心，但允许上下偏离。

---

### 3.8.3 单时段偏差界

\[
0\le \xi_t^+ \le \Delta_t^p u_t,\quad \forall t
\tag{C17b-R2}
\]

\[
0\le \xi_t^- \le \Delta_t^p u_t,\quad \forall t
\tag{C17b-R3}
\]

这保证：

- 若 \(u_t=0\)，则 \(\xi_t^+=\xi_t^-=0\)，并进一步推得 \(p_t^{rt}=0\)；
- 若 \(u_t=1\)，则实时交付可在预测值周围波动，但幅度不超过 \(\Delta_t^p\)。

---

### 3.8.4 实时交付物理上下限

\[
P_{s(t)}^{min}u_t\le p_t^{rt}\le P_{s(t)}^{max}u_t,\quad \forall t
\tag{C17b-R4}
\]

该式确保鲁棒交付量始终服从机组物理可交付边界。

---

### 3.8.5 全天偏差预算

\[
\sum_{t=1}^{24}\frac{\xi_t^++\xi_t^-}{\Delta_t^p}\le \Gamma_p
\tag{C17b-R5}
\]

若 \(\Delta_t^p\) 分时不同，则该式表示标准化偏差的总预算约束；若统一取值，则表示全天只能有有限数量或有限强度的偏离时段。

---

### 3.8.6 与原模型的关系

- 原先“等于预测值”的两条硬绑定约束**删除**；
- 改为“中心预测 + 区间偏差 + 预算控制”的鲁棒交付逻辑；
- 原机组出力上下限仍保留，只是对实时量 \(p_t^{rt}\) 再补充了相应边界。

---

## 3.9 偏差电量定义

该部分用于补偿收益与实时结算，原模型已有相同经济含义；为形成完整可执行逻辑，明确写为：

\[
Q_t^{over}\ge (p_t^{rt}-p_t)\Delta t,\quad \forall t
\tag{C23a}
\]

\[
Q_t^{over}\ge 0,\quad \forall t
\tag{C23b}
\]

\[
Q_t^{under}\ge (p_t-p_t^{rt})\Delta t,\quad \forall t
\tag{C23c}
\]

\[
Q_t^{under}\ge 0,\quad \forall t
\tag{C23d}
\]

若模型中采用“精确定义”方式，则可理解为：
\[
Q_t^{over}=\max(0,p_t^{rt}-p_t)\Delta t,\quad
Q_t^{under}=\max(0,p_t-p_t^{rt})\Delta t
\]

**该部分结构保持不变，仅因 \(p_t^{rt}\) 定义变化而自动变化。**  
——来源：建议[1]的传导结果；不是新增建模思想。

---

## 3.10 调频市场约束

以下约束**保持不变**：

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\quad \forall s
\tag{C18}
\]

\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\quad \forall t
\tag{C19a}
\]

\[
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\quad \forall t
\tag{C19b}
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline P^{rated}x_s,\quad \forall s
\tag{C20}
\]

\[
x_s\le u_t,\quad \forall t\in\mathcal T_s,\forall s
\tag{C21}
\]

说明：改进建议未要求修改调频预留容量与参与条件的物理约束，因此全部保持不变。

---

## 3.11 补偿收益计算约束

### 3.11.1 保持原有计算结构不变  
**来源：建议[3]要求仅将其从确定性套利项改为保守折减/情景期望项；本次采用保守折减，不改计算结构**

因此以下定义保持原逻辑：

上调补偿：
\[
R_t^{comp,up}
=
Q_t^{over}
\cdot
\left[
\min\!\left(c_{m^*(t)}^E,\;1.2P_{base}\right)-\hat\pi_t^{RT}
\right]^+
\tag{C24a}
\]

下调补偿：
\[
R_t^{comp,dn}
=
Q_t^{under}
\cdot
\left[
\hat\pi_t^{RT}-\max\!\left(c_{m^*(t)}^E,\;0.85P_{base}\right)
\right]^+
\tag{C24b}
\]

其中 \(m^*(t)\) 表示第 \(t\) 时段边际段索引。  
若无边际段，则可按原模型既有逻辑选取相应边际报价口径。此部分**保持不变**。

需要强调的是：  
**建议[3]并未要求改变补偿计算规则本身，只要求改变其在目标中的使用口径**。因此本模型仅对 \(\Pi^{comp}\) 加折减，不改补偿计算结构。

---

## 3.12 变量域

原变量域基础上补充新增变量，得到：

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\tag{C22a}
\]

\[
c_m^E,\; r_s^{up},\; r_s^{dn},\; p_t^m,\; p_t,\; p_t^{rt},\; \xi_t^+,\; \xi_t^-,\; Q_t^{over},\; Q_t^{under},\; R_t^{comp,up},\; R_t^{comp,dn}\ge 0
\tag{C22b}
\]

---

# 4. 改进后的完整目标函数展开式

将改进后所有目标项合并，可得：

\[
\max\ \Pi
=
\underbrace{
\eta_{DA}\sum_{t=1}^{24}(\hat\pi_t^{DA}-b_{DA})p_t\Delta t
}_{\Pi^{DA,new}}
\]

\[
+\underbrace{
\sum_{t=1}^{24}(\hat\pi_t^{RT}-b_{RT})(p_t^{rt}-p_t)\Delta t
}_{\Pi^{RT,new}}
\]

\[
+\underbrace{
\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
}_{\Pi^{FR}}
\]

\[
+\underbrace{
\eta_{comp}\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
}_{\Pi^{comp,new}}
\]

\[
-\underbrace{
\sum_{t=1}^{24}\left(MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m\right)\Delta t
}_{C^{gen}}
-\underbrace{
C^{SU}\sum_{t=1}^{24}v_t
}_{C^{start}}
-\underbrace{
C^{NL}\sum_{t=1}^{24}u_t
}_{C^{NL,total}}
\]

---

# 5. 决策流程说明（改进后完整可执行逻辑）

为确保“完整性原则”，将模型的决策逻辑按全时段与全情形表述如下：

---

## 步骤1：机组启停与物理运行边界决策

模型首先在全天 24 个时段上共同决定：

- 是否开机 \(u_t\)
- 是否启动 \(v_t\)
- 是否停机 \(w_t\)

并同时满足：

- 最小开停机时间；
- 日前出力上下限；
- 爬坡约束；
- 调频参与对出力空间的压缩约束。

这一部分**保持原逻辑不变**。

---

## 步骤2：电能量报价曲线决策

模型对 10 段报价
\[
c_1^E,\dots,c_M^E
\]
进行联合优化，并满足单调非降约束。  
这一部分**保持原逻辑不变**。

---

## 步骤3：日前出清量判定改为鲁棒判定

相较原策略的“单点预测价触发中标”，改进后采用：

- 若
\[
\hat\pi_t^{DA}-\Delta_t^{DA}\ge c_m^E+\epsilon
\]
则第 \(m\) 段可认定为稳健全中标；

- 若某段报价仅在
\[
|\hat\pi_t^{DA}-c_m^E|\le \Delta_t^{DA}+\epsilon
\]
附近，则其才可作为边际段。

这意味着日前出清量 \(p_t\) 不再对单点价格误差作出过于尖锐的二元翻转响应。  
——来源：建议[2]、建议[4]

---

## 步骤4：实时交付量按鲁棒区间内生选择

相较原策略中
\[
p_t^{rt}=\hat p_t^{RT}u_t
\]
的硬绑定，改进后模型允许实时交付围绕预测值浮动：

\[
p_t^{rt}=\hat p_t^{RT}u_t+\xi_t^+-\xi_t^-
\]

并满足：

- 单时段最大偏移不超过 \(\Delta_t^p\)；
- 全日总偏离程度不超过 \(\Gamma_p\)；
- 实时交付仍受机组物理上下限约束。

这使模型不再把失效预测值直接当作必然交付结果。  
——来源：建议[1]

---

## 步骤5：收益按“保守可实现口径”计入

- 日前收益使用偏差修正后的价格，并乘以折扣系数 \(\eta_{DA}\)；
- 实时收益使用偏差修正后的实时价格；
- 调频补偿收益只按 \(\eta_{comp}\) 比例计入；
- 调频里程收益、发电成本、启动成本、空载成本保持原口径。

这使整个目标函数由“点预测精确套利”转为“保守收益最大化”。  
——来源：建议[3]、建议[5]

---

# 6. 与原模型的差异对比说明

以下按建议编号逐项给出“为什么这样改、改了什么、预期效果是什么”。

---

## 差异1：实时出力逻辑修改  
**来源：建议[1]**

### 改动前
\[
p_t^{rt}=\hat p_t^{RT}u_t
\]

### 改动后
\[
p_t^{rt}=\hat p_t^{RT}u_t+\xi_t^+-\xi_t^-
\]
\[
0\le \xi_t^+,\xi_t^-\le \Delta_t^p u_t
\]
\[
\sum_t \frac{\xi_t^++\xi_t^-}{\Delta_t^p}\le \Gamma_p
\]

### 为什么这样改
因为 \( \hat p_t^{RT}\) 的预测误差已被评估为失效，继续将其硬绑定为实时交付值，会把错误直接传导到实时收益、偏差电量、补偿收益中。

### 改了什么
把“等于预测值”的硬约束改成“围绕预测中心的鲁棒区间约束”。

### 预期效果
降低模型对实时出力预测误差的敏感性，避免偏差收益和补偿收益被系统性高估。

---

## 差异2：日前出清判定逻辑修改  
**来源：建议[2]**

### 改动前
\[
z_{t,m}=1 \Leftrightarrow \hat\pi_t^{DA}-c_m^E\ge \epsilon
\]

### 改动后
全中标需满足：
\[
\hat\pi_t^{DA}-\Delta_t^{DA}-c_m^E\ge \epsilon
\]

边际段仅允许位于：
\[
|\hat\pi_t^{DA}-c_m^E|\le \Delta_t^{DA}+\epsilon
\]

### 为什么这样改
因为日前电价预测存在厚尾误差，单点阈值切换会引发 \(z,\delta,p_t^m,p_t\) 的离散翻转，并通过单调报价约束放大为整条报价曲线跳变。

### 改了什么
把“单点价格是否高于报价”的中标规则，改成“考虑一个不利价格误差带后是否仍中标”的稳健规则。

### 预期效果
减少中标状态误切换，抑制报价跳变和出清量剧烈波动。

---

## 差异3：调频补偿收益口径修改  
**来源：建议[3]**

### 改动前
\[
\Pi^{comp}=\sum_t(R_t^{comp,up}+R_t^{comp,dn})
\]

### 改动后
\[
\Pi^{comp,new}
=
\eta_{comp}\sum_t(R_t^{comp,up}+R_t^{comp,dn})
\]

### 为什么这样改
补偿收益并非日前可精确兑现的确定性套利项，其实现依赖失真的实时出力、实时价格和边际段识别，直接全额计入会放大利润虚高。

### 改了什么
不改补偿规则，只改其在目标中的计入比例。

### 预期效果
降低模型对补偿价差套利的过度依赖。

---

## 差异4：出清容差参数调整  
**来源：建议[4]**

### 改动前
\[
\epsilon=0.01
\]

### 改动后
\[
\epsilon=10\ \text{元/MWh}
\]
推荐范围 \(8\sim15\)。

### 为什么这样改
原容差几乎无法吸收任何预测误差，导致边界段极易翻转。

### 改了什么
仅调整参数值，不改变结构。

### 预期效果
为中标/未中标切换提供明确死区，降低边缘噪声触发。

---

## 差异5：收益偏差校正与保守折扣  
**来源：建议[5]**

### 改动前
\[
\Pi^{DA}=\sum_t \hat\pi_t^{DA}p_t\Delta t
\]
\[
\Pi^{RT}=\sum_t \hat\pi_t^{RT}(p_t^{rt}-p_t)\Delta t
\]

### 改动后
\[
\Pi^{DA,new}
=
\eta_{DA}\sum_t (\hat\pi_t^{DA}-b_{DA})p_t\Delta t
\]

\[
\Pi^{RT,new}
=
\sum_t (\hat\pi_t^{RT}-b_{RT})(p_t^{rt}-p_t)\Delta t
\]

### 为什么这样改
历史回测已表明收益侧按点预测精算存在系统性乐观偏差，需要显式扣除。

### 改了什么
对价格做偏差修正，并对日前收益乘以保守折扣。

### 预期效果
缓解整体利润高估，改善样本外表现。

---

## 差异6：关于情景鲁棒优化升级  
**来源：建议[6]**

### 本次处理方式
**保持当前单场景优化框架不变**，不在本次正式模型中展开情景复制与 CVaR 风险项。

### 原因
建议[6]属于后续范式升级，不是本次在当前模型上做“最小必要改动”所必须立即纳入的部分；同时其实施依赖建议[1]、[2]、[3]先完成局部降敏与参数校准。

### 说明
因此，本次模型是“**单场景鲁棒化改进版**”，而不是“多情景风险优化版”。

---

# 7. 改进后模型的完整数学表达

汇总后，改进版模型可表述为：

---

## 目标函数

\[
\max\ \Pi
=
\eta_{DA}\sum_{t=1}^{24}(\hat\pi_t^{DA}-b_{DA})p_t\Delta t
+
\sum_{t=1}^{24}(\hat\pi_t^{RT}-b_{RT})(p_t^{rt}-p_t)\Delta t
\]
\[
+
\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
+
\eta_{comp}\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]
\[
-
\sum_{t=1}^{24}\left(MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m\right)\Delta t
-
C^{SU}\sum_{t=1}^{24}v_t
-
C^{NL}\sum_{t=1}^{24}u_t
\]

---

## 约束条件

### 机组启停与运行

\[
v_t-w_t=u_t-u_{t-1},\quad \forall t
\]
\[
v_t+w_t\le 1,\quad \forall t
\]
\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau \ge UT v_t,\quad \forall t
\]
\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT w_t,\quad \forall t
\]
\[
u_0=1,\quad T^{on,init}\ge UT
\]
\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\quad \forall t
\]
\[
p_t-p_{t-1}\le RUu_{t-1}+P_{s(t)}^{min}v_t,\quad \forall t
\]
\[
p_{t-1}-p_t\le RDu_t+P_{s(t)}^{min}w_t,\quad \forall t
\]

### 报价曲线

\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]
\[
W_m>0,\quad \forall m
\]
\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\quad \forall s
\]

### 鲁棒日前出清

\[
\hat\pi_t^{DA}-\Delta_t^{DA}-c_m^E \le \overline c^E z_{t,m},\quad \forall t,m
\]
\[
\hat\pi_t^{DA}-\Delta_t^{DA}-c_m^E
\ge
\epsilon+(\epsilon-\overline c^E)(1-z_{t,m}),\quad \forall t,m
\]
\[
\delta_{t,m}\le 1-z_{t,m},\quad \forall t,m
\]
\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\quad \forall t
\]
\[
\hat\pi_t^{DA}-c_m^E \le \Delta_t^{DA}+\epsilon+\overline c^E(1-\delta_{t,m}),\quad \forall t,m
\]
\[
c_m^E-\hat\pi_t^{DA} \le \Delta_t^{DA}+\epsilon+\overline c^E(1-\delta_{t,m}),\quad \forall t,m
\]
\[
p_t^m \ge W_m(z_{t,m}+u_t-1),\quad \forall t,m
\]
\[
p_t^m \le W_m(z_{t,m}+\delta_{t,m}),\quad \forall t,m
\]
\[
p_t^m \le W_m u_t,\quad \forall t,m
\]
\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\quad \forall t,m=1,\dots,M-1
\]
\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\]

### 鲁棒实时交付

\[
p_t^{rt}=\hat p_t^{RT}u_t+\xi_t^+-\xi_t^-,\quad \forall t
\]
\[
0\le \xi_t^+ \le \Delta_t^p u_t,\quad \forall t
\]
\[
0\le \xi_t^- \le \Delta_t^p u_t,\quad \forall t
\]
\[
P_{s(t)}^{min}u_t\le p_t^{rt}\le P_{s(t)}^{max}u_t,\quad \forall t
\]
\[
\sum_{t=1}^{24}\frac{\xi_t^++\xi_t^-}{\Delta_t^p}\le \Gamma_p
\]

### 偏差电量与补偿计算

\[
Q_t^{over}\ge (p_t^{rt}-p_t)\Delta t,\quad \forall t
\]
\[
Q_t^{over}\ge 0,\quad \forall t
\]
\[
Q_t^{under}\ge (p_t-p_t^{rt})\Delta t,\quad \forall t
\]
\[
Q_t^{under}\ge 0,\quad \forall t
\]

补偿计算公式保持原规则：
\[
R_t^{comp,up}
=
Q_t^{over}
\cdot
\left[
\min(c_{m^*(t)}^E,1.2P_{base})-\hat\pi_t^{RT}
\right]^+
\]
\[
R_t^{comp,dn}
=
Q_t^{under}
\cdot
\left[
\hat\pi_t^{RT}-\max(c_{m^*(t)}^E,0.85P_{base})
\right]^+
\]

### 调频约束

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\quad \forall s
\]
\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\quad \forall t
\]
\[
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\quad \forall t
\]
\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline P^{rated}x_s,\quad \forall s
\]
\[
x_s\le u_t,\quad \forall t\in\mathcal T_s,\forall s
\]

### 变量域

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\]
\[
c_m^E,r_s^{up},r_s^{dn},p_t^m,p_t,p_t^{rt},\xi_t^+,\xi_t^-,Q_t^{over},Q_t^{under},R_t^{comp,up},R_t^{comp,dn}\ge 0
\]

---

如果你愿意，我下一步可以继续帮你把上述内容整理成**论文/汇报可直接粘贴的标准章节格式**，例如：

1. **“改进前—改进后”对照表版本**  
2. **正式报告版 LaTeX 排版文本**  
3. **只保留最终模型、不写解释的精简数学版**