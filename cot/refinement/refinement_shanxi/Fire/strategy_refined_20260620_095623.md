以下给出**严格依据建议[1]–[5]**形成的改进后完整优化模型。  
说明遵循以下原则：

- **每一处改动均标注来源建议编号**；
- **未被建议要求修改的部分，明确写为“保持不变”**；
- **不引入建议中未提及的机制性改动**；
- 在原有“以预测值为输入”的框架下，仅对建议要求涉及的结构、参数和决策逻辑做最小必要调整。

---

# 非供热燃煤机组现货+调频联合报价优化模型（改进版）

---

# 0. 改进总览

相对于原模型，改进仅包括以下五项：

1. **[建议1]** 将调频量价补偿中的实时电价输入由单点 \(\hat{\pi}_t^{RT}\) 改为**保守/鲁棒口径**；
2. **[建议2]** 将原“全日共享”电能量报价曲线 \(c_m^E\) 改为**分调频时段报价曲线** \(c_{s,m}^E\)，并增加**相邻时段平滑约束**；
3. **[建议3]** 对日前电价预测做**系统偏差修正**，并将出清硬判定阈值由 \(\epsilon=0.01\) 改为**安全阈值**；
4. **[建议4]** 取消实时出力对 \(\hat p_t^{RT}\) 的**等式硬绑定**，引入**实时再调度/偏差缓冲变量**；
5. **[建议5]** 在目标函数中对补偿收益 \(\Pi^{comp}\) 引入**风险折减系数** \(\alpha_{comp}\)。

其余未被建议涉及的机组启停、最小开停机、爬坡、调频容量预留、变量域等逻辑，**保持不变**。

---

# 1. 符号定义

---

## 1.1 集合与下标

以下集合与下标定义，除报价变量关联方式变化外，其余**保持不变**。

| 符号 | 类型 | 含义 |
|------|------|------|
| \(\mathcal{T}=\{1,2,\dots,24\}\) | 集合 | 现货市场时段集合 |
| \(t\) | 下标 | 现货时段索引，\(t\in\mathcal T\) |
| \(\mathcal{S}=\{1,2,3,4,5\}\) | 集合 | 调频交易时段集合 |
| \(s\) | 下标 | 调频时段索引，\(s\in\mathcal S\) |
| \(\mathcal{T}_s\subset\mathcal T\) | 集合 | 第 \(s\) 个调频时段对应的现货时段子集 |
| \(s(t)\) | 映射 | 时段 \(t\) 所属调频时段 |
| \(\mathcal{M}=\{1,2,\dots,M\}\) | 集合 | 报价分段集合，\(M=10\) |
| \(m\) | 下标 | 报价段索引，\(m\in\mathcal M\) |

---

## 1.2 已知参数

### 1.2.1 机组物理参数

**保持不变**：

\[
\overline P^{rated},\; P_s^{min},\; P_s^{max},\; W_m,\; UT,\; DT,\; RU,\; RD,\; \Delta t=1
\]

且仍有：

\[
P_s^{min}=0.30\overline P^{rated},\qquad P_s^{max}=\overline P^{rated}
\]

---

### 1.2.2 成本参数

**保持不变**：

\[
C^{SU},\; C^{NL},\; MC_m,\; P_{base},\; \overline c^E
\]

---

### 1.2.3 市场预测参数

原参数中以下量**保持输入形式不变**：

\[
\hat{\pi}_t^{DA},\quad \hat{\pi}_t^{RT},\quad \hat p_t^{RT},\quad \hat f_s^{FR},\quad \hat D_s^R,\quad \hat K_s
\]

但按建议[1]、[3]、[4]，新增以下**由预测值派生或用于稳健修正的参数**。

---

### 1.2.4 新增参数

#### （一）日前出清偏差修正参数【建议3】

1. **日前价格偏差修正值**
\[
\pi^{DA}_{bias} \ge 0
\]
含义：对 \(\hat\pi_t^{DA}\) 的系统性低估进行修正。推荐值：
\[
\pi^{DA}_{bias}=6.29\ \text{元/MWh}
\]

2. **修正后的日前价格**
\[
\tilde{\pi}_t^{DA}=\hat{\pi}_t^{DA}+\pi^{DA}_{bias},\qquad \forall t
\]

