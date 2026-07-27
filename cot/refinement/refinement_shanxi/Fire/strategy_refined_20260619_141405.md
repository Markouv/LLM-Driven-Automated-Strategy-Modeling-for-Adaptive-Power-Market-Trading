以下给出**严格依据建议[1]–[6]**修订后的完整优化模型。除被建议明确要求修改的部分外，其余逻辑均**保持不变**。

---

# 改进后的非供热燃煤机组“现货 + 调频”联合报价优化模型

---

## 0. 改进说明总览

本次改进仅对应以下建议：

- **建议[1]**：将日前出清由“单点预测硬判定”改为“鲁棒/情景化判定”
- **建议[2]**：取消 \(p_{rt}\) 对 \(\hat p^{RT}\) 的硬绑定，引入实时再调度机制
- **建议[3]**：对下降爬坡约束 C10 引入保守安全裕量
- **建议[4]**：对 \(\pi^{RT}\) 做 MBE 修正，并在实时收益/补偿口径中加入 5% 安全裕量
- **建议[5]**：重构目标函数，降低失效套利信号权重并加入稳健惩罚项
- **建议[6]**：为报价曲线增加成本锚定与段间价差上限

未被上述建议涉及的部分，均**保持不变**。

---

# 1. 符号定义

## 1.1 集合与下标

与原模型**保持不变**：

- 现货时段集合：\(\mathcal T=\{1,2,\dots,24\}\)
- 调频时段集合：\(\mathcal S=\{1,2,3,4,5\}\)
- 第 \(s\) 个调频时段对应的现货时段子集：\(\mathcal T_s\)
- 报价分段集合：\(\mathcal M=\{1,2,\dots,M\}\)，其中 \(M=10\)

---

## 1.2 已知参数

### 1.2.1 原有参数

原模型中的以下参数**保持不变**：

- 机组物理参数：\(\overline P^{rated}, P_s^{min}, P_s^{max}, W_m, UT, DT, RU, RD, \Delta t\)
- 成本参数：\(C^{SU}, C^{NL}, MC_m, P_{base}, \overline c^E\)
- 市场预测参数中的以下部分：\(\hat f_s^{FR}, \hat D_s^R, \hat K_s\)
- 初始状态参数：\(u_0, T^{on,init}\)

---

### 1.2.2 修订后的市场预测与鲁棒参数

依据**建议[1]、[3]、[4]、[5]、[6]**，新增或修订如下参数。

#### （1）日前鲁棒价格参数【建议[1]】

用保守日前价格 \(\tilde \pi_t^{DA}\) 替代原单点价格 \(\hat \pi_t^{DA}\) 参与出清判定。

定义为以下两种口径之一：

\[
\tilde{\pi}_t^{DA}=Q_{20\%}(\pi_t^{DA})
\]

或在仍使用单点预测输入时采用误差折减：

\[
\tilde{\pi}_t^{DA}=\hat{\pi}_t^{DA}-g^{DA}
\]

其中：

- \(g^{DA}\ge 0\)：日前价格保护裕量，单位元/MWh  
- 推荐取值（依据建议[1]）：
\[
g^{DA}=0.8\times MAE_{\pi^{DA}}\approx 0.8\times 110.39 \approx 88
\]

说明：  
原有输入 \(\hat \pi_t^{DA}\) **保留**，但在出清判定中不再直接使用，而是改用 \(\tilde \pi_t^{DA}\)。

---

#### （2）实时价格偏差修正与安全裕量参数【建议[4]】

对实时价格预测 \(\hat \pi_t^{RT}\) 先做偏差修正：

\[
\tilde{\pi}_t^{RT}=\hat{\pi}_t^{RT}-b^{RT}
\]

其中：

- \(b^{RT}\)：实时价格系统性偏差修正项，单位元/MWh  
- 推荐值：
\[
b^{RT}=5.16
\]

再区分收益侧与成本/回购侧的保守价格口径：

\[
\pi_{t}^{RT,sell}=(1-\eta^{RT})\tilde{\pi}_t^{RT}
\]

\[
\pi_{t}^{RT,buy}=(1+\eta^{RT})\tilde{\pi}_t^{RT}
\]

其中：

- \(\eta^{RT}\)：实时价格安全裕量系数  
- 推荐值：
\[
\eta^{RT}=0.05
\]

经济含义：
- \(\pi_t^{RT,sell}\)：用于“卖出/获得收益”口径，保守下调
- \(\pi_t^{RT,buy}\)：用于“回购/成本”口径，保守上调

---

#### （3）实时再调度偏差上限参数【建议[2]】

\[
\overline e^{up},\ \overline e^{dn}
\]

分别表示实时上调、下调偏离日前计划的最大允许幅度，单位 MW。  
建议取：

\[
\overline e^{up}=\overline e^{dn}= \gamma^{RT}\overline P^{rated}
\]

其中：

\[
\gamma^{RT}=0.15
\]

