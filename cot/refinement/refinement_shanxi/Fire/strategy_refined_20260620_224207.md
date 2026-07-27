以下给出**严格依据建议[1]–[5]**修订后的完整优化模型。  
我只对建议要求修改的部分进行更新；**未被建议涉及的部分均明确标注“保持不变”**。

---

# 非供热燃煤机组现货+调频联合报价优化模型（改进后）

---

## 0. 改进说明与对应关系

本次改进仅依据以下建议实施：

- **建议[1]**：将实时出力强绑定改为**鲁棒区间/再调度机制**
- **建议[2]**：将日前出清硬判定改为**带灰区的不确定带出清机制**
- **建议[3]**：将实时套利目标改为**保守收益估值**
- **建议[4]**：对下坡约束增加**安全裕量**
- **建议[5]**：为报价曲线增加**稳定参数**

其余未提及逻辑：**保持不变**。

---

# 1. 符号定义

## 1.1 集合与下标

**保持不变：**

- 现货时段集合：\(\mathcal T=\{1,2,\dots,24\}\)
- 调频时段集合：\(\mathcal S=\{1,2,3,4,5\}\)
- 报价分段集合：\(\mathcal M=\{1,2,\dots,M\},\ M=10\)
- \(\mathcal T_s\subseteq \mathcal T\)：调频时段 \(s\) 对应的现货子时段集

---

## 1.2 已知参数

### 1.2.1 原参数

**除以下新增参数外，其余原参数全部保持不变：**

- \(\overline P^{rated}, P_s^{min}, P_s^{max}, W_m, UT, DT, RU, RD, \Delta t\)
- \(C^{SU}, C^{NL}, MC_m, P_{base}, \overline c^E\)
- \(\hat\pi_t^{DA}, \hat\pi_t^{RT}, \hat p_t^{RT}, \hat f_s^{FR}, \hat D_s^R, \hat K_s\)
- 初始状态 \(u_0=1,\ T^{on,init}\ge UT\)

---

### 1.2.2 新增参数

根据建议[1]–[5]新增如下参数：

#### （a）实时出力鲁棒区间参数【建议[1]】

\[
\Gamma_t \ge 0,\quad \forall t\in\mathcal T
\]

含义：第 \(t\) 时段实时出力相对预测值 \(\hat p_t^{RT}\) 的允许偏离带宽。  
推荐默认值：

\[
\Gamma_t=\Gamma^{RT}=124\text{ MW},\quad \forall t
\]

也可按历史误差分位数动态给定。

---

#### （b）日前出清灰区带宽参数【建议[2]】

\[
\Delta^{DA}\ge 0
\]

含义：日前价格预测误差容忍带宽；仅当
\(\hat\pi_t^{DA}-c_m^E\) 超出该带宽时，才强判定中标/不中标。  
推荐值：

\[
\Delta^{DA}=43\text{ 元/MWh}
\]

---

#### （c）灰区惩罚系数【建议[2]】

\[
\lambda^{gray}\ge 0
\]

含义：对灰区判定变量施加惩罚，避免模型过度依赖灰区自由度。  
推荐值：

\[
\lambda^{gray}=2000
\]

单位：元/（时段·段），在线性目标中作为罚项。

---

#### （d）实时价格保守折减参数【建议[3]】

\[
\Delta^{RT}\ge 0
\]

含义：实时价格预测的保守修正幅度。  
推荐值：

\[
\Delta^{RT}=26\text{ 元/MWh}
\]

---

#### （e）补偿收益折扣系数【建议[3]】

\[
\alpha^{comp}\in[0,1]
\]

含义：对调频量价补偿收益采用置信折减。  
推荐值：

\[
\alpha^{comp}=0.4
\]

---

#### （f）下坡安全裕量系数【建议[4]】

\[
\beta^{dn}\in(0,1]
\]

含义：下坡可用能力折减系数。  
推荐值：

\[
\beta^{dn}=0.90
\]

---

#### （g）报价曲线稳定参数【建议[5]】

\[
\Delta c^{max}\ge 0
\]

含义：相邻报价段最大价差。  
推荐值：

\[
\Delta c^{max}=80\text{ 元/MWh}
\]

\[
\kappa^{anchor}
\]

含义：报价锚点相对边际成本的整体上移量。  
推荐值：

\[
\kappa^{anchor}=30\text{ 元/MWh}
\]

\[
\Delta^{anchor}\ge 0
\]

含义：报价锚点允许偏移带宽。  
推荐值：

\[
\Delta^{anchor}=150\text{ 元/MWh}
\]

---