3. **日前出清安全阈值**
\[
\epsilon^{clear}>0
\]
含义：用于替代原 \(\epsilon=0.01\) 的出清安全带。推荐值：
\[
\epsilon^{clear}=10\ \text{元/MWh}
\]

---

#### （二）补偿收益鲁棒化参数【建议1】

4. **实时价格保护带**
\[
\gamma^{RT}\ge 0
\]
含义：对实时电价输入施加保守偏移，形成补偿收益的不利口径。推荐值：
\[
\gamma^{RT}=100\ \text{元/MWh}
\]

5. **上调补偿用不利实时价格**
\[
\pi_{t}^{RT,up}=\hat{\pi}_t^{RT}+\gamma^{RT},\qquad \forall t
\]
经济含义：上调补偿价差为
\(\min(c,1.2P_{base})-\pi^{RT}\)，
对机组最不利的是更高的实时电价，因此采用上偏移。

6. **下调补偿用不利实时价格**
\[
\pi_{t}^{RT,dn}=\hat{\pi}_t^{RT}-\gamma^{RT},\qquad \forall t
\]
经济含义：下调补偿价差为
\(\pi^{RT}-\max(c,0.85P_{base})\)，
对机组最不利的是更低的实时电价，因此采用下偏移。

> 说明：这里采用建议[1]明确允许的“保守价差口径”，即 worst-case 型处理；未额外扩展为多场景CVaR，以满足最小改动原则。

---

#### （三）报价平滑参数【建议2】

7. **相邻调频时段报价平滑上限**
\[
\Delta^{smooth}\ge 0
\]
含义：限制相邻调频时段同一报价段的报价跳变。推荐值：
\[
\Delta^{smooth}=120\ \text{元/MWh}
\]

---

#### （四）实时再调度/偏差缓冲参数【建议4】

8. **实时跟踪容差比例**
\[
\rho^{RT}\in[0,1]
\]
含义：允许实时实际出力围绕预测值 \(\hat p_t^{RT}\) 在一定比例范围内优化。推荐值：
\[
\rho^{RT}=15\%
\]

9. **实时再调度偏差惩罚系数**
\[
c^{adj}\ge 0
\]
单位：元/MWh。  
含义：对偏离 \(\hat p_t^{RT}\) 的再调度幅度施加惩罚。推荐值：
\[
c^{adj}=20\ \text{元/MWh}
\]

10. **实时跟踪容差绝对值上界**
\[
\Delta p_t^{tol}=\rho^{RT}\cdot P_{s(t)}^{max},\qquad \forall t
\]
含义：实时实际出力相对预测出力的最大允许调整范围。

---

#### （五）补偿收益风险折减参数【建议5】

11. **补偿收益风险折减系数**
\[
\alpha_{comp}\in[0,1]
\]
含义：将补偿收益按风险调整后的等效价值计入目标函数。推荐值：
\[
\alpha_{comp}=0.4
\]

---

## 1.3 决策变量

### 1.3.1 机组状态变量

**保持不变**：

\[
u_t,\; v_t,\; w_t
\]

---

### 1.3.2 报价决策变量

#### 改动前
原模型：
\[
c_m^E,\qquad m\in\mathcal M
\]
为**全日共享报价曲线**。

#### 改动后【建议2】
定义为分调频时段报价：
\[
c_{s,m}^E,\qquad \forall s\in\mathcal S,\; m\in\mathcal M
\]

含义：第 \(s\) 个调频时段、第 \(m\) 段电能量报价。

---

### 1.3.3 调频决策变量

**保持不变**：

\[
x_s,\; r_s^{up},\; r_s^{dn}
\]

---

### 1.3.4 中间变量与新增变量

#### （一）日前出清相关变量

原变量：

\[
z_{t,m},\; \delta_{t,m},\; p_t^m,\; p_t
\]

**保持不变**，但其约束中报价引用从 \(c_m^E\) 改为 \(c_{s(t),m}^E\)。

---

#### （二）实时出力与缓冲变量【建议4】

新增：

1. **实时实际出力**
\[
p_t^{RT},\qquad \forall t
\]
含义：优化模型内部决定的实时实际上网出力。