即推荐：

\[
\overline e^{up}=\overline e^{dn}=0.15\overline P^{rated}
\]

---

#### （4）下降爬坡安全裕量参数【建议[3]】

定义有效下坡能力：

\[
RD^{eff}=(1-\alpha^{RD})RD
\]

其中：

- \(\alpha^{RD}\)：下降爬坡保守折减系数
- 推荐值：
\[
\alpha^{RD}\in[0.10,0.15],\quad \text{起步建议 }0.15
\]

---

#### （5）风险调整目标权重参数【建议[5]】

\[
\beta_{DA},\ \beta_{RT},\ \beta_{comp}
\]

分别为日前收益、实时偏差收益、调频补偿收益的风险调整权重。推荐值：

\[
\beta_{DA}=0.6,\qquad \beta_{RT}=0.8,\qquad \beta_{comp}=0.5
\]

说明：调频里程收益 \(\Pi^{FR}\) 保持原权重 1，不做折减；这是建议[5]明确给出的处理方式。

---

#### （6）出力平滑惩罚参数【建议[5]】

\[
\lambda_p \ge 0
\]

表示日前出力相邻时段波动的平滑惩罚系数，单位元/MW。推荐值：

\[
\lambda_p \in [10,20]
\]

---

#### （7）报价曲线锚定与段间跳变参数【建议[6]】

- \(\overline \Delta^{markup}\)：报价相对边际成本的最大加价幅度，单位元/MWh  
  推荐值：
  \[
  \overline \Delta^{markup}=100
  \]

- \(\Delta^{step}_{max}\)：相邻报价段最大价差，单位元/MWh  
  推荐值：
  \[
  \Delta^{step}_{max}=40
  \]

---

## 1.3 决策变量

### 1.3.1 原有变量

以下变量**保持不变**：

- 机组状态：\(u_t,v_t,w_t\)
- 电能量报价：\(c_m^E\)
- 调频决策：\(x_s,r_s^{up},r_s^{dn}\)
- 出清逻辑相关变量：\(z_{t,m},\delta_{t,m},p_t^m,p_t\)

---

### 1.3.2 新增变量【建议[2]、建议[5]】

#### （1）实时实际出力变量【建议[2]】

\[
p_{rt,t}\ge 0
\]

表示第 \(t\) 时段实时实际出力，单位 MW。

---

#### （2）实时再调度偏差变量【建议[2]】

\[
e_t^+ \ge 0,\qquad e_t^- \ge 0
\]

分别表示相对日前计划 \(p_t\) 的实时上偏差、下偏差，单位 MW。

定义关系：

\[
p_{rt,t}=p_t+e_t^+-e_t^-
\]

---

#### （3）偏差结算电量变量【建议[2]】

\[
Q_t^{over}\ge 0,\qquad Q_t^{under}\ge 0
\]

分别表示实时相对日前的超发电量、欠发电量，单位 MWh。由于 \(\Delta t=1\)h，也可等价理解为 MW·h。

---

#### （4）出力平滑辅助变量【建议[5]】

\[
d_t^p \ge 0,\qquad t=2,\dots,24
\]

表示相邻日前出力变化绝对值的线性化辅助变量，满足：

\[
d_t^p \ge p_t-p_{t-1},\qquad d_t^p \ge p_{t-1}-p_t
\]

因此 \(d_t^p = |p_t-p_{t-1}|\) 在最优时成立。

---

# 2. 约束条件

---

## 2.1 机组启停逻辑

以下约束**保持不变**：

**(C1)**  
\[
v_t-w_t=u_t-u_{t-1},\qquad \forall t\in\mathcal T
\]

**(C2)**  
\[
v_t+w_t\le 1,\qquad \forall t\in\mathcal T
\]

---

## 2.2 最小开停机时间

以下约束**保持不变**：

**(C3)**  
\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau \ge UT\cdot v_t,\qquad \forall t
\]

**(C4)**  
\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT\cdot w_t,\qquad \forall t
\]

**(C5)**  
\[
u_0=1,\qquad T^{on,init}\ge UT
\]

---

## 2.3 出力上下限

以下约束**保持不变**：

**(C6)**  
\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\qquad \forall t
\]

**(C7)**  
\[
P_s^{min}=0.30\cdot \overline P^{rated},\qquad \forall s
\]

**(C8)**  
\[
P_s^{max}=\overline P^{rated},\qquad \forall s
\]

---

## 2.4 爬坡约束

### 2.4.1 上升爬坡约束

**保持不变**：

**(C9)**  
\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}\cdot v_t,\qquad \forall t
\]

---

### 2.4.2 下降爬坡约束【建议[3]】

#### 改动前
原约束为：

\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}\cdot w_t,\qquad \forall t
\]

#### 改动后
将名义下坡能力 \(RD\) 替换为保守折减后的有效下坡能力 \(RD^{eff}\)：

\[
RD^{eff}=(1-\alpha^{RD})RD
\]

