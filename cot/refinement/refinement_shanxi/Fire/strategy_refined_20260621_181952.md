以下给出**严格依据建议[1]–[6]**改进后的完整优化模型。  
说明原则如下：

- **仅改动建议明确要求改动的部分**；
- **未被建议要求修改的逻辑，均明确标注“保持不变”**；
- 每一处改动均标注**来源建议编号**；
- 在保持原有预测输入形式仍为**单点预测值**的前提下，通过**保守折减、权重削弱、可再调度、滚动两阶段**等方式进行改进；
- 不输出代码，仅给出**可执行的自然语言+数学模型**。

---

# 改进后的非供热燃煤机组“日前现货+调频”联合报价优化模型

---

# 0. 改进总览

基于建议报告，改进后的策略分为两层：

- **第一阶段（日前阶段）**：形成保守的电能量报价、开停机、日前出力、调频参与计划；
- **第二阶段（日内滚动阶段）**：在日前决策给定后，滚动优化实时再调度出力与偏差变量。

其中：

- **建议[1]**：弱化/删除失效实时预测驱动的套利收益；
- **建议[2]**：将实时出力从“硬绑定预测值”改为“可再调度变量”；
- **建议[3]**：用保守有效日前价格替代原始点预测触发出清；
- **建议[4]**：对日前价格做系统偏差校正，并压缩报价搜索区间；
- **建议[5]**：对出力上界与降坡约束加入安全裕量；
- **建议[6]**：由单阶段确定性模型升级为“日前保守+日内滚动修正”的两阶段/滚动框架。

---

# 1. 符号定义

---

## 1.1 集合与下标

以下集合**保持不变**：

- 现货时段集合  
  \[
  \mathcal T=\{1,2,\dots,24\}
  \]
- 调频时段集合  
  \[
  \mathcal S=\{1,2,3,4,5\}
  \]
- 第 \(s\) 个调频时段对应的现货子集 \(\mathcal T_s\subseteq \mathcal T\)
- 报价分段集合  
  \[
  \mathcal M=\{1,2,\dots,M\},\quad M=10
  \]

### 新增滚动阶段索引（来源：建议[6]）
为描述两阶段/滚动优化，引入：

- \(\mathcal K\)：日内滚动重优化时点集合；
- \(k\in\mathcal K\)：滚动优化轮次索引；
- \(\mathcal T^{(k)}\subseteq \mathcal T\)：在第 \(k\) 次滚动时尚未执行、需要再优化的剩余时段集合。

> 说明：建议[6]要求升级为滚动鲁棒/两阶段优化框架，因此新增滚动索引；原24小时时段定义保持不变。

---

## 1.2 已知参数

### 1.2.1 原有机组物理参数
以下参数**保持不变**：

\[
\overline P^{rated},\;
P_s^{min},\;
P_s^{max},\;
W_m,\;
UT,\;
DT,\;
RU,\;
RD,\;
\Delta t
\]

且仍有：

\[
P_s^{min}=0.30\,\overline P^{rated},\qquad
P_s^{max}=\overline P^{rated}
\]

---

### 1.2.2 原有成本参数
以下参数**保持不变**：

\[
C^{SU},\; C^{NL},\; MC_m,\; P_{base}
\]

原始市场规则报价上限 \(\overline c^E=1500\) 元/MWh **保持不变作为规则上限参数**，但有效优化上界将按建议[4]另行收紧。

---

### 1.2.3 原有市场预测参数
以下预测输入形式**保持不变，仍为单点预测值输入**：

\[
\hat\pi_t^{DA},\quad
\hat\pi_t^{RT},\quad
\hat p_t^{RT},\quad
\hat f_s^{FR},\quad
\hat D_s^R,\quad
\hat K_s
\]

但其使用方式将按建议[1][2][3][4][6]调整。

---

### 1.2.4 新增稳健化参数

#### （1）日前价格偏差与波动参数（来源：建议[3][4]）

\[
b_{DA}\ge 0
\]
日前电价系统偏差校正值，推荐
\[
b_{DA}=26.18\ \text{元/MWh}
\]

\[
\sigma_{DA}\ge 0
\]
日前电价误差波动刻画参数，推荐
\[
\sigma_{DA}=163.43\ \text{元/MWh}
\]

\[
\kappa_{DA}\ge 0
\]
日前价格保守折减系数，推荐
\[
\kappa_{DA}=0.5
\]

\[
\epsilon^{safe}>0
\]
保守出清判定阈值，替代原 \(\epsilon\) 的极小值逻辑，推荐
\[
\epsilon^{safe}\in[5,10],\quad \text{初值 }5\ \text{元/MWh}
\]