2. **向上再调度偏差**
\[
d_t^{up}\ge 0,\qquad \forall t
\]

3. **向下再调度偏差**
\[
d_t^{dn}\ge 0,\qquad \forall t
\]

满足：
\[
p_t^{RT}=\hat p_t^{RT}+d_t^{up}-d_t^{dn}
\]

其经济含义是：实时实际出力不再被强制等于预测值，而是在容差内可上调或下调。

---

#### （三）补偿电量中间变量

原补偿逻辑中实际使用的偏差电量，现明确写为：

\[
Q_t^{over}\ge 0,\qquad Q_t^{under}\ge 0,\qquad \forall t
\]

其中：

- \(Q_t^{over}\)：实时超发电量；
- \(Q_t^{under}\)：实时欠发电量。

---

# 2. 目标函数

---

## 2.1 改进后的总目标函数

按建议[1][4][5]，总目标改为：

\[
\boxed{
\max \Pi
=
\Pi^{DA}
+\Pi^{RT}
+\Pi^{FR}
+\alpha_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
-C^{adj}
}
\]

其中新增了：

- **\(\alpha_{comp}\Pi^{comp}\)**：补偿收益风险折减【建议5】；
- **\(C^{adj}\)**：实时再调度偏差惩罚成本【建议4】。

---

## 2.2 各项定义

---

### 2.2.1 日前电能量收益 \(\Pi^{DA}\)

**保持不变**：

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat{\pi}_t^{DA}\cdot p_t\cdot \Delta t
\]

> 说明：建议[3]要求修正 \(\pi^{DA}\) 用于**出清判定**，并未要求将结算收入口径改为修正值，因此日前收益结算仍按原预测输入 \(\hat{\pi}_t^{DA}\) 表示，**保持不变**。

经济含义：机组依据日前出清电量获得的电能量市场收入。

---

### 2.2.2 实时偏差结算 \(\Pi^{RT}\)

按建议[4]，将原式中的 \(\hat p_t^{RT}\) 改为可优化的实时实际出力 \(p_t^{RT}\)：

\[
\Pi^{RT}=\sum_{t=1}^{24}\hat{\pi}_t^{RT}\cdot (p_t^{RT}-p_t)\cdot \Delta t
\]

#### 与原模型对比
- 原模型：
\[
\Pi^{RT}_{old}=\sum_t \hat{\pi}_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]
- 改进后：
\[
\Pi^{RT}_{new}=\sum_t \hat{\pi}_t^{RT}(p_t^{RT}-p_t)\Delta t
\]

经济含义：  
实时市场中，实际出力与日前出清量之间的偏差按实时电价结算；但该“实际出力”不再机械等于预测值，而是机组在容差内可调的结果。

---

### 2.2.3 调频里程收益 \(\Pi^{FR}\)

**保持不变**：

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\cdot \hat f_s^{FR}\cdot \hat D_s^R\cdot \hat K_s
\]

---

### 2.2.4 调频量价补偿 \(\Pi^{comp}\)

按建议[1]与[4]，补偿收益改为基于：

- 可优化的实时实际出力 \(p_t^{RT}\)；
- 保守实时价格口径 \(\pi_t^{RT,up},\pi_t^{RT,dn}\)。

先定义：

\[
Q_t^{over}=\max(0,p_t^{RT}-p_t)\cdot \Delta t
\]
\[
Q_t^{under}=\max(0,p_t-p_t^{RT})\cdot \Delta t
\]

再定义补偿收益：

\[
\Pi^{comp}=\sum_{t=1}^{24}\left(R_t^{comp,up}+R_t^{comp,dn}\right)
\]

其中：

#### 上调补偿【建议1】
\[
R_t^{comp,up}
=
Q_t^{over}\cdot
\left[
\min\!\left(c_{s(t),m^*(t)}^E,\;1.2P_{base}\right)-\pi_t^{RT,up}
\right]^+
\]

#### 下调补偿【建议1】
\[
R_t^{comp,dn}
=
Q_t^{under}\cdot
\left[
\pi_t^{RT,dn}-\max\!\left(c_{s(t),m^*(t)}^E,\;0.85P_{base}\right)
\right]^+
\]