并改写为：

**(C10\(^\star\))**  
\[
p_{t-1}-p_t\le RD^{eff}\cdot u_t+P_{s(t)}^{min}\cdot w_t,\qquad \forall t
\]

#### 因果逻辑说明
- **来源建议编号**：建议[3]
- **为什么这样改**：原约束形式合理，但在错误出力轨迹下易被过早触发；因此仅对参数边界做保守校准
- **改了什么**：把 \(RD\) 改为 \((1-\alpha^{RD})RD\)
- **预期效果**：为预测误差预留下降调节缓冲，降低 C10 误触发频率，改善出力路径稳定性

---

## 2.5 报价曲线约束

### 2.5.1 单调性约束

原有单调性结构**保留**，即：

**(C11a)**  
\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

---

### 2.5.2 成本锚定约束【建议[6]】

在原单调约束基础上新增：

**(C11b)**  
\[
MC_m \le c_m^E \le MC_m+\overline \Delta^{markup},\qquad \forall m\in\mathcal M
\]

经济含义：  
每一段报价不得低于对应边际成本，同时其高于成本的加价幅度受控，防止整条报价曲线在错误价格信号下整体漂移。

---

### 2.5.3 段间价差上限约束【建议[6]】

新增：

**(C11c)**  
\[
0\le c_{m+1}^E-c_m^E\le \Delta^{step}_{max},\qquad \forall m=1,\dots,M-1
\]

说明：  
左侧非负性已由单调约束包含，但这里保留写出以突出“局部平滑”的完整逻辑。

#### 因果逻辑说明
- **来源建议编号**：建议[6]
- **为什么这样改**：原模型只有“非降”限制，没有成本锚定和局部跳变控制，导致错误信号可沿整条曲线放大
- **改了什么**：新增报价下界、报价上界及相邻段价差上限
- **预期效果**：抑制 \(c_E\) 的非经济漂移，降低补偿项与中标段联动波动

---

### 2.5.4 固定段宽约束

以下约束**保持不变**：

**(C12)**  
\[
W_m>0,\qquad \forall m
\]

**(C12a)**  
\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\qquad \forall s
\]

---

## 2.6 日前出清逻辑

### 2.6.1 完全中标判定【建议[1]】

#### 改动前
原判定直接使用单点预测价格 \(\hat \pi_t^{DA}\)：

\[
\hat{\pi}_t^{DA}-c_m^E\le \overline c^E z_{t,m}
\]

\[
\hat{\pi}_t^{DA}-c_m^E\ge \epsilon+(\epsilon-\overline c^E)(1-z_{t,m})
\]

#### 改动后
将 \(\hat{\pi}_t^{DA}\) 替换为保守价格 \(\tilde{\pi}_t^{DA}\)：

**(C13\(^\star\))**  
\[
\tilde{\pi}_t^{DA}-c_m^E\le M^{clear} z_{t,m},\qquad \forall t,m
\]

\[
\tilde{\pi}_t^{DA}-c_m^E\ge \epsilon+(\epsilon-M^{clear})(1-z_{t,m}),\qquad \forall t,m
\]

其中 \(M^{clear}\) 为足够大的常数，可沿用原大M口径，通常取 \(\overline c^E\) 量级。

说明：  
出清判定结构**保持不变**，仅将驱动价格从单点预测改为保守/情景化价格输入，这符合“在保持原有预测值输入形式基础上改进”的要求。

#### 因果逻辑说明
- **来源建议编号**：建议[1]
- **为什么这样改**：问题根源在于“单点预测价格直接决定中标状态”的硬判定结构对 \(\pi^{DA}\) 误差极度敏感
- **改了什么**：用 \(\tilde \pi_t^{DA}\) 代替 \(\hat \pi_t^{DA}\)
- **预期效果**：减少 \(z_{t,m}\)、\(\delta_{t,m}\)、\(p_t^m\)、\(p_t\) 的离散翻转，提升出清稳定性

---

### 2.6.2 边际段判定、段顺序与日前总出力

以下约束**保持不变**：

**(C14)**  
\[
\delta_{t,m}\le 1-z_{t,m},\qquad \forall t,m
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\qquad \forall t
\]

**(C15)**  
\[
p_t^m \ge W_m(z_{t,m}+u_t-1),\qquad \forall t,m
\]

\[
p_t^m \le W_m(z_{t,m}+\delta_{t,m}),\qquad \forall t,m
\]

\[
p_t^m \le W_m u_t,\qquad \forall t,m
\]

**(C16)**  
\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\qquad \forall t,\ m=1,\dots,M-1
\]

**(C17)**  
\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\qquad \forall t
\]

---

## 2.7 实时再调度与偏差结算约束【建议[2]】

这是本次结构性改动的核心之一。

### 2.7.1 改动前
原模型以预测值硬绑定实时实际出力，即在线时近似强制：

\[
p_{rt,t}=\hat p_t^{RT}
\]