据此定义**保守有效日前价格**：

\[
\pi_t^{DA,eff}=\hat\pi_t^{DA}-b_{DA}-\kappa_{DA}\sigma_{DA},\qquad \forall t
\]

> 因果逻辑：建议[3][4]指出 \(\hat\pi_t^{DA}\) 具有系统性高估和厚尾误差，因此不能直接触发二元出清，需要先纠偏再保守折减。

---

#### （2）有效报价上界（来源：建议[4]）

\[
\overline c^{E,eff}
\]
有效优化报价上界，满足
\[
\overline c^{E,eff}\le \overline c^E
\]
推荐取值：
\[
\overline c^{E,eff}=800\ \text{元/MWh}
\]

> 说明：规则上限1500元/MWh不变，但优化搜索区间按建议[4]压缩至更稳健区间。

---

#### （3）实时收益折减权重（来源：建议[1]）

\[
\alpha_{RT}\in[0,1]
\]
实时偏差收益权重，推荐
\[
\alpha_{RT}=0
\]

\[
\alpha_{comp}\in[0,1]
\]
调频补偿收益权重，推荐
\[
\alpha_{comp}=0
\]

若阶段性必须保留，则可取：
\[
\alpha_{RT}=0.2,\qquad \alpha_{comp}=0.1
\]

> 因果逻辑：建议[1]要求切断失效实时预测驱动的套利链条，因此将实时套利项删除或显著折减。

---

#### （4）实时再调度惩罚参数（来源：建议[2]）

\[
\lambda_{dev}\ge 0
\]
单位再调度偏差惩罚系数，推荐
\[
\lambda_{dev}\in[80,150]\ \text{元/MWh},\quad \text{初值 }80
\]

> 因果逻辑：建议[2]要求 \(p_t^{rt}\) 可调，但为避免模型无成本地大幅偏离日前计划，引入温和再调度惩罚。

---

#### （5）安全裕量参数（来源：建议[5]）

\[
\eta_P\ge 0
\]
日前出力上界预留裕量，推荐
\[
\eta_P=0.05\,\overline P^{rated}
\]

\[
\eta_R\ge 0
\]
降坡能力预留缓冲，推荐
\[
\eta_R=0.10\,RD
\]

> 因果逻辑：建议[5]要求在高价误判后避免物理边界撞线，因此收紧出力上界和降坡可用边界。

---

#### （6）滚动优化参数（来源：建议[6]）

\[
H^{roll}
\]
滚动优化窗口长度，推荐
\[
H^{roll}=4\text{h 或 }6\text{h}
\]

\[
U^{DA}_{price}\ge 0
\]
日前价格不确定性尺度，推荐
\[
U^{DA}_{price}=122\ \text{元/MWh}
\]

\[
U^{RT}_{output}\ge 0
\]
实时出力不确定性尺度，推荐
\[
U^{RT}_{output}=90\ \text{MW}
\]

> 说明：建议[6]给出区间/误差球的建议口径。本文在保持单点输入前提下，主要通过两阶段滚动和保守等价参数落地。

---

## 1.3 决策变量

---

### 1.3.1 日前阶段变量

#### 机组状态变量
以下变量**保持不变**：

\[
u_t,\; v_t,\; w_t
\]

#### 电能量报价变量
原报价变量保留，但定义域上界调整（来源：建议[4]）：

\[
c_m^E \in [0,\overline c^{E,eff}],\qquad \forall m
\]

#### 调频变量
以下变量**保持不变**：

\[
x_s,\; r_s^{up},\; r_s^{dn}
\]

#### 日前出清中间变量
以下变量**保持不变**：

\[
z_{t,m},\; \delta_{t,m},\; p_t^m,\; p_t
\]

---

### 1.3.2 日内滚动阶段变量

#### 实时实际出力变量（来源：建议[2][6]）

\[
p_t^{rt}\ge 0,\qquad \forall t
\]

表示日内/实时阶段的可再调度实际上网出力。

#### 再调度偏差变量（来源：建议[2]）

\[
d_t^{up}\ge 0,\qquad d_t^{dn}\ge 0,\qquad \forall t
\]

其中：

- \(d_t^{up}\)：相对日前计划的上调出力；
- \(d_t^{dn}\)：相对日前计划的下调出力。

并满足：
\[
p_t^{rt}=p_t+d_t^{up}-d_t^{dn}
\]

> 这组变量替代原“实时出力硬等于预测值”的错误结构。

---

### 1.3.3 与偏差/补偿相关变量

若原模型中已有用于线性化补偿逻辑的辅助变量（如 \(Q_t^{over},Q_t^{under}\) 及其线性化二元变量），则：