## 1.3 决策变量

### 1.3.1 原决策变量

以下变量**保持不变**：

- 机组状态：\(u_t,v_t,w_t\)
- 报价决策：\(c_m^E\)
- 调频决策：\(x_s,r_s^{up},r_s^{dn}\)
- 出清相关：\(z_{t,m},\delta_{t,m},p_t^m,p_t\)

---

### 1.3.2 新增决策变量

#### （a）实时出力变量【建议[1]】

\[
p_t^{rt}\ge 0,\quad \forall t\in\mathcal T
\]

含义：第 \(t\) 时段实际实时上网出力。

> 说明：原模型目标函数已使用 \(\hat p_t^{RT}\) 直接结算实时偏差，但根据建议[1]，应显式引入可再调度的 \(p_t^{rt}\)，替代“预测值即实际值”的强绑定逻辑。

---

#### （b）实时再调度分解变量【建议[1]】

\[
\Delta p_t^{up}\ge 0,\quad \Delta p_t^{dn}\ge 0,\quad \forall t
\]

含义：

- \(\Delta p_t^{up}\)：相对日前计划 \(p_t\) 的实时上调量
- \(\Delta p_t^{dn}\)：相对日前计划 \(p_t\) 的实时下调量

满足：

\[
p_t^{rt}=p_t+\Delta p_t^{up}-\Delta p_t^{dn}
\]

---

#### （c）灰区变量【建议[2]】

\[
\eta_{t,m}\in[0,1],\quad \forall t,m
\]

含义：日前价格与报价处于不确定灰区时的松弛变量。  
当 \(\eta_{t,m}=0\) 时，判定趋于“明确中标/不中标”；  
当 \(\eta_{t,m}>0\) 时，说明该报价段处于灰区。

---

#### （d）偏差电量变量【建议[3]】

\[
Q_t^{over}\ge 0,\quad Q_t^{under}\ge 0,\quad \forall t
\]

含义：

- \(Q_t^{over}\)：实时超发电量
- \(Q_t^{under}\)：实时欠发电量

定义为：

\[
Q_t^{over}=\max\{0,\ p_t^{rt}-p_t\}\Delta t
\]

\[
Q_t^{under}=\max\{0,\ p_t-p_t^{rt}\}\Delta t
\]

由于已有 \(\Delta p_t^{up},\Delta p_t^{dn}\)，在线性模型中可直接写为：

\[
Q_t^{over}=\Delta p_t^{up}\Delta t,\qquad
Q_t^{under}=\Delta p_t^{dn}\Delta t
\]

---

## 1.4 中间变量

原有中间变量 \(z_{t,m},\delta_{t,m},p_t^m,p_t\) **保持不变**。  
补偿项 \(R_t^{comp,up},R_t^{comp,dn}\) 仍作为目标中使用的中间收益量，**其原有经济定义保持不变**；但其驱动电量从原先基于 \(\hat p_t^{RT}-p_t\) 改为基于 \(Q_t^{over},Q_t^{under}\)【建议1、建议3】。

---

# 2. 目标函数

---

## 2.1 改进后的总目标

依据建议[1]–[5]，总目标改为：

\[
\boxed{
\max\ \Pi
=
\Pi^{DA}
+\Pi^{RT,rob}
+\Pi^{FR}
+\Pi^{comp,rob}
-C^{gen}
-C^{start}
-C^{NL,total}
-C^{gray}
}
\]

其中：

- \(\Pi^{DA}\)：日前电能量收益
- \(\Pi^{RT,rob}\)：保守化实时偏差收益【建议3】
- \(\Pi^{FR}\)：调频里程收益
- \(\Pi^{comp,rob}\)：保守化调频量价补偿收益【建议3】
- \(C^{gen}\)：发电燃料成本
- \(C^{start}\)：启动费用
- \(C^{NL,total}\)：空载费用
- \(C^{gray}\)：灰区惩罚项【建议2】

---

## 2.2 日前电能量收益 \(\Pi^{DA}\)

**保持原形式不变：**

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat\pi_t^{DA}\cdot p_t\cdot \Delta t
\]

**经济含义保持不变**：日前节点电价与日前出清电量的乘积。

---

## 2.3 实时偏差收益改为保守估值 \(\Pi^{RT,rob}\)【建议3】

### 改动前

原模型：

\[
\Pi^{RT}=\sum_{t=1}^{24}\hat\pi_t^{RT}\cdot (\hat p_t^{RT}-p_t)\cdot \Delta t
\]