这部分逻辑现**删除**，因为建议[2]明确要求取消“预测值 = 交付值”的结构。

---

### 2.7.2 改动后：实时再调度平衡方程

新增实时出力与再调度偏差关系：

**(C17b-1)**  
\[
p_{rt,t}=p_t+e_t^+-e_t^-,\qquad \forall t
\]

经济含义：  
实时出力不再由预测值直接决定，而是以前一阶段的日前计划 \(p_t\) 为基准，通过上调 \(e_t^+\) 或下调 \(e_t^-\) 进行再调度修正。

---

### 2.7.3 实时再调度偏差上限

**(C17b-2)**  
\[
0\le e_t^+\le \overline e^{up},\qquad \forall t
\]

**(C17b-3)**  
\[
0\le e_t^-\le \overline e^{dn},\qquad \forall t
\]

推荐：

\[
\overline e^{up}=\overline e^{dn}=0.15\overline P^{rated}
\]

---

### 2.7.4 实时实际出力边界

**(C17b-4)**  
\[
P_{s(t)}^{min}u_t\le p_{rt,t}\le P_{s(t)}^{max}u_t,\qquad \forall t
\]

说明：  
机组实时实际出力仍须满足物理上下限；该逻辑是对原模型物理可行性的延续，非新增策略偏好。

---

### 2.7.5 超发/欠发电量定义

由实时与日前出力差异定义：

**(C17b-5)**  
\[
Q_t^{over}\ge (p_{rt,t}-p_t)\Delta t,\qquad \forall t
\]

**(C17b-6)**  
\[
Q_t^{over}\ge 0,\qquad \forall t
\]

**(C17b-7)**  
\[
Q_t^{under}\ge (p_t-p_{rt,t})\Delta t,\qquad \forall t
\]

**(C17b-8)**  
\[
Q_t^{under}\ge 0,\qquad \forall t
\]

在利润最大化且补偿公式按正部构造的情况下，上述约束对应：

\[
Q_t^{over}=\max\{0,(p_{rt,t}-p_t)\Delta t\}
\]

\[
Q_t^{under}=\max\{0,(p_t-p_{rt,t})\Delta t\}
\]

#### 因果逻辑说明
- **来源建议编号**：建议[2]
- **为什么这样改**：原模型把不可靠的 \(\hat p_t^{RT}\) 强制当作实时交付值，导致 \(\Pi^{RT}\)、\(\Pi^{comp}\)、\(C^{gen}\) 同步失真
- **改了什么**：取消硬绑定，改为“日前计划 + 有界实时再调度”
- **预期效果**：把预测误差从“硬注入收益链条”改为“允许修正的运行偏差”，提高实时收益和补偿估值的一致性

---

## 2.8 调频市场约束

原有调频容量与参与逻辑**保持不变**：

**(C18)**  
\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\qquad \forall s
\]

**(C19)**  
\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\qquad \forall t
\]

\[
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\qquad \forall t
\]

**(C20)**  
\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline P^{rated}x_s,\qquad \forall s
\]

**(C21)**  
\[
x_s\le u_t,\qquad \forall t\in\mathcal T_s,\ \forall s
\]

说明：  
建议报告未要求修改调频容量申报规则，因此该部分**保持不变**。

---

## 2.9 出力平滑辅助约束【建议[5]】

为构造 \(\sum_t |p_t-p_{t-1}|\) 惩罚项，新增：

**(C23-1)**  
\[
d_t^p\ge p_t-p_{t-1},\qquad t=2,\dots,24
\]

**(C23-2)**  
\[
d_t^p\ge p_{t-1}-p_t,\qquad t=2,\dots,24
\]

**(C23-3)**  
\[
d_t^p\ge 0,\qquad t=2,\dots,24
\]

#### 因果逻辑说明
- **来源建议编号**：建议[5]
- **为什么这样改**：目标函数中需要加入稳健平滑惩罚，以削弱失效套利信号驱动的出力剧烈翻转
- **改了什么**：新增线性化辅助变量 \(d_t^p\)
- **预期效果**：平滑相邻时段出力轨迹，降低跨时段跳变和活跃集剧烈切换

---

## 2.10 变量域

在原变量域基础上，新增变量取值范围：

**(C22\(^\star\))**

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\]

\[
p_t,\ p_t^m,\ p_{rt,t},\ r_s^{up},\ r_s^{dn},\ e_t^+,\ e_t^-,\ Q_t^{over},\ Q_t^{under},\ d_t^p \ge 0
\]

---

# 3. 更新后的目标函数

---

## 3.1 总目标【建议[4]、建议[5]】

### 3.1.1 改动前

原目标函数为：

\[
\max \Pi
=
\Pi^{DA}+\Pi^{RT}+\Pi^{FR}+\Pi^{comp}
-C^{gen}-C^{start}-C^{NL,total}
\]

---

### 3.1.2 改动后