- **变量定义保持不变**；
- **但其目标函数权重按建议[1]折减**；
- **其对 \(p_t^{rt}\) 的依赖改为依赖可再调度变量，而不再依赖硬绑定预测值**（来源：建议[1][2]）。

---

# 2. 改进后的两阶段决策逻辑

---

## 2.1 第一阶段：日前保守报价/报量优化（来源：建议[3][4][5][6]）

第一阶段在时点 \(t=1,\dots,24\) 上决定：

- 机组启停 \(u_t,v_t,w_t\)
- 报价曲线 \(c_m^E\)
- 日前出清电量 \(p_t\)
- 调频参与 \(x_s,r_s^{up},r_s^{dn}\)

并使用**保守有效日前价格** \(\pi_t^{DA,eff}\) 进行出清判定和收益评估。

---

## 2.2 第二阶段：日内滚动再调度优化（来源：建议[2][6]）

对每个滚动时点 \(k\in\mathcal K\)，在剩余时段集合 \(\mathcal T^{(k)}\) 上，给定第一阶段已经锁定或已执行的信息，对以下变量进行重优化：

- \(p_t^{rt}\)
- \(d_t^{up},d_t^{dn}\)
- 若规则允许并原模型已有相关执行变量，则可同步更新调频执行相关变量

第二阶段的本质是：

- **日前计划 \(p_t\) 保持为第一阶段输出；**
- **实时出力 \(p_t^{rt}\) 不再硬绑定 \(\hat p_t^{RT}\)**；
- **实时预测仅作为参考输入，不作为强制交付义务**。

---

# 3. 更新后的目标函数

---

## 3.1 第一阶段总目标函数

依据建议[1]，改进后的日前优化目标为：

\[
\boxed{
\max \Pi^{DA\text{-}safe}
=
\Pi^{DA,safe}
+\alpha_{RT}\Pi^{RT}
+\Pi^{FR}
+\alpha_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
}
\]

其中推荐基准方案为：

\[
\alpha_{RT}=0,\qquad \alpha_{comp}=0
\]

则目标函数退化为：

\[
\boxed{
\max \Pi^{DA\text{-}safe}
=
\Pi^{DA,safe}
+\Pi^{FR}
-C^{gen}
-C^{start}
-C^{NL,total}
}
\]

---

## 3.2 各项定义

### （1）保守口径的日前电能量收益（来源：建议[3][4]）

原模型中：
\[
\Pi^{DA}=\sum_t \hat\pi_t^{DA}p_t\Delta t
\]

改为：

\[
\boxed{
\Pi^{DA,safe}=\sum_{t=1}^{24}\pi_t^{DA,eff}\,p_t\,\Delta t
}
\]

其中
\[
\pi_t^{DA,eff}=\hat\pi_t^{DA}-b_{DA}-\kappa_{DA}\sigma_{DA}
\]

**经济含义变化**：  
原模型将原始点预测价格直接视为可兑现价格，偏乐观；改进后先扣除系统偏差和波动安全折减，反映“保守可实现”的日前收益水平。

---

### （2）实时偏差收益（来源：建议[1][2]）

原模型中：
\[
\Pi^{RT}=\sum_t \hat\pi_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]

改为：

\[
\boxed{
\Pi^{RT}=\sum_{t=1}^{24}\hat\pi_t^{RT}\,(p_t^{rt}-p_t)\,\Delta t
}
\]

并在主目标中仅以折减权重 \(\alpha_{RT}\) 计入。

当采取推荐值 \(\alpha_{RT}=0\) 时，该项**不进入第一阶段利润驱动**，仅可在第二阶段作为结算评估量存在。

**经济含义变化**：  
原模型等于假设“预测实时出力一定实现”；改进后改为“实时实际出力是可调度结果”，且由于实时预测失效，该收益不再作为主要策略驱动。

---

### （3）调频里程收益

该项**保持不变**：

\[
\boxed{
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
}
\]

> 建议报告未要求删除或修改该收益结构，因此保持不变。

---

### （4）调频补偿收益（来源：建议[1][2]）

原模型保留：
\[
\Pi^{comp}=\sum_t(R_t^{comp,up}+R_t^{comp,dn})
\]

改进后：

\[
\boxed{
\Pi^{comp}=\sum_{t=1}^{24}\left(R_t^{comp,up}+R_t^{comp,dn}\right)
}
\]

但其在主目标中仅以折减权重 \(\alpha_{comp}\) 计入。

推荐：
\[
\alpha_{comp}=0
\]

并且补偿量中的偏差量改由 \(p_t^{rt}\) 决定，而不是由 \(\hat p_t^{RT}\) 硬写入。

例如：