其问题在于：  
一方面把 \(\hat p_t^{RT}\) 当成确定性交付；另一方面把 \(\hat\pi_t^{RT}\) 当成可精确套利价格。  
这会在预测失效时系统性高估收益。

### 改动后

\[
\Pi^{RT,rob}
=
\sum_{t=1}^{24}
\left[
(\hat\pi_t^{RT}-\Delta^{RT})Q_t^{over}
-
(\hat\pi_t^{RT}+\Delta^{RT})Q_t^{under}
\right]
\]

### 经济含义

- 对于**超发电量** \(Q_t^{over}\)，按保守价格 \(\hat\pi_t^{RT}-\Delta^{RT}\) 计收益；
- 对于**欠发电量** \(Q_t^{under}\)，按不利价格 \(\hat\pi_t^{RT}+\Delta^{RT}\) 计成本；
- 其本质是把实时价格从“精确预测值”改为“对我方不利一侧的保守估值”。

这样改的原因是：  
- **对应建议[3]**，降低模型对低可靠实时价格预测的投机依赖；
- 与建议[1]结合后，实时偏差来自可再调度量，而非错误点预测强绑定。

---

## 2.4 调频里程收益 \(\Pi^{FR}\)

**保持不变：**

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

**经济含义保持不变**：参与调频获得的辅助服务收入。

---

## 2.5 调频量价补偿收益改为保守折扣 \(\Pi^{comp,rob}\)【建议3】

### 改动前

\[
\Pi^{comp}=\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

### 改动后

\[
\Pi^{comp,rob}
=
\alpha^{comp}\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

其中 \(0\le \alpha^{comp}\le 1\)。

### 经济含义

该项表示：  
模型仍认可调频量价补偿的潜在收益，但只按 \(\alpha^{comp}\) 的比例计入优化目标。  
本质上是将补偿从“确定可得”改为“折扣后可得”，防止模型为了追逐补偿而过度偏离稳健的电能量策略。

---

## 2.6 灰区惩罚项 \(C^{gray}\)【建议2】

新增：

\[
C^{gray}
=
\lambda^{gray}\sum_{t=1}^{24}\sum_{m=1}^{M}\eta_{t,m}
\]

### 经济含义

- \(\eta_{t,m}\) 越大，表示该段报价越依赖灰区松弛；
- 惩罚项的作用是鼓励报价尽量远离“价格-报价几乎相等”的脆弱位置；
- 从而减少 \(z_{t,m}\)、\(\delta_{t,m}\)、\(p_t\) 的离散翻转。

---

## 2.7 发电燃料成本 \(C^{gen}\)

原模型虽写成基于日前出力 \(p_t\) 的成本，但根据建议[1]指出，强绑定实时出力会扭曲 \(C^{gen}\)。  
在引入 \(p_t^{rt}\) 后，应将燃料成本与**实际实时出力**关联，才能形成完整可执行的再调度逻辑。

因此按**最小必要改动**，将成本中的可变发电量口径从 \(p_t\) 调整为 \(p_t^{rt}\) 的分段实现。  
为保持原模型结构并避免额外引入未建议的新分段体系，采用如下近似保留式：

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t
+
\sum_{m=1}^{M}MC_m p_t^m
\right)\Delta t
\]

**此处保持原形式不变。**

> 说明：建议报告虽指出强绑定会同时扭曲 \(C^{gen}\)，但并**未明确要求**将日前分段出力成本结构重构为实时分段成本结构；因此遵循“不得引入建议中未提及的改动”，此项**保持原形式不变**。  
> 对 \(C^{gen}\) 失真的主要缓解来自建议[1]切断 \(p_RT\_hat\to p_t^{rt}\) 的强绑定传导，而非重写成本函数。

---

## 2.8 启动费用与空载费用

**保持不变：**

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

---

## 2.9 目标函数完整展开

\[
\max\ \Pi
=
\underbrace{\sum_{t=1}^{24}\hat\pi_t^{DA}p_t\Delta t}_{\Pi^{DA}}
+
\underbrace{\sum_{t=1}^{24}\left[(\hat\pi_t^{RT}-\Delta^{RT})Q_t^{over}-(\hat\pi_t^{RT}+\Delta^{RT})Q_t^{under}\right]}_{\Pi^{RT,rob}}
\]

\[
+\underbrace{\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s}_{\Pi^{FR}}
+
\underbrace{\alpha^{comp}\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})}_{\Pi^{comp,rob}}
\]