依据**建议[5]**，采用风险调整后的利润最大化目标，并加入出力平滑惩罚；依据**建议[4]**，实时相关收益与补偿采用经偏差修正和安全裕量处理后的实时价格口径。

改进后的总目标为：

\[
\boxed{
\max \ \Pi^{rob}
=
\beta_{DA}\Pi^{DA}
+\beta_{RT}\Pi^{RT}
+\Pi^{FR}
+\beta_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
-\lambda_p\sum_{t=2}^{24}d_t^p
}
\]

其中推荐取值：

\[
\beta_{DA}=0.6,\qquad \beta_{RT}=0.8,\qquad \beta_{comp}=0.5
\]

---

## 3.2 日前电能量收益 \(\Pi^{DA}\)

**保持原有收益定义不变**：

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat{\pi}_t^{DA}\,p_t\,\Delta t
\]

### 经济含义
- 表示日前市场按节点电价对日前中标电量的结算收入；
- 该项仍保留，是因为建议[5]并未要求删除日前收益项本身，而是要求**降低其在目标中的权重**，以抑制失效信号主导优化；
- 因此其在总目标中的贡献变为 \(\beta_{DA}\Pi^{DA}\)。

### 与原模型差异
- **收益定义保持不变**
- **仅目标权重变化**：由 1 调整为 \(\beta_{DA}=0.6\)【建议5】

---

## 3.3 实时偏差结算收益 \(\Pi^{RT}\)【建议[2]、建议[4]】

### 改动前
原模型写为：

\[
\Pi^{RT}=\sum_{t=1}^{24}\hat{\pi}_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]

该写法的问题是：  
一方面直接使用 \(\hat p_t^{RT}\) 作为实际实时出力；另一方面直接使用未经校正的 \(\hat{\pi}_t^{RT}\)。

---

### 改动后
由于已引入实时实际出力 \(p_{rt,t}\)，并考虑实时价格的偏差修正与方向性安全裕量，实时偏差结算改为：

\[
\Pi^{RT}
=
\sum_{t=1}^{24}
\left(
\pi_t^{RT,sell}\,Q_t^{over}
-
\pi_t^{RT,buy}\,Q_t^{under}
\right)
\]

其中：

\[
\pi_t^{RT,sell}=(1-\eta^{RT})(\hat \pi_t^{RT}-b^{RT})
\]

\[
\pi_t^{RT,buy}=(1+\eta^{RT})(\hat \pi_t^{RT}-b^{RT})
\]

且

\[
Q_t^{over}=\max\{0,(p_{rt,t}-p_t)\Delta t\},\qquad
Q_t^{under}=\max\{0,(p_t-p_{rt,t})\Delta t\}
\]

### 经济含义
- 若实时超发，则超发部分按保守卖出价 \(\pi_t^{RT,sell}\) 获得收益；
- 若实时欠发，则欠发部分按保守买入价 \(\pi_t^{RT,buy}\) 形成回购成本；
- 这样处理的目的是对实时价格预测中的**系统性正偏差**进行修正，并对收益高估与成本低估实施方向性防御。

### 与原模型差异
- 原来是：\(\hat \pi_t^{RT}\times(\hat p_t^{RT}-p_t)\)
- 现在是：\(\pi_t^{RT,sell}Q_t^{over}-\pi_t^{RT,buy}Q_t^{under}\)
- 变化来源：
  - **实际出力结构改造**【建议2】
  - **价格偏差修正 + 5%安全裕量**【建议4】
  - **该收益项在总目标中再乘以 \(\beta_{RT}=0.8\)**【建议5】

---

## 3.4 调频里程收益 \(\Pi^{FR}\)

**保持不变**：

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

### 经济含义
- 表示调频市场中标后因提供调节深度和性能服务而获得的辅助服务收入；
- 建议报告未要求调整其计算口径，因此其定义与权重均**保持不变**。

---

## 3.5 调频量价补偿 \(\Pi^{comp}\)【建议[2]、建议[4]、建议[5]】

### 改动前
原模型为：

\[
\Pi^{comp}=\sum_t (R_t^{comp,up}+R_t^{comp,dn})
\]

\[
R_t^{comp,up}
=
\hat Q_t^{over}
\left[
\min(c_{m^\ast(t)}^E,1.2P_{base})-\hat \pi_t^{RT}
\right]^+
\]

\[
R_t^{comp,dn}
=
\hat Q_t^{under}
\left[
\hat \pi_t^{RT}-\max(c_{m^\ast(t)}^E,0.85P_{base})
\right]^+
\]

问题在于：  
\(\hat Q_t^{over},\hat Q_t^{under}\) 由错误的 \(\hat p_t^{RT}\) 导出，且 \(\hat \pi_t^{RT}\) 存在系统正偏。

---

### 改动后
补偿项保持原有规则结构，但将实时价格替换为偏差修正和安全裕量后的口径，并将偏差电量替换为由 \(p_{rt,t}\) 导出的真实再调度偏差量。