\[
Q_t^{over}=\max(0,p_t^{rt}-p_t)\Delta t,\qquad
Q_t^{under}=\max(0,p_t-p_t^{rt})\Delta t
\]

相应地，

\[
R_t^{comp,up}
=
Q_t^{over}\cdot
\Big[\min(c_{m^*(t)}^E,1.2P_{base})-\hat\pi_t^{RT}\Big]^+
\]

\[
R_t^{comp,dn}
=
Q_t^{under}\cdot
\Big[\hat\pi_t^{RT}-\max(c_{m^*(t)}^E,0.85P_{base})\Big]^+
\]

**经济含义变化**：  
补偿仍按规则定义，但不再允许模型主动追求“预测意义上的补偿套利”。

---

### （5）发电成本、启动费用、空载费用

以下三项**保持不变**：

\[
\boxed{
C^{gen}=\sum_{t=1}^{24}\left(MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_m p_t^m\right)\Delta t
}
\]

\[
\boxed{
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
}
\]

\[
\boxed{
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
}
\]

---

## 3.3 第二阶段滚动再调度目标函数（来源：建议[2][6]）

在每次滚动时点 \(k\)，对剩余时段 \(\mathcal T^{(k)}\) 求解：

\[
\boxed{
\max \Pi^{RT,(k)}=
\alpha_{RT}\sum_{t\in\mathcal T^{(k)}}\hat\pi_t^{RT}(p_t^{rt}-p_t)\Delta t
+\alpha_{comp}\sum_{t\in\mathcal T^{(k)}}(R_t^{comp,up}+R_t^{comp,dn})
-\lambda_{dev}\sum_{t\in\mathcal T^{(k)}}(d_t^{up}+d_t^{dn})\Delta t
}
\]

推荐基准下 \(\alpha_{RT}=\alpha_{comp}=0\)，则第二阶段目标主要退化为：

\[
\boxed{
\max \Pi^{RT,(k)}=
-\lambda_{dev}\sum_{t\in\mathcal T^{(k)}}(d_t^{up}+d_t^{dn})\Delta t
}
\]

此时第二阶段实质上是在物理与市场约束下求**最小偏离、最稳健执行**。

---

# 4. 更新后的约束条件集合

以下按“改动/保持不变”分别说明。

---

## 4.1 机组启停逻辑

以下约束**保持不变**：

\[
v_t-w_t=u_t-u_{t-1},\qquad \forall t
\tag{C1}
\]

\[
v_t+w_t\le 1,\qquad \forall t
\tag{C2}
\]

---

## 4.2 最小开停机时间

以下约束**保持不变**：

\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau\ge UT\cdot v_t,\qquad \forall t
\tag{C3}
\]

\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT\cdot w_t,\qquad \forall t
\tag{C4}
\]

\[
u_0=1,\qquad T^{on,init}\ge UT
\tag{C5}
\]

---

## 4.3 出力上下限

### 改动前
原约束为：
\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t
\tag{C6-old}
\]

### 改动后（来源：建议[5]）
将日前出力上界改为留有安全裕量：

\[
\boxed{
P_{s(t)}^{min}u_t\le p_t\le \big(P_{s(t)}^{max}-\eta_P\big)u_t,\qquad \forall t
}
\tag{C6-new}
\]

其中推荐：
\[
\eta_P=0.05\,\overline P^{rated}
\]

### 保持不变
\[
P_s^{min}=0.30\,\overline P^{rated},\qquad \forall s
\tag{C7}
\]

\[
P_s^{max}=\overline P^{rated},\qquad \forall s
\tag{C8}
\]

> 因果逻辑：建议[5]指出价格误判后模型容易把出力顶到物理上界，随后因真实价格不支持而被动形成偏差，因此主动预留出力头寸。

---

## 4.4 爬坡约束

### 上爬坡约束
原约束**保持不变**：

\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}v_t,\qquad \forall t
\tag{C9}
\]

### 下爬坡约束

#### 改动前
\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}w_t,\qquad \forall t
\tag{C10-old}
\]

#### 改动后（来源：建议[5]）
加入降坡安全缓冲：

\[
\boxed{
p_{t-1}-p_t\le (RD-\eta_R)u_t+P_{s(t)}^{min}w_t,\qquad \forall t
}
\tag{C10-new}
\]

其中推荐：
\[
\eta_R=0.10\,RD
\]

> 因果逻辑：建议[5]要求减少“前时段高估价格导致推高出力、后时段降不下来”的风险。

---

## 4.5 报价曲线约束

### 单调约束
单调非降结构**保持不变**，但上界调整（来源：建议[4]）：

\[
\boxed{
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^{E,eff}
}
\tag{C11-new}
\]