这里 \(m^*(t)\) 表示时段 \(t\) 的边际报价段。

---

### 2.2.5 发电燃料成本 \(C^{gen}\)

**保持不变**：

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1\cdot P_{s(t)}^{min}\cdot u_t
+
\sum_{m=1}^{M}MC_m\cdot p_t^m
\right)\Delta t
\]

---

### 2.2.6 启动费用 \(C^{start}\)

**保持不变**：

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

---

### 2.2.7 空载费用 \(C^{NL,total}\)

**保持不变**：

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

---

### 2.2.8 新增：实时再调度偏差惩罚成本 \(C^{adj}\)【建议4】

\[
C^{adj}
=
c^{adj}\sum_{t=1}^{24}(d_t^{up}+d_t^{dn})\Delta t
\]

经济含义：  
当模型为了降低补偿风险或优化实时偏差收益而使 \(p_t^{RT}\) 偏离 \(\hat p_t^{RT}\) 时，需付出调整成本或资源占用成本。该项防止模型过度依赖再调度自由度。

---

## 2.3 目标函数经济含义对比

### 改动前
\[
\max \Pi
=
\Pi^{DA}
+\Pi^{RT}
+\Pi^{FR}
+\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
\]

### 改动后
\[
\max \Pi
=
\Pi^{DA}
+\Pi^{RT}
+\Pi^{FR}
+\alpha_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
-C^{adj}
\]

### 因果逻辑说明

- **为什么这样改**：  
  - 建议[1]指出 \(\hat{\pi}_t^{RT}\) 失效，不能继续作为补偿收益的精确套利输入；
  - 建议[4]指出 \(p_t^{RT}=\hat p_t^{RT}\) 的硬绑定会把预测误差 1:1 传导到补偿电量；
  - 建议[5]指出即便不改结构，也应先下调补偿收益在目标中的风险等效权重。
- **改了什么**：  
  1. 用保守实时价格替代补偿中的单点实时价格；
  2. 用可调 \(p_t^{RT}\) 替代硬绑定 \(\hat p_t^{RT}\)；
  3. 对 \(\Pi^{comp}\) 增加折减系数 \(\alpha_{comp}\)；
  4. 增加再调度惩罚成本 \(C^{adj}\)。
- **预期效果**：  
  降低补偿收益链条对失效实时预测的过度响应，抑制报价策略对补偿套利的错误追逐。

---

# 3. 约束条件

---

## 3.1 机组启停逻辑

**保持不变**：

\[
\text{(C1)}\quad v_t-w_t=u_t-u_{t-1},\qquad \forall t
\]

\[
\text{(C2)}\quad v_t+w_t\le 1,\qquad \forall t
\]

---

## 3.2 最小开停机时间

**保持不变**：

\[
\text{(C3)}\quad
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau \ge UT\cdot v_t,\qquad \forall t
\]

\[
\text{(C4)}\quad
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT\cdot w_t,\qquad \forall t
\]

\[
\text{(C5)}\quad u_0=1,\; T^{on,init}\ge UT
\]

---

## 3.3 出力上下限

**保持不变**：

\[
\text{(C6)}\quad
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\qquad \forall t
\]

\[
\text{(C7)}\quad P_s^{min}=0.30\overline P^{rated},\qquad \forall s
\]

\[
\text{(C8)}\quad P_s^{max}=\overline P^{rated},\qquad \forall s
\]

---

## 3.4 爬坡约束

**保持不变**：

\[
\text{(C9)}\quad
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}v_t,\qquad \forall t
\]

\[
\text{(C10)}\quad
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}w_t,\qquad \forall t
\]

---

## 3.5 报价曲线约束

---

### 3.5.1 时段内单调报价约束【建议2】