定义：

\[
\Pi^{comp}=\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

其中上调补偿为：

\[
R_t^{comp,up}
=
Q_t^{over}
\left[
\min(c_{m^\ast(t)}^E,1.2P_{base})-\pi_t^{RT,buy}
\right]^+
\]

下调补偿为：

\[
R_t^{comp,dn}
=
Q_t^{under}
\left[
\pi_t^{RT,sell}-\max(c_{m^\ast(t)}^E,0.85P_{base})
\right]^+
\]

这里 \(m^\ast(t)\) 表示第 \(t\) 时段的边际报价段。

### 经济含义
- **上调补偿**：当机组因调频超发时，若其边际报价（受 1.2 倍基准价封顶）高于实时保守回购口径，则该价差代表额外成本压力，给予补偿；
- **下调补偿**：当机组因调频减发时，若实时保守卖出价高于下调补偿下限报价，则该价差代表放弃售电机会的机会成本，给予补偿。

### 与原模型差异
- 偏差电量由 \(\hat p_t^{RT}\) 驱动改为由 \(p_{rt,t}\) 驱动【建议2】
- 实时价格由 \(\hat \pi_t^{RT}\) 改为保守校正后的方向性价格口径【建议4】
- 补偿项在总目标中的权重由 1 调整为 \(\beta_{comp}=0.5\)【建议5】

---

## 3.6 发电燃料成本 \(C^{gen}\)【建议[2]】

### 改动前
原模型按日前出力 \(p_t^m\) 计燃料成本：

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t
\]

但在引入实时再调度后，若仍完全按日前出力计成本，则实时偏差引起的额外发电或减发无法在成本侧反映，与建议[2]指出的“收益项与成本项同时失真”不一致。

---

### 改动后
在不改变原分段报价成本框架的前提下，将总发电成本口径调整为对**实时实际发电量**计成本。为保持与原模型分段边际成本结构一致，记实时出力对应的分段成本函数为 \(C^{var}(p_{rt,t})\)，其定义沿用原来的分段边际成本曲线 \(\{MC_m\}\)。

则：

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
C^{var}(p_{rt,t})
\right)\Delta t
\]

其中 \(C^{var}(p)\) 为如下分段线性成本函数：

\[
C^{var}(p)=
MC_1\cdot \min\{p,P_{s(t)}^{min}\}
+
\sum_{m=1}^{M}MC_m \cdot y_{t,m}^{RT}
\]

并满足

\[
p_{rt,t}=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}y_{t,m}^{RT}
\]

\[
0\le y_{t,m}^{RT}\le W_m
\]

若在实施中不额外引入 \(y_{t,m}^{RT}\) 作为显式变量，则可等价理解为：  
**实时出力所对应的分段线性燃料成本**。

> 说明：建议[2]明确要求“同时改善 \(C^{gen}\) 与补偿口径的一致性”。因此这里将成本口径从纯日前计划量切换为实时实际量。该变化不引入新的策略含义，只是使成本核算与实时再调度结构一致。

### 经济含义
- 燃料成本应反映真实发电量而非仅反映日前计划量；
- 引入再调度后，机组可能超发或减发，成本必须与之同步变化，才能避免利润估值失真。

---

## 3.7 启动费用 \(C^{start}\)

**保持不变**：

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

---

## 3.8 空载费用 \(C^{NL,total}\)

**保持不变**：

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

---

## 3.9 出力平滑惩罚项【建议[5]】

新增：

\[
C^{smooth}=\lambda_p\sum_{t=2}^{24}d_t^p
\]

其中 \(d_t^p\) 满足前述绝对值线性化约束。

### 经济含义
- 该项不是实际市场结算成本，而是**稳健优化惩罚项**；
- 它用于抑制因错误套利信号而出现的相邻时段出力大幅跳变；
- 本质上是把“决策稳定性”纳入目标函数，属于风险控制成本。

---

# 4. 改进后的完整目标函数展开式

综合上述各项，可写为：

\[
\max \Pi^{rob}
=
\beta_{DA}\sum_{t=1}^{24}\hat{\pi}_t^{DA}p_t\Delta t
\]

\[
+\beta_{RT}\sum_{t=1}^{24}
\left(
\pi_t^{RT,sell}Q_t^{over}
-
\pi_t^{RT,buy}Q_t^{under}
\right)
\]