其中
\[
\overline c^{E,eff}\le \overline c^E,\qquad \overline c^{E,eff}\text{ 推荐 }800
\]

### 段宽约束
以下约束**保持不变**：

\[
W_m>0,\qquad \forall m
\tag{C12}
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\qquad \forall s
\tag{C12a}
\]

> 因果逻辑：建议[4]要求压缩报价搜索区间，但未要求改变报价分段结构，因此仅改上界，不改段宽逻辑。

---

## 4.6 日前出清逻辑约束

这是本次结构改动的核心之一。

### 4.6.1 完全中标判定

#### 改动前
原约束为：
\[
\hat\pi_t^{DA}-c_m^E\le \overline c^E z_{t,m}
\]
\[
\hat\pi_t^{DA}-c_m^E\ge \epsilon+(\epsilon-\overline c^E)(1-z_{t,m})
\]
\[
\forall t,m
\tag{C13-old}
\]

#### 改动后（来源：建议[3]，并结合建议[4]）
将原始日前价格替换为保守有效日前价格，并将出清阈值改为保守阈值：

\[
\boxed{
\pi_t^{DA,eff}-c_m^E\le \overline c^{E,eff} z_{t,m},\qquad \forall t,m
}
\tag{C13a-new}
\]

\[
\boxed{
\pi_t^{DA,eff}-c_m^E\ge \epsilon^{safe}+(\epsilon^{safe}-\overline c^{E,eff})(1-z_{t,m}),\qquad \forall t,m
}
\tag{C13b-new}
\]

其中
\[
\pi_t^{DA,eff}=\hat\pi_t^{DA}-b_{DA}-\kappa_{DA}\sigma_{DA}
\]

推荐：
\[
b_{DA}=26.18,\quad \sigma_{DA}=163.43,\quad \kappa_{DA}=0.5,\quad \epsilon^{safe}=5
\]

> 因果逻辑：建议[3]指出脆弱点不在Big-M本身，而在“点预测价格直接触发二元出清”。因此要把触发价格替换为保守有效价格，并抬升阈值，降低离散翻转概率。建议[4]进一步要求进行系统偏差校正。

---

### 4.6.2 边际段判定

以下约束**保持不变**：

\[
\delta_{t,m}\le 1-z_{t,m},\qquad \forall t,m
\tag{C14a}
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\qquad \forall t
\tag{C14b}
\]

---

### 4.6.3 各段中标出力

以下约束**保持不变**：

\[
p_t^m\ge W_m(z_{t,m}+u_t-1),\qquad \forall t,m
\tag{C15a}
\]

\[
p_t^m\le W_m(z_{t,m}+\delta_{t,m}),\qquad \forall t,m
\tag{C15b}
\]

\[
p_t^m\le W_m u_t,\qquad \forall t,m
\tag{C15c}
\]

---

### 4.6.4 段次序约束

以下约束**保持不变**：

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\qquad \forall t,\;m=1,\dots,M-1
\tag{C16}
\]

---

### 4.6.5 日前总出力定义

以下约束**保持不变**：

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\qquad \forall t
\tag{C17}
\]

---

## 4.7 实时出力与再调度约束

这是第二个核心结构改动。

### 4.7.1 删除原有“实时出力硬绑定预测值”约束

#### 原逻辑（删除，来源：建议[2]）
原模型实际存在如下结构性硬绑定：

\[
p_t^{rt}\le \hat p_t^{RT}+M_t(1-u_t)
\]
\[
p_t^{rt}\ge \hat p_t^{RT}-M_t(1-u_t)
\]

等价于在线时近似强制：
\[
p_t^{rt}=\hat p_t^{RT}
\]

该组约束**删除**。

> 删除原因：建议[2]明确指出“预测值=实际交付”的结构错误，必须解除。

---

### 4.7.2 新增可再调度实时出力定义（来源：建议[2]）

\[
\boxed{
p_t^{rt}=p_t+d_t^{up}-d_t^{dn},\qquad \forall t
}
\tag{C17b-new-1}
\]

\[
\boxed{
d_t^{up}\ge 0,\qquad d_t^{dn}\ge 0,\qquad \forall t
}
\tag{C17b-new-2}
\]

### 4.7.3 实时出力边界（来源：建议[2]）

\[
\boxed{
P_{s(t)}^{min}u_t\le p_t^{rt}\le P_{s(t)}^{max}u_t,\qquad \forall t
}
\tag{C17b-new-3}
\]

如在滚动阶段同步采用运行安全裕量，也可写为：

\[
P_{s(t)}^{min}u_t\le p_t^{rt}\le (P_{s(t)}^{max}-\eta_P)u_t,\qquad \forall t\in \mathcal T^{(k)}
\]