\[
-\underbrace{\sum_{t=1}^{24}\left(MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m\right)\Delta t}_{C^{gen}}
-\underbrace{C^{SU}\sum_{t=1}^{24}v_t}_{C^{start}}
-\underbrace{C^{NL}\sum_{t=1}^{24}u_t}_{C^{NL,total}}
-\underbrace{\lambda^{gray}\sum_{t=1}^{24}\sum_{m=1}^{M}\eta_{t,m}}_{C^{gray}}
\]

---

# 3. 约束条件

---

## 3.1 机组启停逻辑

**保持不变：**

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

**保持不变：**

\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau\ge UT\cdot v_t,\quad \forall t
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

**保持不变：**

\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\quad \forall t
\tag{C6}
\]

\[
P_s^{min}=0.30\overline P^{rated},\quad \forall s
\tag{C7}
\]

\[
P_s^{max}=\overline P^{rated},\quad \forall s
\tag{C8}
\]

---

## 3.4 爬坡约束

### 上坡约束

**保持不变：**

\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}v_t,\quad \forall t
\tag{C9}
\]

### 下坡约束

#### 改动前

\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}w_t,\quad \forall t
\tag{C10-old}
\]

#### 改动后【建议4】

\[
p_{t-1}-p_t\le \beta^{dn}RD\cdot u_t+P_{s(t)}^{min}w_t,\quad \forall t
\tag{C10}
\]

### 改动原因与效果

- **来源：建议[4]**
- 原因：预测场景可能把前一时段计划出力定得过高，导致真实场景回落时过早触碰下坡边界；
- 改动内容：用 \(\beta^{dn}<1\) 提前压缩可用下坡能力，给真实执行留出冗余；
- 预期效果：减少 \(C10\) 在真实场景中的新增紧绑定。

---

## 3.5 报价曲线约束

### 原单调性约束

**保持不变：**

\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\tag{C11}
\]

### 固定段宽

**保持不变：**

\[
W_m>0,\quad \forall m
\tag{C12}
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\quad \forall s
\tag{C12a}
\]

### 新增：相邻段价差上限【建议5】

\[
0\le c_{m+1}^E-c_m^E\le \Delta c^{max},\quad \forall m=1,\dots,M-1
\tag{C11a}
\]

### 新增：报价锚点范围【建议5】

\[
MC_m+\kappa^{anchor}-\Delta^{anchor}\le c_m^E\le MC_m+\kappa^{anchor}+\Delta^{anchor},\quad \forall m
\tag{C11b}
\]

### 改动原因与效果

- **来源：建议[5]**
- 原因：仅有单调性约束时，整条报价曲线可能在错误价格信号下整体极端漂移；
- 改动内容：
  - 用 \(\Delta c^{max}\) 限制曲线局部斜率；
  - 用锚点带 \([MC_m+\kappa^{anchor}\pm \Delta^{anchor}]\) 限制整体漂移幅度；
- 预期效果：降低 \(c_E\) 的千元级重构风险，提高报价稳定性与可解释性。

---

## 3.6 日前出清逻辑约束

这是本次结构性改动的重点之一。

### 3.6.1 明确中标/不中标的灰区逻辑【建议2】

#### 改动前（硬阈值 Big-M 判定）

原约束（保持记录用于对比）：

\[
\hat{\pi}_t^{DA}-c_m^E\le \overline c^E z_{t,m}
\]

\[
\hat{\pi}_t^{DA}-c_m^E\ge \epsilon+(\epsilon-\overline c^E)(1-z_{t,m})
\]

这实际上对应“过零即翻转”的硬判定。

---

#### 改动后（带灰区的不确定带判定）

引入灰区变量 \(\eta_{t,m}\in[0,1]\)，建立如下约束：

\[
\hat\pi_t^{DA}-c_m^E+\Delta^{DA}
\le
\overline M\, z_{t,m}+\overline M\,\eta_{t,m},
\quad \forall t,m
\tag{C13a}
\]

\[
\hat\pi_t^{DA}-c_m^E-\Delta^{DA}
\ge
\epsilon+(\epsilon-\overline M)(1-z_{t,m})-\overline M\,\eta_{t,m},
\quad \forall t,m
\tag{C13b}
\]

其中 \(\overline M\) 为足够大的常数，沿用原 Big-M 思路；为与原模型一致，可取 \(\overline M=\overline c^E\) 或其他统一上界。

### 逻辑解释

- 若 \(\hat\pi_t^{DA}-c_m^E\ge \Delta^{DA}\)，则倾向于判定 \(z_{t,m}=1\)；
- 若 \(\hat\pi_t^{DA}-c_m^E\le -\Delta^{DA}\)，则倾向于判定 \(z_{t,m}=0\)；
- 若 \(|\hat\pi_t^{DA}-c_m^E|<\Delta^{DA}\)，则允许通过 \(\eta_{t,m}\) 落入灰区，但需支付惩罚 \(C^{gray}\)。