#### 改动前
\[
\text{(C11-old)}\quad 0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

#### 改动后
对每个调频时段 \(s\)，分别设报价曲线：

\[
\text{(C11a)}\quad
0\le c_{s,1}^E\le c_{s,2}^E\le \cdots \le c_{s,M}^E\le \overline c^E,
\qquad \forall s\in\mathcal S
\]

经济含义：各调频时段内报价段仍满足非降规律，但不再共用全天同一条曲线。

---

### 3.5.2 跨时段报价平滑约束【建议2】

新增：

\[
\text{(C11b1)}\quad
c_{s+1,m}^E-c_{s,m}^E\le \Delta^{smooth},
\qquad \forall s=1,\dots,|\mathcal S|-1,\; \forall m
\]

\[
\text{(C11b2)}\quad
c_{s,m}^E-c_{s+1,m}^E\le \Delta^{smooth},
\qquad \forall s=1,\dots,|\mathcal S|-1,\; \forall m
\]

等价写为：
\[
|c_{s+1,m}^E-c_{s,m}^E|\le \Delta^{smooth}
\]

经济含义：允许时段间报价调整，但限制相邻时段同一报价段跳变过大，避免局部误差引起报价剧烈跃迁。

---

### 3.5.3 报量段宽度

**保持不变**：

\[
\text{(C12)}\quad W_m>0,\qquad \forall m
\]

\[
\text{(C12a)}\quad
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\qquad \forall s
\]

---

## 3.6 日前出清逻辑约束

---

### 3.6.1 完全中标判定【建议3】

#### 改动前
\[
\hat{\pi}_t^{DA}-c_m^E \le \overline c^E z_{t,m}
\]
\[
\hat{\pi}_t^{DA}-c_m^E \ge \epsilon + (\epsilon-\overline c^E)(1-z_{t,m})
\]

其中 \(\epsilon=0.01\)。

#### 改动后
按建议[3]，使用修正后的日前价格 \(\tilde{\pi}_t^{DA}\) 以及安全阈值 \(\epsilon^{clear}\)，并将报价替换为分时段报价 \(c_{s(t),m}^E\)：

\[
\text{(C13a)}\quad
\tilde{\pi}_t^{DA}-c_{s(t),m}^E \le \overline c^E \cdot z_{t,m},
\qquad \forall t,m
\]

\[
\text{(C13b)}\quad
\tilde{\pi}_t^{DA}-c_{s(t),m}^E
\ge
\epsilon^{clear}+(\epsilon^{clear}-\overline c^E)(1-z_{t,m}),
\qquad \forall t,m
\]

其中：
\[
\tilde{\pi}_t^{DA}=\hat{\pi}_t^{DA}+\pi_{bias}^{DA}
\]

#### 因果逻辑说明
- **为什么这样改**：建议[3]指出 \(\pi^{DA}\) 存在系统性低估，且原阈值过于贴边；
- **改了什么**：将用于出清判定的价格由 \(\hat\pi_t^{DA}\) 改为 \(\tilde\pi_t^{DA}\)，将 \(\epsilon\) 由 \(0.01\) 提升为 \(\epsilon^{clear}\)；
- **预期效果**：减少边界段在预测/真实场景间的翻转，提高 \(z_{t,m}\)、\(\delta_{t,m}\)、\(p_t\) 的稳定性。

---

### 3.6.2 边际段判定

**逻辑保持不变**，仅报价索引口径与上文一致：

\[
\text{(C14a)}\quad \delta_{t,m}\le 1-z_{t,m},\qquad \forall t,m
\]

\[
\text{(C14b)}\quad \sum_{m=1}^{M}\delta_{t,m}\le 1,\qquad \forall t
\]

---

### 3.6.3 各段中标出力

**保持不变**：

\[
\text{(C15a)}\quad
p_t^m\ge W_m(z_{t,m}+u_t-1),\qquad \forall t,m
\]

\[
\text{(C15b)}\quad
p_t^m\le W_m(z_{t,m}+\delta_{t,m}),\qquad \forall t,m
\]

\[
\text{(C15c)}\quad
p_t^m\le W_m u_t,\qquad \forall t,m
\]

---

### 3.6.4 报价段顺序出清

**保持不变**：

\[
\text{(C16)}\quad
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\qquad \forall t,\; m=1,\dots,M-1
\]

---

### 3.6.5 日前总出力

**保持不变**：

\[
\text{(C17)}\quad
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\qquad \forall t
\]

---

## 3.7 调频市场约束

**保持不变**：

\[
\text{(C18)}\quad
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\qquad \forall s
\]

\[
\text{(C19)}\quad
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\qquad \forall t
\]

\[
\text{(C19')}
\quad
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\qquad \forall t
\]

\[
\text{(C20)}\quad
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}
\ge 0.35\overline P^{rated}x_s,\qquad \forall s
\]

\[
\text{(C21)}\quad
x_s\le u_t,\qquad \forall t\in\mathcal T_s,\;\forall s
\]

---

## 3.8 实时实际上网出力约束

这是建议[4]要求改动的核心部分。

---

### 3.8.1 改动前逻辑

原实现等价于开机时：

\[
p_t^{RT}=\hat p_t^{RT}
\]

停机时：

\[
p_t^{RT}=0
\]

这是一种对 \(\hat p_t^{RT}\) 的**硬绑定**。

---

### 3.8.2 改动后：实时再调度/偏差缓冲约束【建议4】

#### （1）实时出力分解式

\[
\text{(C17b-1)}\quad
p_t^{RT}=\hat p_t^{RT}+d_t^{up}-d_t^{dn},
\qquad \forall t
\]

#### （2）跟踪容差约束

\[
\text{(C17b-2)}\quad
0\le d_t^{up}\le \Delta p_t^{tol}\cdot u_t,
\qquad \forall t
\]

\[
\text{(C17b-3)}\quad
0\le d_t^{dn}\le \Delta p_t^{tol}\cdot u_t,
\qquad \forall t
\]

其中：
\[
\Delta p_t^{tol}=\rho^{RT}P_{s(t)}^{max}
\]

#### （3）实时出力物理边界

\[
\text{(C17b-4)}\quad
0\le p_t^{RT}\le P_{s(t)}^{max}u_t,
\qquad \forall t
\]

> 说明：这是建议[4]明确提出的“围绕预测可调实现”。  
> 未额外加入新的实时爬坡或额外联动机制，因为建议中未要求。

#### 因果逻辑说明
- **为什么这样改**：原模型将 \(p_t^{RT}\) 与 \(\hat p_t^{RT}\) 强制相等，预测误差直接成为补偿电量误差；
- **改了什么**：引入 \(d_t^{up},d_t^{dn}\)，使 \(p_t^{RT}\) 可在容差内偏离预测值，并在目标函数中为该偏离支付代价；
- **预期效果**：\(Q_t^{over},Q_t^{under}\) 不再是预测误差的机械映射，而是受到优化控制的偏差结果。

---

## 3.9 补偿电量定义约束

按建议[4]，补偿电量基于 \(p_t^{RT}\) 与 \(p_t\) 的差值定义。

\[
\text{(C23a)}\quad
Q_t^{over}\ge (p_t^{RT}-p_t)\Delta t,\qquad \forall t
\]

\[
\text{(C23b)}\quad
Q_t^{over}\ge 0,\qquad \forall t
\]

\[
\text{(C23c)}\quad
Q_t^{under}\ge (p_t-p_t^{RT})\Delta t,\qquad \forall t
\]

\[
\text{(C23d)}\quad
Q_t^{under}\ge 0,\qquad \forall t
\]

若需与 \(\max(\cdot,0)\) 完全等价，则在最优解中由于目标函数仅通过补偿收益正向使用、不会主动放大无效电量，这组定义足以表达补偿逻辑。原模型已有相应链式辅助结构时，其他线性化细节**保持不变**。

---

## 3.10 补偿价差定义

按建议[1]，只修改实时价格口径，其他补偿上限/下限规则**保持不变**。

### 3.10.1 上调补偿价差【建议1】

\[
\text{(C24a)}\quad
Spread_t^{up}
=
\left[
\min\!\left(c_{s(t),m^*(t)}^E,\;1.2P_{base}\right)-\pi_t^{RT,up}
\right]^+,\qquad \forall t
\]

其中：
\[
\pi_t^{RT,up}=\hat{\pi}_t^{RT}+\gamma^{RT}
\]

### 3.10.2 下调补偿价差【建议1】

\[
\text{(C24b)}\quad
Spread_t^{dn}
=
\left[
\pi_t^{RT,dn}-\max\!\left(c_{s(t),m^*(t)}^E,\;0.85P_{base}\right)
\right]^+,\qquad \forall t
\]

其中：
\[
\pi_t^{RT,dn}=\hat{\pi}_t^{RT}-\gamma^{RT}
\]

### 3.10.3 补偿收益计算

\[
\text{(C24c)}\quad
R_t^{comp,up}=Q_t^{over}\cdot Spread_t^{up},\qquad \forall t
\]

\[
\text{(C24d)}\quad
R_t^{comp,dn}=Q_t^{under}\cdot Spread_t^{dn},\qquad \forall t
\]

---

## 3.11 变量域

原变量域基础上，新增变量域如下。

### 3.11.1 原有变量域

**保持不变**：

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\]

其余原连续变量非负。

### 3.11.2 新增变量域

\[
c_{s,m}^E\ge 0,\qquad \forall s,m
\]

\[
p_t^{RT}\ge 0,\qquad \forall t
\]

\[
d_t^{up}\ge 0,\quad d_t^{dn}\ge 0,\qquad \forall t
\]

\[
Q_t^{over}\ge 0,\quad Q_t^{under}\ge 0,\qquad \forall t
\]

\[
R_t^{comp,up}\ge 0,\quad R_t^{comp,dn}\ge 0,\qquad \forall t
\]

---

# 4. 改进后的完整模型汇总

---

\[
\boxed{
\max \Pi
=
\Pi^{DA}
+\Pi^{RT}
+\Pi^{FR}
+\alpha_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
-C^{adj}
}
\]

其中：

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat{\pi}_t^{DA}p_t\Delta t
\]