\[
+\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

\[
+\beta_{comp}\sum_{t=1}^{24}
\left\{
Q_t^{over}
\left[
\min(c_{m^\ast(t)}^E,1.2P_{base})-\pi_t^{RT,buy}
\right]^+
+
Q_t^{under}
\left[
\pi_t^{RT,sell}-\max(c_{m^\ast(t)}^E,0.85P_{base})
\right]^+
\right\}
\]

\[
-\sum_{t=1}^{24}C^{var}(p_{rt,t})\Delta t
-C^{SU}\sum_{t=1}^{24}v_t
-C^{NL}\sum_{t=1}^{24}u_t
-\lambda_p\sum_{t=2}^{24}d_t^p
\]

---

# 5. 与原模型的差异对比说明

以下逐条对应建议编号说明“改动前—改动后—保持不变”。

---

## 5.1 对应建议[1]：日前出清改为鲁棒/情景化判定

### 改动前
\[
\hat{\pi}_t^{DA}
\]
直接进入 C13 出清判定。

### 改动后
\[
\tilde{\pi}_t^{DA}
=
\hat{\pi}_t^{DA}-g^{DA}
\quad\text{或}\quad
Q_{20\%}(\pi_t^{DA})
\]
进入 C13 判定。

### 保持不变
- C13 的“大M二元判定结构”保持不变
- 报价段中标逻辑、边际段逻辑、段顺序逻辑均保持不变

### 改动效果
将“是否中标”从单点预测驱动改为保守价格场景驱动，降低 \(z,\delta,p\) 的离散翻转风险。

---

## 5.2 对应建议[2]：取消 \(p_{rt}\) 对 \(\hat p^{RT}\) 的硬绑定

### 改动前
在线时近似强制：

\[
p_{rt,t}=\hat p_t^{RT}
\]

### 改动后
\[
p_{rt,t}=p_t+e_t^+-e_t^-
\]
并满足
\[
0\le e_t^+\le \overline e^{up},\qquad
0\le e_t^-\le \overline e^{dn}
\]

同时
\[
Q_t^{over},Q_t^{under}
\]
由 \(p_{rt,t}\) 与 \(p_t\) 之差定义。

### 保持不变
- 实时出力仍需满足机组物理上下限
- 调频参与与容量预留约束保持不变

### 改动效果
把预测误差从“硬等式灌入模型”改为“可修正偏差”，改善实时收益、补偿、成本的一致性。

---

## 5.3 对应建议[3]：下降爬坡引入安全裕量

### 改动前
\[
p_{t-1}-p_t\le RD\,u_t+P_{s(t)}^{min}w_t
\]

### 改动后
\[
p_{t-1}-p_t\le RD^{eff}u_t+P_{s(t)}^{min}w_t
\]
其中
\[
RD^{eff}=(1-\alpha^{RD})RD
\]

### 保持不变
- 下降爬坡约束结构保持不变
- 上升爬坡约束保持不变

### 改动效果
对错误出力轨迹留出下坡缓冲，降低 C10 过早进入紧约束的概率。

---

## 5.4 对应建议[4]：实时价格偏差修正与 5% 安全裕量

### 改动前
直接使用：
\[
\hat \pi_t^{RT}
\]

### 改动后
先修正偏差：
\[
\tilde \pi_t^{RT}=\hat \pi_t^{RT}-b^{RT}
\]
再构造：
\[
\pi_t^{RT,sell}=0.95\tilde \pi_t^{RT},\qquad
\pi_t^{RT,buy}=1.05\tilde \pi_t^{RT}
\]

### 保持不变
- 实时收益和补偿项仍以实时价格为基础
- 补偿项的规则结构（上调/下调正部函数）保持不变

### 改动效果
降低实时收益和补偿价差的系统性高估。

---

## 5.5 对应建议[5]：重构目标函数并加入稳健惩罚项

### 改动前
\[
\max \Pi=\Pi^{DA}+\Pi^{RT}+\Pi^{FR}+\Pi^{comp}-C^{gen}-C^{start}-C^{NL,total}
\]

### 改动后
\[
\max \Pi^{rob}
=
\beta_{DA}\Pi^{DA}
+\beta_{RT}\Pi^{RT}
+\Pi^{FR}
+\beta_{comp}\Pi^{comp}
-C^{gen}-C^{start}-C^{NL,total}
-\lambda_p\sum_{t=2}^{24}d_t^p
\]

### 保持不变
- 目标函数仍以“利润最大化”为核心
- 收入项与成本项的类别未删除，只做权重和稳健性调整

### 改动效果
削弱已失效套利信号对最优解的支配，提升报价、出力、调频参与的稳定性。

---

## 5.6 对应建议[6]：报价曲线增加成本锚定与段间价差上限

### 改动前
仅有：
\[
0\le c_1^E\le \cdots \le c_M^E\le \overline c^E
\]

### 改动后
在保留单调性基础上新增：

\[
MC_m\le c_m^E\le MC_m+\overline \Delta^{markup}
\]

\[
0\le c_{m+1}^E-c_m^E\le \Delta_{max}^{step}
\]

### 保持不变
- 单调非降结构保持不变
- 报价段数、固定段宽机制保持不变

### 改动效果
为报价曲线加入成本锚和局部平滑，避免整条曲线被错误价格信号拖入非经济区间。

---

# 6. 改进后的完整模型汇总

为便于执行，现将模型汇总如下。

---

## 6.1 决策变量

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\]