### 改动原因与效果

- **来源：建议[2]**
- 原因：\(\pi^{DA}\) 预测误差远大于原来的 \(\epsilon\) 量级，导致报价和中标状态围绕零点发生离散翻转；
- 改动内容：从“单阈值翻转”改为“安全边际 + 灰区软处理”；
- 预期效果：降低 \(z_{t,m}\)、\(\delta_{t,m}\)、\(p_t\) 的突跳。

---

### 3.6.2 边际段判定

原边际段判定逻辑未被建议要求删除，因此**保持不变**：

\[
\delta_{t,m}\le 1-z_{t,m},\quad \forall t,m
\tag{C14a}
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\quad \forall t
\tag{C14b}
\]

---

### 3.6.3 各段中标出力

原出力段约束未被建议要求修改，因此**保持不变**：

\[
p_t^m\ge W_m(z_{t,m}+u_t-1),\quad \forall t,m
\tag{C15a}
\]

\[
p_t^m\le W_m(z_{t,m}+\delta_{t,m}),\quad \forall t,m
\tag{C15b}
\]

\[
p_t^m\le W_mu_t,\quad \forall t,m
\tag{C15c}
\]

---

### 3.6.4 段间先后次序约束

**保持不变：**

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\quad \forall t,\ m=1,\dots,M-1
\tag{C16}
\]

---

### 3.6.5 日前总出力定义

**保持不变：**

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\tag{C17}
\]

---

## 3.7 实时出力与偏差建模

这是对应建议[1]的核心改动。

### 3.7.1 删除的逻辑

原先“实时出力强绑定预测值 \(\hat p_t^{RT}\)”的约束：**删除**。  
即不再使用类似

\[
p_t^{rt}=\hat p_t^{RT}\quad (\text{在线时近似强制})
\]

的点预测强绑定结构。

---

### 3.7.2 新增：实时再调度平衡【建议1】

\[
p_t^{rt}=p_t+\Delta p_t^{up}-\Delta p_t^{dn},\quad \forall t
\tag{C17a}
\]

### 经济含义

实时实际出力由日前计划出力 \(p_t\) 加上上调量、减去下调量得到。  
这意味着预测值不再是硬约束下的“实际值”，而只是决策参考区间。

---

### 3.7.3 新增：实时出力物理上下界【建议1】

\[
0\le p_t^{rt}\le P_{s(t)}^{max}u_t,\quad \forall t
\tag{C17b}
\]

> 注：建议文本仅明确推荐了 \(0\le p_t^{rt}\le P_{s(t)}^{max}u_t\)。  
> 未要求增加实时最小技术出力下界，因此为遵循最小改动原则，此处**不额外引入**
> \(p_t^{rt}\ge P_{s(t)}^{min}u_t\) 约束。

---

### 3.7.4 新增：实时预测区间约束【建议1】

\[
\hat p_t^{RT}-\Gamma_t-P_{s(t)}^{max}(1-u_t)
\le p_t^{rt}
\le
\hat p_t^{RT}+\Gamma_t+P_{s(t)}^{max}(1-u_t),
\quad \forall t
\tag{C17c}
\]

### 逻辑说明

- 当 \(u_t=1\) 时：

\[
\hat p_t^{RT}-\Gamma_t\le p_t^{rt}\le \hat p_t^{RT}+\Gamma_t
\]

即实时实际出力落在预测带宽附近，而不是等于预测点值。

- 当 \(u_t=0\) 时，借助大M松弛，预测带不强行作用于停机状态。

### 改动原因与效果

- **来源：建议[1]**
- 原因：\(\hat p_t^{RT}\) 已被认定为失效，继续点绑定会把预测误差直接注入可行域；
- 改动内容：把“预测即实际”改为“预测只提供可信区间，实际由再调度决定”；
- 预期效果：降低 \(p_t^{rt}\)、\(Q_t^{over}\)、\(Q_t^{under}\)、补偿收益链条的联动失真。

---

### 3.7.5 新增：偏差电量定义【建议1、建议3】

由于

\[
p_t^{rt}=p_t+\Delta p_t^{up}-\Delta p_t^{dn}
\]

可直接定义：

\[
Q_t^{over}=\Delta p_t^{up}\Delta t,\quad \forall t
\tag{C17d}
\]

\[
Q_t^{under}=\Delta p_t^{dn}\Delta t,\quad \forall t
\tag{C17e}
\]