但鉴于建议[5]只明确要求对出力上界和降坡边界加入裕量，且主要针对日前排程，故**基准模型中实时上界仍按物理上界 \(P_{s(t)}^{max}\) 保持不变**。这更符合“最小改动原则”。

> 因果逻辑：建议[2]要求恢复实时出力优化可调性，使预测从“强制交付目标”降级为“参考信息”。

---

## 4.8 调频市场约束

原调频结构总体**保持不变**，因为建议中未要求删除调频参与逻辑。

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\qquad \forall s
\tag{C18}
\]

\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\qquad
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\qquad \forall t
\tag{C19}
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\,\overline P^{rated}x_s,\qquad \forall s
\tag{C20}
\]

\[
x_s\le u_t,\qquad \forall t\in\mathcal T_s,\forall s
\tag{C21}
\]

> 说明：建议[1]仅要求弱化实时套利收益，并未要求取消调频参与收益 \(\Pi^{FR}\) 或其容量约束，因此调频约束保持不变。

---

## 4.9 偏差量与补偿量定义

若模型保留补偿结算链条，则需将偏差量改为基于 \(p_t^{rt}\) 计算（来源：建议[1][2]）：

\[
\boxed{
Q_t^{over}\ge (p_t^{rt}-p_t)\Delta t,\qquad Q_t^{over}\ge 0,\qquad \forall t
}
\tag{Q1}
\]

\[
\boxed{
Q_t^{under}\ge (p_t-p_t^{rt})\Delta t,\qquad Q_t^{under}\ge 0,\qquad \forall t
}
\tag{Q2}
\]

若原模型有对应上界、符号判定和线性化二元变量，则：

- **线性化结构保持不变**；
- **但其中涉及的“实时偏差”一律由 \(p_t^{rt}-p_t\) 取代 \(\hat p_t^{RT}-p_t\)**；
- **目标函数中该链条仅乘以 \(\alpha_{comp}\)**。

> 这是建议[1][2]的联合要求：补偿逻辑可以保留，但不能再由失效预测直接驱动。

---

## 4.10 变量域约束

原有变量域约束**保持不变**，并新增：

\[
p_t^{rt}\ge 0,\quad d_t^{up}\ge 0,\quad d_t^{dn}\ge 0,\qquad \forall t
\]

连同原有：

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\tag{C22}
\]

---

# 5. 建议[6]对应的两阶段/滚动执行框架

建议[6]不是单一约束修改，而是**决策流程升级**。为保证完整可执行性，现将改进后的执行流程明确如下。

---

## 5.1 第一步：日前保守优化

在 \(D-1\) 日，对全日 \(t\in\mathcal T\) 求解：

\[
\max \Pi^{DA\text{-}safe}
\]

满足第4节中的：

- 启停约束；
- 最小开停机约束；
- 加安全裕量的日前出力约束；
- 爬坡约束；
- 收紧报价上界后的报价单调约束；
- 基于 \(\pi_t^{DA,eff}\) 的保守出清判定；
- 调频市场约束。

输出第一阶段方案：

\[
\{u_t^*,v_t^*,w_t^*,c_m^{E*},p_t^*,x_s^*,r_s^{up*},r_s^{dn*}\}
\]

---

## 5.2 第二步：日内滚动再调度

在每个滚动时点 \(k\in\mathcal K\)，对剩余时段 \(\mathcal T^{(k)}\) 求解：

\[
\max \Pi^{RT,(k)}
\]

满足：

\[
p_t^{rt}=p_t^*+d_t^{up}-d_t^{dn},\qquad \forall t\in\mathcal T^{(k)}
\]

\[
P_{s(t)}^{min}u_t^*\le p_t^{rt}\le P_{s(t)}^{max}u_t^*,\qquad \forall t\in\mathcal T^{(k)}
\]

以及原模型中所有与实时执行仍相关、且未被建议删除的物理/市场约束。

输出滚动执行方案：

\[
\{p_t^{rt*},d_t^{up*},d_t^{dn*}\}_{t\in\mathcal T^{(k)}}
\]

---

## 5.3 两阶段之间的信息传递

- 第一阶段固定：
  \[
  u_t,\; c_m^E,\; p_t,\; x_s,\; r_s^{up},\; r_s^{dn}
  \]
  作为日前承诺/计划；
- 第二阶段仅重优化：
  \[
  p_t^{rt},\; d_t^{up},\; d_t^{dn}
  \]
  以及必要的实时执行辅助变量。

> 因果逻辑：建议[6]要求把“单次点预测全知优化”改为“日前保守 + 日内滚动修正”，但不要求推翻原有日前报价和调频框架，因此仅在执行层增加滚动再调度。