\[
\Pi^{RT}=\sum_{t=1}^{24}\hat{\pi}_t^{RT}(p_t^{RT}-p_t)\Delta t
\]

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

\[
\Pi^{comp}=\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t
\]

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

\[
C^{adj}=c^{adj}\sum_{t=1}^{24}(d_t^{up}+d_t^{dn})\Delta t
\]

满足约束：

- (C1)–(C10)：机组启停、最小开停机、出力上下限、爬坡约束，**保持不变**；
- (C11a)–(C11b2)：分时段报价单调与跨时段平滑【建议2】；
- (C12)–(C12a)：报量段宽度，**保持不变**；
- (C13a)–(C13b)：日前出清偏差修正与安全阈值【建议3】；
- (C14a)–(C17)：边际段、出力段、总出力，**保持不变**；
- (C18)–(C21)：调频市场约束，**保持不变**；
- (C17b-1)–(C17b-4)：实时再调度/偏差缓冲【建议4】；
- (C23a)–(C23d)：补偿电量定义【建议4】；
- (C24a)–(C24d)：保守实时价格口径下的补偿价差与补偿收益【建议1】；
- \(\alpha_{comp}\) 进入目标函数【建议5】。

---

# 5. 与原模型的差异对比说明

以下按建议编号逐条对应说明。