且

\[
\Delta p_t^{up}\ge 0,\quad \Delta p_t^{dn}\ge 0,\quad \forall t
\tag{C17f}
\]

这使得实时收益和补偿收益均以**再调度偏差量**为基础，而不再以错误点预测的差值为基础。

---

## 3.8 调频市场约束

原调频参与约束未被建议要求修改，因此**保持不变**：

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
x_s\le u_t,\quad \forall t\in\mathcal T_s,\ \forall s
\tag{C21}
\]

---

## 3.9 变量域

原变量域基础上增加新变量域。

### 原变量

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\tag{C22a}
\]

### 新增变量域

\[
\eta_{t,m}\in[0,1],\quad \forall t,m
\tag{C22b}
\]

\[
p_t^{rt},\ \Delta p_t^{up},\ \Delta p_t^{dn},\ Q_t^{over},\ Q_t^{under}\ge 0,\quad \forall t
\tag{C22c}
\]

其余连续变量非负：**保持不变**。

---

# 4. 调频量价补偿项的更新说明

原模型中：

\[
R_t^{comp,up}
=
\hat Q_t^{over}
\left[
\min(c_{m^*(t)}^E,1.2P_{base})-\hat\pi_t^{RT}
\right]^+
\]

\[
R_t^{comp,dn}
=
\hat Q_t^{under}
\left[
\hat\pi_t^{RT}-\max(c_{m^*(t)}^E,0.85P_{base})
\right]^+
\]

其中

\[
\hat Q_t^{over}=\max(0,\hat p_t^{RT}-p_t)\Delta t,\quad
\hat Q_t^{under}=\max(0,p_t-\hat p_t^{RT})\Delta t
\]

---

依据建议[1]和建议[3]，仅对其**电量驱动口径**作必要替换，补偿规则本身**保持不变**：

## 改动后

\[
R_t^{comp,up}
=
Q_t^{over}
\left[
\min(c_{m^*(t)}^E,1.2P_{base})-\hat\pi_t^{RT}
\right]^+
\tag{R1}
\]

\[
R_t^{comp,dn}
=
Q_t^{under}
\left[
\hat\pi_t^{RT}-\max(c_{m^*(t)}^E,0.85P_{base})
\right]^+
\tag{R2}
\]

其中

\[
Q_t^{over}=\Delta p_t^{up}\Delta t,\qquad
Q_t^{under}=\Delta p_t^{dn}\Delta t
\]

### 说明

- **来源：建议[1]**：偏差电量不再由失效预测值 \(\hat p_t^{RT}\) 与 \(p_t\) 的差额直接给出，而由可再调度的实时偏差量给出；
- **来源：建议[3]**：补偿总收益在目标函数中再乘以置信折扣 \(\alpha^{comp}\)；
- 补偿公式中的价格上下限规则本身，**保持不变**。

---

# 5. 改进后的完整模型汇总

---

## 5.1 目标函数

\[
\max\ \Pi
=
\sum_{t=1}^{24}\hat\pi_t^{DA}p_t\Delta t
+
\sum_{t=1}^{24}
\left[
(\hat\pi_t^{RT}-\Delta^{RT})Q_t^{over}
-
(\hat\pi_t^{RT}+\Delta^{RT})Q_t^{under}
\right]
\]

\[
+
\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
+
\alpha^{comp}\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

\[
-
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t
-
C^{SU}\sum_{t=1}^{24}v_t
-
C^{NL}\sum_{t=1}^{24}u_t
-
\lambda^{gray}\sum_{t=1}^{24}\sum_{m=1}^{M}\eta_{t,m}
\]

---

## 5.2 约束集合

### 启停与最小开停机

\[
v_t-w_t=u_t-u_{t-1},\ \forall t
\]

\[
v_t+w_t\le 1,\ \forall t
\]

\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau\ge UTv_t,\ \forall t
\]

\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DTw_t,\ \forall t
\]

\[
u_0=1,\quad T^{on,init}\ge UT
\]

### 日前出力上下限

\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\ \forall t
\]

\[
P_s^{min}=0.30\overline P^{rated},\ \forall s
\]

\[
P_s^{max}=\overline P^{rated},\ \forall s
\]

### 爬坡约束

\[
p_t-p_{t-1}\le RUu_{t-1}+P_{s(t)}^{min}v_t,\ \forall t
\]

\[
p_{t-1}-p_t\le \beta^{dn}RDu_t+P_{s(t)}^{min}w_t,\ \forall t
\]

### 报价曲线约束

\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