---

# 6. 改进后完整模型汇总

---

## 6.1 第一阶段：日前保守联合优化模型

\[
\boxed{
\max
\Pi^{DA\text{-}safe}
=
\Pi^{DA,safe}
+\alpha_{RT}\Pi^{RT}
+\Pi^{FR}
+\alpha_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
}
\]

推荐基准：
\[
\alpha_{RT}=\alpha_{comp}=0
\]

其中：

\[
\Pi^{DA,safe}=\sum_{t=1}^{24}\pi_t^{DA,eff}p_t\Delta t
\]

\[
\pi_t^{DA,eff}=\hat\pi_t^{DA}-b_{DA}-\kappa_{DA}\sigma_{DA}
\]

\[
\Pi^{RT}=\sum_{t=1}^{24}\hat\pi_t^{RT}(p_t^{rt}-p_t)\Delta t
\]

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

\[
\Pi^{comp}=\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

\[
C^{gen}=\sum_{t=1}^{24}\left(MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_m p_t^m\right)\Delta t
\]

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t,\qquad
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

满足约束：

- (C1)–(C5) 启停与最小开停机：**保持不变**；
- (C6-new) 日前出力上界加入 \(\eta_P\)；
- (C7)–(C8) **保持不变**；
- (C9) 上爬坡**保持不变**；
- (C10-new) 下爬坡加入 \(\eta_R\)；
- (C11-new) 报价上界改为 \(\overline c^{E,eff}\)；
- (C12)(C12a) **保持不变**；
- (C13a-new)(C13b-new) 用 \(\pi_t^{DA,eff}\) 和 \(\epsilon^{safe}\)；
- (C14)–(C17) **保持不变**；
- (C18)–(C21) 调频约束**保持不变**；
- (C22) 变量域，并新增 \(p_t^{rt},d_t^{up},d_t^{dn}\) 的连续非负域。

---

## 6.2 第二阶段：滚动实时再调度模型

对每个 \(k\in\mathcal K\)：

\[
\boxed{
\max \Pi^{RT,(k)}
=
\alpha_{RT}\sum_{t\in\mathcal T^{(k)}}\hat\pi_t^{RT}(p_t^{rt}-p_t^*)\Delta t
+\alpha_{comp}\sum_{t\in\mathcal T^{(k)}}(R_t^{comp,up}+R_t^{comp,dn})
-\lambda_{dev}\sum_{t\in\mathcal T^{(k)}}(d_t^{up}+d_t^{dn})\Delta t
}
\]

满足：

\[
p_t^{rt}=p_t^*+d_t^{up}-d_t^{dn},\qquad \forall t\in\mathcal T^{(k)}
\]

\[
P_{s(t)}^{min}u_t^*\le p_t^{rt}\le P_{s(t)}^{max}u_t^*,\qquad \forall t\in\mathcal T^{(k)}
\]

\[
d_t^{up}\ge 0,\qquad d_t^{dn}\ge 0,\qquad \forall t\in\mathcal T^{(k)}
\]

若保留补偿计算，则：

\[
Q_t^{over}\ge (p_t^{rt}-p_t^*)\Delta t,\quad Q_t^{over}\ge 0
\]

\[
Q_t^{under}\ge (p_t^*-p_t^{rt})\Delta t,\quad Q_t^{under}\ge 0
\]

以及原模型中与实时执行相关且未被建议删除的线性化约束。

---

# 7. 与原模型的差异对比说明

以下逐条对应建议编号说明。

---

## 差异1：目标函数中的实时套利项被删除/弱化  
**来源：建议[1]**

### 改动前
\[
\max \Pi=\Pi^{DA}+\Pi^{RT}+\Pi^{FR}+\Pi^{comp}-C^{gen}-C^{start}-C^{NL,total}
\]

### 改动后
\[
\max \Pi^{DA\text{-}safe}
=
\Pi^{DA,safe}
+\alpha_{RT}\Pi^{RT}
+\Pi^{FR}
+\alpha_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
\]

推荐：
\[
\alpha_{RT}=0,\qquad \alpha_{comp}=0
\]

### 为什么这样改
实时价格 \(\hat\pi_t^{RT}\) 和实时出力预测 \(\hat p_t^{RT}\) 已被报告判定为失效，原模型继续全额计入 \(\Pi^{RT}\) 和 \(\Pi^{comp}\)，会诱导错误套利。

### 预期效果
减少模型对失效实时预测的暴露，降低补偿套利驱动。

---

## 差异2：实时出力由“硬绑定预测值”改为“可再调度变量”  
**来源：建议[2]**

### 改动前
在线时段近似强制：
\[
p_t^{rt}=\hat p_t^{RT}
\]

### 改动后
\[
p_t^{rt}=p_t+d_t^{up}-d_t^{dn}
\]
\[
P_{s(t)}^{min}u_t\le p_t^{rt}\le P_{s(t)}^{max}u_t
\]
\[
d_t^{up},d_t^{dn}\ge 0
\]

并在滚动阶段加入：
\[
-\lambda_{dev}\sum_t(d_t^{up}+d_t^{dn})
\]

### 为什么这样改
修复“预测值=实际交付”的结构错误，使实时出力回到物理和经济可调度范畴。

### 预期效果
降低 \(p_t^{rt}\) 与 \(Q_t^{over}/Q_t^{under}\) 的错误放大。

---

## 差异3：出清判定由原始点预测触发改为保守有效价格触发  
**来源：建议[3]**

### 改动前
\[
\hat\pi_t^{DA}-c_m^E \gtrless 0 \Rightarrow z_{t,m}\in\{0,1\}
\]

### 改动后
\[
\pi_t^{DA,eff}=\hat\pi_t^{DA}-b_{DA}-\kappa_{DA}\sigma_{DA}
\]
并以 \(\pi_t^{DA,eff}\) 替代 \(\hat\pi_t^{DA}\) 进入 (C13)。

同时将阈值从极小 \(\epsilon\) 提升为
\[
\epsilon^{safe}\in[5,10]
\]

### 为什么这样改
抑制日前价格预测厚尾误差跨越报价阈值后引起的 \(z/\delta/p\) 二元翻转。

### 预期效果
中标逻辑更稳健，报价与出力不易因小幅预测误差而离散翻转。

---

## 差异4：对 \(\pi^{DA}\) 做系统纠偏，并收紧报价优化上界  
**来源：建议[4]**

### 改动前
\[
c_m^E\le 1500
\]
\[
\hat\pi_t^{DA}\text{ 原值直接入模}
\]

### 改动后
\[
\pi_t^{DA,eff}=\hat\pi_t^{DA}-b_{DA}-\kappa_{DA}\sigma_{DA}
\]
并且：
\[
c_m^E\le \overline c^{E,eff},\qquad \overline c^{E,eff}\text{ 推荐 }800
\]

### 为什么这样改
减少报价变量被错误高价预测推入极端区间，降低千元级报价跳变。

### 预期效果
报价更稳定，单调约束和出清约束的临界触发频率下降。

---

## 差异5：出力上界和降坡边界增加安全裕量  
**来源：建议[5]**

### 改动前
\[
p_t\le P_{s(t)}^{max}u_t
\]
\[
p_{t-1}-p_t\le RD\,u_t+P_{s(t)}^{min}w_t
\]

### 改动后
\[
p_t\le (P_{s(t)}^{max}-\eta_P)u_t
\]
\[
p_{t-1}-p_t\le (RD-\eta_R)u_t+P_{s(t)}^{min}w_t
\]

其中推荐：
\[
\eta_P=0.05\overline P^{rated},\qquad \eta_R=0.10RD
\]

### 为什么这样改
避免高价误判时把可用出力和可降坡空间一次性吃满。

### 预期效果
降低物理边界被动撞线概率，减少后续偏差与补偿链条放大。

---

## 差异6：由单阶段确定性优化升级为两阶段滚动优化  
**来源：建议[6]**

### 改动前
单次求解24小时全部决策。

### 改动后
- **第一阶段**：日前保守报价/报量优化；
- **第二阶段**：日内滚动再调度优化。

### 为什么这样改
切断“单次错误点预测贯穿全天决策”的传导路径。

### 预期效果
在预测失效阶段，用滚动修正替代一次性押注，提高整体鲁棒性。

---

# 8. 未改动部分说明

根据“最小改动原则”，以下逻辑**保持不变**：

1. 机组启停二元逻辑 \(u_t,v_t,w_t\)；
2. 最小开停机时间约束；
3. 10段固定报量结构；
4. 分段边际成本结构 \(MC_m\)；
5. 边际段 \(\delta_{t,m}\) 与段序约束；
6. 调频参与二元变量 \(x_s\) 及其容量约束；
7. 调频里程收益 \(\Pi^{FR}\) 的计算形式；
8. 启动费用、空载费用、分段燃料成本形式；
9. 预测输入形式仍为**单点预测值输入**，未改为概率预测分布输入。

---

如果你愿意，我下一步可以继续把上面的内容整理成一版**更像论文/报告成稿格式的“最终版模型章节”**，即直接按“模型假设—第一阶段—第二阶段—目标函数—约束—策略解释”的正式文稿风格输出。