---

## 5.1 建议[1]：补偿收益由单点 \(\hat\pi_t^{RT}\) 驱动改为鲁棒/保守收益评估

### 改动前
补偿价差直接由单点实时电价决定：

\[
\left[\min(c_{m^*(t)}^E,1.2P_{base})-\hat{\pi}_t^{RT}\right]^+
\]
\[
\left[\hat{\pi}_t^{RT}-\max(c_{m^*(t)}^E,0.85P_{base})\right]^+
\]

### 改动后
改为保守口径：

\[
\pi_t^{RT,up}=\hat{\pi}_t^{RT}+\gamma^{RT}
\]
\[
\pi_t^{RT,dn}=\hat{\pi}_t^{RT}-\gamma^{RT}
\]

并在补偿价差中分别使用：

\[
\left[\min(c_{s(t),m^*(t)}^E,1.2P_{base})-\pi_t^{RT,up}\right]^+
\]

\[
\left[\pi_t^{RT,dn}-\max(c_{s(t),m^*(t)}^E,0.85P_{base})\right]^+
\]

### 为什么这样改
因为建议[1]明确指出：\(\pi_t^{RT}\) 预测“仅用于定性方向判断，不可用于精确套利计算”。

### 预期效果
降低补偿收益链条对实时电价失效预测的敏感性，削弱错误套利激励。

---

## 5.2 建议[2]：全日共享报价曲线改为分时段报价曲线，并增加平滑约束