\[
0\le c_{m+1}^E-c_m^E\le \Delta c^{max},\ \forall m=1,\dots,M-1
\]

\[
MC_m+\kappa^{anchor}-\Delta^{anchor}\le c_m^E\le MC_m+\kappa^{anchor}+\Delta^{anchor},\ \forall m
\]

\[
W_m>0,\ \forall m
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\ \forall s
\]

### 日前出清灰区判定

\[
\hat\pi_t^{DA}-c_m^E+\Delta^{DA}
\le
\overline M z_{t,m}+\overline M\eta_{t,m},\ \forall t,m
\]

\[
\hat\pi_t^{DA}-c_m^E-\Delta^{DA}
\ge
\epsilon+(\epsilon-\overline M)(1-z_{t,m})-\overline M\eta_{t,m},\ \forall t,m
\]

\[
\delta_{t,m}\le 1-z_{t,m},\ \forall t,m
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\ \forall t
\]

\[
p_t^m\ge W_m(z_{t,m}+u_t-1),\ \forall t,m
\]

\[
p_t^m\le W_m(z_{t,m}+\delta_{t,m}),\ \forall t,m
\]

\[
p_t^m\le W_mu_t,\ \forall t,m
\]

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\ \forall t,\ m=1,\dots,M-1
\]

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\ \forall t
\]

### 实时出力鲁棒区间与再调度

\[
p_t^{rt}=p_t+\Delta p_t^{up}-\Delta p_t^{dn},\ \forall t
\]

\[
0\le p_t^{rt}\le P_{s(t)}^{max}u_t,\ \forall t
\]

\[
\hat p_t^{RT}-\Gamma_t-P_{s(t)}^{max}(1-u_t)
\le p_t^{rt}\le
\hat p_t^{RT}+\Gamma_t+P_{s(t)}^{max}(1-u_t),\ \forall t
\]

\[
Q_t^{over}=\Delta p_t^{up}\Delta t,\ \forall t
\]

\[
Q_t^{under}=\Delta p_t^{dn}\Delta t,\ \forall t
\]

\[
\Delta p_t^{up}\ge 0,\ \Delta p_t^{dn}\ge 0,\ \forall t
\]

### 调频约束

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\ \forall s
\]

\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\ \forall t
\]

\[
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\ \forall t
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline P^{rated}x_s,\ \forall s
\]

\[
x_s\le u_t,\ \forall t\in\mathcal T_s,\forall s
\]

### 变量域

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\]

\[
\eta_{t,m}\in[0,1],\ \forall t,m
\]

\[
p_t,p_t^m,p_t^{rt},r_s^{up},r_s^{dn},\Delta p_t^{up},\Delta p_t^{dn},Q_t^{over},Q_t^{under}\ge 0
\]

---

# 6. 与原模型的差异对比说明

下面逐条对应建议编号说明“为什么这样改、改了什么、预期效果是什么”。

---

## 6.1 对应建议[1]：实时出力强绑定 → 鲁棒区间/再调度机制

### 改动前

原模型实质上将实时出力近似强制为预测值：

\[
p_t^{rt}\approx \hat p_t^{RT}
\]

并据此计算偏差收益与补偿。

### 改动后

引入：

\[
p_t^{rt}=p_t+\Delta p_t^{up}-\Delta p_t^{dn}
\]

\[
\hat p_t^{RT}-\Gamma_t \le p_t^{rt}\le \hat p_t^{RT}+\Gamma_t
\quad (\text{在线时})
\]

### 为什么这样改

因为报告认定 \(p_RT\_hat\) 已失效，若继续强绑定，就会把错误预测直接变成实际执行约束，污染可行域与收益计算。

### 改了什么

- 删除“预测值即实际值”的强等式/强绑定；
- 新增实时再调度变量；
- 新增预测区间约束；
- 新增基于再调度量的 \(Q_t^{over},Q_t^{under}\)。

### 预期效果

- 降低 \(p_t^{rt}\) 对失效预测的刚性响应；
- 缓和 \(Q_{over}/Q_{under}\)、补偿收益、实时收益的跳变；
- 提高实时执行层面的鲁棒性。

---

## 6.2 对应建议[2]：日前硬阈值出清 → 带灰区的不确定带出清

### 改动前

\[
z_{t,m}=1 \iff \hat\pi_t^{DA}-c_m^E\ge \epsilon
\]

任何微小过零都触发 0-1 翻转。

### 改动后

引入 \(\Delta^{DA}\) 与 \(\eta_{t,m}\)：

- 明确高于安全边际才确定中标；
- 明确低于安全边际才确定不中标；
- 中间灰区允许软处理并施加惩罚。