\[
c_m^E,\ r_s^{up},r_s^{dn},\ p_t^m,\ p_t,\ p_{rt,t},\ e_t^+,\ e_t^-,\ Q_t^{over},\ Q_t^{under},\ d_t^p \ge 0
\]

---

## 6.2 目标函数

\[
\max \Pi^{rob}
=
\beta_{DA}\Pi^{DA}
+\beta_{RT}\Pi^{RT}
+\Pi^{FR}
+\beta_{comp}\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
-\lambda_p\sum_{t=2}^{24}d_t^p
\]

其中：

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat{\pi}_t^{DA}p_t\Delta t
\]

\[
\Pi^{RT}
=
\sum_{t=1}^{24}
\left(
\pi_t^{RT,sell}Q_t^{over}
-
\pi_t^{RT,buy}Q_t^{under}
\right)
\]

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

\[
\Pi^{comp}=\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]

\[
R_t^{comp,up}
=
Q_t^{over}
\left[
\min(c_{m^\ast(t)}^E,1.2P_{base})-\pi_t^{RT,buy}
\right]^+
\]

\[
R_t^{comp,dn}
=
Q_t^{under}
\left[
\pi_t^{RT,sell}-\max(c_{m^\ast(t)}^E,0.85P_{base})
\right]^+
\]

\[
C^{gen}=\sum_{t=1}^{24}C^{var}(p_{rt,t})\Delta t
\]

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

并有：

\[
\tilde \pi_t^{RT}=\hat \pi_t^{RT}-b^{RT}
\]

\[
\pi_t^{RT,sell}=(1-\eta^{RT})\tilde \pi_t^{RT},\qquad
\pi_t^{RT,buy}=(1+\eta^{RT})\tilde \pi_t^{RT}
\]

---

## 6.3 约束集合

### 启停与最小开停机
\[
v_t-w_t=u_t-u_{t-1},\quad \forall t
\]
\[
v_t+w_t\le 1,\quad \forall t
\]
\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau \ge UT\,v_t,\quad \forall t
\]
\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT\,w_t,\quad \forall t
\]
\[
u_0=1,\quad T^{on,init}\ge UT
\]

### 日前出力上下限
\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\quad \forall t
\]

### 爬坡
\[
p_t-p_{t-1}\le RU\,u_{t-1}+P_{s(t)}^{min}v_t,\quad \forall t
\]

\[
p_{t-1}-p_t\le RD^{eff}u_t+P_{s(t)}^{min}w_t,\quad \forall t
\]

\[
RD^{eff}=(1-\alpha^{RD})RD
\]

### 报价曲线
\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

\[
MC_m\le c_m^E\le MC_m+\overline \Delta^{markup},\quad \forall m
\]

\[
0\le c_{m+1}^E-c_m^E\le \Delta_{max}^{step},\quad \forall m=1,\dots,M-1
\]

\[
W_m>0,\quad \forall m
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\quad \forall s
\]

### 鲁棒日前出清判定
\[
\tilde{\pi}_t^{DA}-c_m^E\le M^{clear}z_{t,m},\quad \forall t,m
\]

\[
\tilde{\pi}_t^{DA}-c_m^E\ge \epsilon+(\epsilon-M^{clear})(1-z_{t,m}),\quad \forall t,m
\]

\[
\delta_{t,m}\le 1-z_{t,m},\quad \forall t,m
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\quad \forall t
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
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\quad \forall t,\ m=1,\dots,M-1
\]

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\]

### 实时再调度
\[
p_{rt,t}=p_t+e_t^+-e_t^-,\quad \forall t
\]

\[
0\le e_t^+\le \overline e^{up},\quad \forall t
\]

\[
0\le e_t^-\le \overline e^{dn},\quad \forall t
\]

\[
P_{s(t)}^{min}u_t\le p_{rt,t}\le P_{s(t)}^{max}u_t,\quad \forall t
\]

\[
Q_t^{over}\ge (p_{rt,t}-p_t)\Delta t,\quad \forall t
\]

\[
Q_t^{over}\ge 0,\quad \forall t
\]

\[
Q_t^{under}\ge (p_t-p_{rt,t})\Delta t,\quad \forall t
\]

\[
Q_t^{under}\ge 0,\quad \forall t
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
x_s\le u_t,\quad \forall t\in\mathcal T_s,\ \forall s
\]

### 平滑辅助约束
\[
d_t^p\ge p_t-p_{t-1},\quad t=2,\dots,24
\]

\[
d_t^p\ge p_{t-1}-p_t,\quad t=2,\dots,24
\]

\[
d_t^p\ge 0,\quad t=2,\dots,24
\]

---

如果你愿意，我下一步可以把以上内容进一步整理成一版**适合直接写入论文/报告的“模型章节正式稿”**，包括：
1. “原模型—改进模型”对照表，  
2. “每条建议对应的数学修改清单”，  
3. “目标函数各项经济含义”的精炼版学术表述。