### 改动前
\[
c_m^E,\quad m=1,\dots,M
\]
全天仅一组报价，且：
\[
0\le c_1^E\le \cdots \le c_M^E\le \overline c^E
\]

### 改动后
\[
c_{s,m}^E,\quad \forall s,m
\]
每个调频时段分别报价：
\[
0\le c_{s,1}^E\le \cdots \le c_{s,M}^E\le \overline c^E
\]

新增平滑约束：
\[
|c_{s+1,m}^E-c_{s,m}^E|\le \Delta^{smooth}
\]

### 为什么这样改
建议[2]指出：全日共享报价导致局部误差通过单调约束扩散为全天联动跃迁。

### 预期效果
将误差影响局部化，减少报价极端跳变。

---

## 5.3 建议[3]：对 \(\pi^{DA}\) 做偏差修正，并提高出清判定安全阈值

### 改动前
\[
\hat{\pi}_t^{DA}-c_m^E
\]
直接参与出清判定，且
\[
\epsilon=0.01
\]

### 改动后
定义：
\[
\tilde{\pi}_t^{DA}=\hat{\pi}_t^{DA}+\pi_{bias}^{DA}
\]
并用：
\[
\epsilon^{clear}=10\ \text{元/MWh}
\]
替换原 \(\epsilon\)。

### 为什么这样改
建议[3]指出：\(\pi^{DA}\) 虽总体可靠，但存在系统性低估，原阈值过硬导致边界段频繁翻转。

### 预期效果
降低 \(z_{t,m}\)、\(\delta_{t,m}\)、\(p_t\) 的边界敏感性。

---

## 5.4 建议[4]：引入实时再调度/偏差缓冲变量，解除 \(p_t^{RT}=\hat p_t^{RT}\) 硬绑定

### 改动前
开机时等价于：
\[
p_t^{RT}=\hat p_t^{RT}
\]

### 改动后
引入：
\[
p_t^{RT}=\hat p_t^{RT}+d_t^{up}-d_t^{dn}
\]
并约束：
\[
0\le d_t^{up},d_t^{dn}\le \rho^{RT}P_{s(t)}^{max}u_t
\]

同时新增：
\[
C^{adj}=c^{adj}\sum_t(d_t^{up}+d_t^{dn})\Delta t
\]

### 为什么这样改
建议[4]指出：只要 \(p_t^{RT}\) 仍被硬绑定到 \(\hat p_t^{RT}\)，预测误差就会 1:1 传导到补偿偏差量。

### 预期效果
使 \(Q_t^{over},Q_t^{under}\) 成为可控优化结果，而非预测误差的机械复制。

---

## 5.5 建议[5]：下调补偿收益在目标函数中的风险等效权重

### 改动前
\[
+\Pi^{comp}
\]

### 改动后
\[
+\alpha_{comp}\Pi^{comp},\qquad \alpha_{comp}\in[0,1]
\]

推荐：
\[
\alpha_{comp}=0.4
\]

### 为什么这样改
建议[5]指出：在 \(\pi^{RT}\) 预测失效的情况下，补偿收益仍按 100% 确定性收益使用，会导致目标函数错误追逐补偿套利。

### 预期效果
降低补偿收益对报价和边际段选择的主导性，使策略更多回归发电成本、日前收益和调频容量约束主导。

---

# 6. 未改动部分说明

以下内容**保持不变**，因为改进建议中未要求修改：

1. 机组启停逻辑 \(u_t,v_t,w_t\)；
2. 最小开机时间、最小停机时间约束；
3. 日前总出力上下限；
4. 爬坡约束；
5. 固定报量段宽度 \(W_m\)；
6. 边际段变量 \(\delta_{t,m}\) 与段顺序逻辑；
7. 调频参与二元变量 \(x_s\)；
8. 调频预留容量约束 \(r_s^{up},r_s^{dn}\)；
9. 调频里程收益 \(\Pi^{FR}\) 的基本形式；
10. 发电燃料成本、启动费用、空载费用的计算方式。

---

如果你需要，我下一步可以把这份内容继续整理成一版**论文/报告可直接粘贴的“标准数学模型排版版”**，把所有公式按“目标函数—约束—说明”统一编号成正式文档格式。