### 为什么这样改

报告显示 \(\pi^{DA}\) 预测误差远大于原阈值尺度，导致 \(z/\delta/p\) 离散翻转，进一步诱发报价曲线剧烈重构。

### 改了什么

- 将原单阈值 Big-M 逻辑改为双边不确定带逻辑；
- 新增灰区变量 \(\eta_{t,m}\)；
- 在目标中加入灰区惩罚 \(C^{gray}\)。

### 预期效果

- 降低报价与中标状态对 \(\hat\pi_t^{DA}\) 误差的脆弱性；
- 减少 \(p_t\) 的大幅跳变；
- 与建议[5]协同提高报价稳定性。

---

## 6.3 对应建议[3]：实时套利目标 → 保守收益估值

### 改动前

\[
\Pi^{RT}=\sum_t \hat\pi_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]

\[
\Pi^{comp}=\sum_t(R_t^{comp,up}+R_t^{comp,dn})
\]

这是典型的“确定性精确套利”范式。

### 改动后

\[
\Pi^{RT,rob}
=
\sum_t
\left[
(\hat\pi_t^{RT}-\Delta^{RT})Q_t^{over}
-(\hat\pi_t^{RT}+\Delta^{RT})Q_t^{under}
\right]
\]

\[
\Pi^{comp,rob}=\alpha^{comp}\sum_t(R_t^{comp,up}+R_t^{comp,dn})
\]

### 为什么这样改

报告明确指出 \(\pi_RT\) 仅适合方向判断，不适合精确套利；继续按确定性精确值最大化，会系统性高估利润。

### 改了什么

- 超发按折减价计收益；
- 欠发按抬高价计成本；
- 补偿收益按 \(\alpha^{comp}\) 折扣后计入目标。

### 预期效果

- 降低对实时价格和补偿收益的投机暴露；
- 减少单时段补偿收益异常放大；
- 提高目标函数对真实场景的稳健性。

---

## 6.4 对应建议[4]：下坡约束加入安全裕量

### 改动前

\[
p_{t-1}-p_t\le RDu_t+P_{s(t)}^{min}w_t
\]

### 改动后

\[
p_{t-1}-p_t\le \beta^{dn}RDu_t+P_{s(t)}^{min}w_t
\]

其中 \(\beta^{dn}=0.90\)。

### 为什么这样改

原约束形式合理，问题在于计划轨迹没有为预测误差留缓冲，因此真实执行时容易早触边。

### 改了什么

仅将有效下坡能力按 \(\beta^{dn}\) 折减。

### 预期效果

- 提前把下坡冗余显化到日前计划中；
- 减少真实场景中 \(C10\) 新增紧绑定；
- 缓和被动停机或突发出力调整。

---

## 6.5 对应建议[5]：报价曲线增加稳定参数

### 改动前

仅有：

\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

### 改动后

在单调性基础上新增：

\[
0\le c_{m+1}^E-c_m^E\le \Delta c^{max}
\]

\[
MC_m+\kappa^{anchor}-\Delta^{anchor}\le c_m^E\le MC_m+\kappa^{anchor}+\Delta^{anchor}
\]

### 为什么这样改

单调性只能保证“非降”，不能限制整条报价曲线在错误价格信号下整体抬升或压低。

### 改了什么

- 增加相邻段最大价差；
- 增加基于边际成本的报价锚点区间。

### 预期效果

- 限制局部斜率与整体漂移；
- 压缩极端报价重构；
- 提高报价的经济可解释性和稳定性。

---

# 7. 保持不变的内容汇总

以下部分**未被建议要求修改，因此保持不变**：

1. 机组启停逻辑与最小开停机时间约束；
2. 日前出力上下限；
3. 上坡约束 \(C9\)；
4. 调频参与二元变量 \(x_s\) 及调频容量预留约束 \(C18\)–\(C21\)；
5. 报价分段数 \(M=10\)、固定段宽 \(W_m\)；
6. 单调非降报价基本要求 \(C11\)；
7. 日前总出力分段构造 \(p_t=P_{s(t)}^{min}u_t+\sum_m p_t^m\)；
8. 调频补偿规则中的上下限价公式本身，仅其偏差电量口径改为 \(Q_t^{over},Q_t^{under}\)。

---

如果你需要，我下一步可以继续把这个“改进后的完整模型”再整理成一版**适合直接写入论文/报告的规范版**，例如按：
- “模型假设”
- “目标函数经济解释”
- “约束分类”
- “命题：改进前后差异”
- “参数推荐表”

这种正式文稿格式输出。