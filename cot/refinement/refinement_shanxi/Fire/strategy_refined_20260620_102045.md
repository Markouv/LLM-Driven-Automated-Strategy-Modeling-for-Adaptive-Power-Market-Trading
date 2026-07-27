以下给出**严格依据建议[1]–[6]**形成的改进后完整优化模型。  
说明原则如下：

- **仅改动建议中明确要求修改的部分**；
- **未被建议触及的逻辑明确标注“保持不变”**；
- 每一处改动均标注来源建议编号；
- 保持原模型的输入形式仍为**单点预测输入**，但对部分预测值进行**偏差修正/保守化处理**，并通过鲁棒与软化机制降低跳变敏感性。

---

# 非供热燃煤机组现货+调频联合报价优化模型（改进后）

---

## 1. 符号定义

## 1.1 集合与下标

**保持不变**：

- 现货时段集合：\(\mathcal T=\{1,2,\dots,24\}\)
- 调频时段集合：\(\mathcal S=\{1,2,\dots,5\}\)
- 第 \(s\) 个调频时段对应的现货子集：\(\mathcal T_s\subseteq \mathcal T\)
- 报价分段集合：\(\mathcal M=\{1,2,\dots,M\}\)，其中 \(M=10\)

---

## 1.2 已知参数

### 1.2.1 原有物理参数、成本参数、初始状态

**保持不变**：

- \(\overline P^{rated}, P_s^{min}, P_s^{max}, W_m, UT, DT, RU, RD, \Delta t\)
- \(C^{SU}, C^{NL}, MC_m, P_{base}, \overline c^E\)
- \(u_0=1,\;T^{on,init}\ge UT\)

---

### 1.2.2 原始市场预测输入

**输入形式保持不变**，仍采用单点预测：

- \(\hat\pi_t^{DA}\)：日前节点电价预测值
- \(\hat\pi_t^{RT}\)：实时节点电价预测值
- \(\hat p_t^{RT}\)：预期实时出力预测值
- \(\hat f_s^{FR}\)：调频出清价格预测值
- \(\hat D_s^R\)：预期调节深度
- \(\hat K_s\)：预期性能折算系数

---

### 1.2.3 新增参数

#### （建议[1]）实时价格鲁棒保护参数

\[
\kappa^{RT}=78 \quad \text{元/MWh}
\]

定义实时价格保守边界：

\[
\tilde\pi_{t,up}^{RT}=\hat\pi_t^{RT}-\kappa^{RT}, \qquad
\tilde\pi_{t,dn}^{RT}=\hat\pi_t^{RT}+\kappa^{RT}
\]

经济含义：

- \(\tilde\pi_{t,up}^{RT}\)：用于计量“超发收益/下调补偿”的**保守低侧价格**
- \(\tilde\pi_{t,dn}^{RT}\)：用于计量“欠发成本/上调补偿扣减”的**保守高侧价格**

这样做是为了把实时价格从“精确套利输入”改为“保守收益边界输入”。

---

#### （建议[3]）日前价格偏差修正与实时出力安全折减参数

\[
b^{DA}=6.29 \quad \text{元/MWh}
\]

定义修正后的日前价格：

\[
\bar\pi_t^{DA}=\hat\pi_t^{DA}+b^{DA}
\]

同时引入实时出力保守化参数：

\[
\eta^{RT}=0.15,\qquad b^{p}=8.01\ \text{MW}
\]

定义保守实时出力基准值：

\[
\tilde p_t^{RT}=\max\Bigl\{0,\ \hat p_t^{RT}-\max\bigl(b^{p},\eta^{RT}\hat p_t^{RT}\bigr)\Bigr\}
\]

经济含义：

- \(\bar\pi_t^{DA}\) 用于修正日前价格系统性低估；
- \(\tilde p_t^{RT}\) 用于削弱实时出力预测正偏导致的系统性高估。

---

#### （建议[6]）日前出清安全带参数

\[
\kappa^{DA}=6.29 \quad \text{元/MWh},\qquad \epsilon^{DA}=5 \quad \text{元/MWh}
\]

定义用于出清判定的有效日前价格：

\[
\tilde\pi_t^{DA}=\bar\pi_t^{DA}-\kappa^{DA}
\]

由建议[3]与建议[6]联立可得：

\[
\tilde\pi_t^{DA}=(\hat\pi_t^{DA}+6.29)-6.29=\hat\pi_t^{DA}
\]

但这里**两步口径仍需保留**，因为：

- 建议[3]要求对 \(\pi^{DA}\) 做 MBE 修正；
- 建议[6]要求在出清判定中引入价格安全带。

因此在模型中区分：
- **收益结算口径**：\(\bar\pi_t^{DA}\)
- **出清判定口径**：\(\tilde\pi_t^{DA}\)

---

#### （建议[2]）软单调报价参数

\[
\Delta c^{min}=5 \quad \text{元/MWh}
\]

\[
\lambda^{mono}=300 \quad \text{元}/(\text{元/MWh})
\]

经济含义：

- \(\Delta c^{min}\)：相邻报价段期望保持的最小价差；
- \(\lambda^{mono}\)：若违反该最小价差，则在目标函数中承担惩罚。

---

#### （建议[4]）再调度能力与惩罚参数

\[
\overline\Delta=\max\{27.74,\ 0.15\overline P^{rated}\}\quad \text{MW}
\]

\[
\lambda^{redis}\ge 0
\]

经济含义：

- \(\overline\Delta\)：单时段允许的实时再调度上下调整上限；
- \(\lambda^{redis}\)：机组偏离保守实时基准值所付出的再调度惩罚成本。

建议报告未给出具体数值，仅明确要求引入该参数，因此这里保留为外生给定参数。

---

#### （建议[5]）补偿参考成本参数

定义稳定参考成本：

\[
c^{ref}=\sum_{m=1}^{M}\omega_m MC_m,
\qquad
\omega_m=\frac{W_m}{\sum_{k=1}^{M}W_k}
\]

进一步定义：

\[
c^{cap}=\min(c^{ref},\,1.2P_{base})
\]

\[
c^{floor}=\max(c^{ref},\,0.85P_{base})
\]

经济含义：

- \(c^{ref}\) 用固定分段宽度加权边际成本构造稳定参考成本；
- \(c^{cap}\) 是上调补偿可采用的价格封顶口径；
- \(c^{floor}\) 是下调补偿可采用的价格保底口径。

这替代原模型中逐时边际段报价映射所触发的复杂 binary/min/max 链。

---

## 1.3 决策变量

### 1.3.1 原有决策变量

**保持不变**：

- \(u_t, v_t, w_t\)：机组开停状态变量
- \(c_m^E\)：第 \(m\) 段电能量报价
- \(x_s\)：是否参与调频
- \(r_s^{up}, r_s^{dn}\)：调频预留容量

---

### 1.3.2 原有中间变量

保留：

- \(z_{t,m}\)：第 \(m\) 段是否完全中标
- \(\delta_{t,m}\)：第 \(m\) 段是否为边际段
- \(p_t^m\)：第 \(m\) 段中标出力
- \(p_t\)：日前出清总出力

---

### 1.3.3 新增变量

#### （建议[2]）软单调松弛变量

\[
s_m^{mono}\ge 0,\qquad m=1,\dots,M-1
\]

经济含义：当相邻报价段无法满足“至少 \(\Delta c^{min}\)”的分层要求时，用 \(s_m^{mono}\) 表示违反程度，并在目标函数中罚没。

---

#### （建议[4]）实时再调度变量

\[
p_t^{rt}\ge 0,\qquad
\Delta p_t^+\ge 0,\qquad
\Delta p_t^-\ge 0,\qquad \forall t
\]

其中：

\[
p_t^{rt}=\tilde p_t^{RT}+\Delta p_t^+-\Delta p_t^-
\]

经济含义：

- \(p_t^{rt}\)：优化模型内生确定的实时交付量；
- \(\Delta p_t^+\)：相对保守基准的上调再调度量；
- \(\Delta p_t^-\)：相对保守基准的下调再调度量。

---

#### （建议[1]、[4]）偏差电量变量

\[
Q_t^{over}\ge 0,\qquad Q_t^{under}\ge 0,\qquad \forall t
\]

定义为：

- \(Q_t^{over}\)：实时相对日前的超发电量
- \(Q_t^{under}\)：实时相对日前的欠发电量

---

#### （建议[5]）补偿价差变量

\[
spread_t^{up}\ge 0,\qquad spread_t^{dn}\ge 0,\qquad \forall t
\]

经济含义：

- \(spread_t^{up}\)：上调补偿有效价差
- \(spread_t^{dn}\)：下调补偿有效价差

---

## 2. 约束条件

---

## 2.1 机组启停逻辑

**保持不变**：

\[
v_t-w_t=u_t-u_{t-1},\qquad \forall t
\tag{C1}
\]

\[
v_t+w_t\le 1,\qquad \forall t
\tag{C2}
\]

---

## 2.2 最小开停机时间

**保持不变**：

\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau \ge UT\cdot v_t,\qquad \forall t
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

## 2.3 出力上下限

**保持不变**：

\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\qquad \forall t
\tag{C6}
\]

\[
P_s^{min}=0.30\overline P^{rated},\qquad \forall s
\tag{C7}
\]

\[
P_s^{max}=\overline P^{rated},\qquad \forall s
\tag{C8}
\]

---

## 2.4 爬坡约束

**保持不变**：

\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}v_t,\qquad \forall t
\tag{C9}
\]

\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}w_t,\qquad \forall t
\tag{C10}
\]

---

## 2.5 报价曲线约束

### 2.5.1 报价上下界

原约束 \(0\le c_1^E\le \cdots \le c_M^E\le \bar c^E\) 中，  
**上下界部分保持不变**，但“硬单调”部分按建议[2]修改。

\[
0\le c_m^E\le \overline c^E,\qquad \forall m
\tag{C11a}
\]

---

### 2.5.2 软单调 + 最小价差间隔（建议[2]）

将原“硬单调非降”：

\[
c_m^E\le c_{m+1}^E
\]

修改为：

\[
c_{m+1}^E \ge c_m^E+\Delta c^{min}-s_m^{mono},
\qquad \forall m=1,\dots,M-1
\tag{C11b}
\]

\[
s_m^{mono}\ge 0,\qquad \forall m=1,\dots,M-1
\tag{C11c}
\]

**改动原因**：  
建议[2]指出，原硬单调与硬出清阈值耦合后，会把局部错误收益信号沿全部报价段链式放大，导致报价整体抬升/压平和中标状态跳变。  
因此改为“软单调 + 最小价差间隔”，允许少量违反但需承担代价。

---

### 2.5.3 分段宽度约束

**保持不变**：

\[
W_m>0,\qquad \forall m
\tag{C12}
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\qquad \forall s
\tag{C12a}
\]

---

## 2.6 日前出清逻辑约束

### 2.6.1 完全中标判定（建议[6]修改）

原模型基于 \(\hat\pi_t^{DA}\) 且 \(\epsilon=0.01\) 的硬判定：

\[
\hat\pi_t^{DA}-c_m^E \le \overline c^E z_{t,m}
\]

\[
\hat\pi_t^{DA}-c_m^E \ge \epsilon + (\epsilon-\overline c^E)(1-z_{t,m})
\]

修改为使用**有效日前价格** \(\tilde\pi_t^{DA}\) 和更高安全阈值 \(\epsilon^{DA}=5\)：

\[
\tilde\pi_t^{DA}-c_m^E \le \overline c^E z_{t,m},
\qquad \forall t,m
\tag{C13a}
\]

\[
\tilde\pi_t^{DA}-c_m^E \ge \epsilon^{DA}+(\epsilon^{DA}-\overline c^E)(1-z_{t,m}),
\qquad \forall t,m
\tag{C13b}
\]

其中：

\[
\tilde\pi_t^{DA}=\bar\pi_t^{DA}-\kappa^{DA},\qquad
\bar\pi_t^{DA}=\hat\pi_t^{DA}+b^{DA}
\]

**改动来源**：建议[6]；同时参数修正口径与建议[3]一致。  
**改动作用**：把“擦边中标”改为“必须有足够价格优势才中标”，降低 \(z_{t,m}\) 翻转频率。

---

### 2.6.2 边际段判定

**保持不变**：

\[
\delta_{t,m}\le 1-z_{t,m},\qquad \forall t,m
\tag{C14a}
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\qquad \forall t
\tag{C14b}
\]

---

### 2.6.3 各段中标出力

**保持不变**：

\[
p_t^m \ge W_m(z_{t,m}+u_t-1),\qquad \forall t,m
\tag{C15a}
\]

\[
p_t^m \le W_m(z_{t,m}+\delta_{t,m}),\qquad \forall t,m
\tag{C15b}
\]

\[
p_t^m \le W_m u_t,\qquad \forall t,m
\tag{C15c}
\]

---

### 2.6.4 段连续性与总出力

**保持不变**：

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},\qquad \forall t,\ m=1,\dots,M-1
\tag{C16}
\]

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\qquad \forall t
\tag{C17}
\]

---

## 2.7 调频市场约束

### 2.7.1 调频容量预留约束

**保持不变**：

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\qquad \forall s
\tag{C18}
\]

\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\qquad \forall t
\tag{C19a}
\]

\[
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\qquad \forall t
\tag{C19b}
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline P^{rated}x_s,\qquad \forall s
\tag{C20}
\]

\[
x_s\le u_t,\qquad \forall t\in\mathcal T_s,\forall s
\tag{C21}
\]

---

## 2.8 实时交付与偏差建模

### 2.8.1 原“\(p_t^{rt}=\hat p_t^{RT}\)”硬等式绑定删除

原有做法是当 \(u_t=1\) 时强制：

\[
p_t^{rt}=\hat p_t^{RT}
\]

该逻辑根据建议[4]**改为区间交付 + 再调度变量**；  
同时依据建议[3]先将 \(\hat p_t^{RT}\) 修正为保守基准 \(\tilde p_t^{RT}\)。

---

### 2.8.2 实时交付平衡式（建议[4]）

\[
p_t^{rt}=\tilde p_t^{RT}+\Delta p_t^+-\Delta p_t^-,
\qquad \forall t
\tag{C22a}
\]

其中 \(\tilde p_t^{RT}\) 定义为：

\[
\tilde p_t^{RT}=\max\Bigl\{0,\ \hat p_t^{RT}-\max\bigl(b^{p},\eta^{RT}\hat p_t^{RT}\bigr)\Bigr\}
\]

---

### 2.8.3 再调度能力上界（建议[4]）

\[
0\le \Delta p_t^+ \le \overline\Delta\,u_t,\qquad \forall t
\tag{C22b}
\]

\[
0\le \Delta p_t^- \le \overline\Delta\,u_t,\qquad \forall t
\tag{C22c}
\]

这保证停机时不能再调度，开机时再调度幅度有限。

---

### 2.8.4 实时交付出力边界

为保证实时交付量物理可行，加入：

\[
P_{s(t)}^{min}u_t \le p_t^{rt}\le P_{s(t)}^{max}u_t,\qquad \forall t
\tag{C22d}
\]

该约束是建议[4]“区间交付”成为完整可执行逻辑所必需的物理边界补充，未改变原有机组物理结构，只是把原先对预测值的等式绑定改为对实际交付的可行域约束。

---

### 2.8.5 偏差电量定义（建议[1]、[4]）

定义超发/欠发电量：

\[
Q_t^{over}\ge p_t^{rt}-p_t,\qquad \forall t
\tag{C22e}
\]

\[
Q_t^{under}\ge p_t-p_t^{rt},\qquad \forall t
\tag{C22f}
\]

\[
Q_t^{over}\ge 0,\quad Q_t^{under}\ge 0,\qquad \forall t
\tag{C22g}
\]

并采用平衡关系：

\[
p_t^{rt}-p_t=Q_t^{over}-Q_t^{under},\qquad \forall t
\tag{C22h}
\]

这样 \(Q_t^{over},Q_t^{under}\) 就是偏差电量的正负部分分解。

---

## 2.9 调频补偿价差约束

### 2.9.1 原多层边际报价映射链删除

根据建议[5]，原模型中的以下逻辑不再保留：

- 逐时 \(c_{marg}(t)\) 的边际段报价识别；
- \(\phi_{t,m}\) 价格映射；
- \(c_t^{cap}= \min(c_{marg}(t),1.2P_{base})\)
- \(c_t^{floor}= \max(c_{marg}(t),0.85P_{base})\)
- 与之对应的多层 binary 开关变量 \(y_{up},y_{dn},w_{comp,*}\) 等

改为由**稳定参考成本** \(c^{ref}\) 驱动。

---

### 2.9.2 上调补偿价差（建议[1]、[5]）

\[
spread_t^{up}\ge c^{cap}-\tilde\pi_{t,dn}^{RT},\qquad \forall t
\tag{C23a}
\]

\[
spread_t^{up}\ge 0,\qquad \forall t
\tag{C23b}
\]

由于目标函数中最大化补偿收益，且 \(spread_t^{up}\) 仅以正向收益形式出现，最优解会自动取其为：
\[
spread_t^{up}=[c^{cap}-\tilde\pi_{t,dn}^{RT}]^+
\]

---

### 2.9.3 下调补偿价差（建议[1]、[5]）

\[
spread_t^{dn}\ge \tilde\pi_{t,up}^{RT}-c^{floor},\qquad \forall t
\tag{C23c}
\]

\[
spread_t^{dn}\ge 0,\qquad \forall t
\tag{C23d}
\]

同理，最优解下：

\[
spread_t^{dn}=[\tilde\pi_{t,up}^{RT}-c^{floor}]^+
\]

---

## 2.10 变量域

二元变量：

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\tag{C24a}
\]

连续非负变量：

\[
c_m^E,\ p_t^m,\ p_t,\ p_t^{rt},\ r_s^{up},r_s^{dn},\ s_m^{mono},\Delta p_t^+,\Delta p_t^-,Q_t^{over},Q_t^{under},spread_t^{up},spread_t^{dn}\ge 0
\tag{C24b}
\]

---

# 3. 目标函数

---

## 3.1 改进后的总目标

根据建议[1]、[2]、[4]、[5]，总目标改为：

\[
\boxed{
\max \ \Pi^{new}
=
\Pi^{DA,new}
+\Pi^{RT,rob}
+\Pi^{FR}
+\Pi^{comp,rob}
-C^{gen}
-C^{start}
-C^{NL,total}
-C^{mono}
-C^{redis}
}
\]

其中：

- \(\Pi^{DA,new}\)：基于修正后日前价格的电能量收益
- \(\Pi^{RT,rob}\)：保守鲁棒的实时偏差收益
- \(\Pi^{FR}\)：调频里程收益（保持原逻辑）
- \(\Pi^{comp,rob}\)：保守鲁棒且简化后的调频补偿收益
- \(C^{gen},C^{start},C^{NL,total}\)：原运行成本项，保持不变
- \(C^{mono}\)：软单调松弛惩罚
- \(C^{redis}\)：实时再调度惩罚

---

## 3.2 日前电能量收益（建议[3]）

原模型：

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat\pi_t^{DA}p_t\Delta t
\]

修改后：

\[
\Pi^{DA,new}=\sum_{t=1}^{24}\bar\pi_t^{DA}p_t\Delta t
\]

其中

\[
\bar\pi_t^{DA}=\hat\pi_t^{DA}+b^{DA},\qquad b^{DA}=6.29
\]

### 经济含义
依据建议[3]，\(\pi^{DA}\) 存在系统性低估（MBE=-6.29），若直接使用原预测，会使模型对日前出清收益判断偏保守。  
因此将其上修后用于收益评价，反映“更接近无偏”的日前收益估值。

---

## 3.3 实时偏差收益：保守鲁棒口径（建议[1]）

原模型：

\[
\Pi^{RT}=\sum_{t=1}^{24}\hat\pi_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]

该式将低可信度 \(\hat\pi_t^{RT}\) 作为精确套利价格，问题最大。  
改为采用超发、欠发分解并使用保守价格边界：

\[
\Pi^{RT,rob}
=
\sum_{t=1}^{24}
\left(
\tilde\pi_{t,up}^{RT}Q_t^{over}
-
\tilde\pi_{t,dn}^{RT}Q_t^{under}
\right)\Delta t
\]

其中：

\[
\tilde\pi_{t,up}^{RT}=\hat\pi_t^{RT}-\kappa^{RT},\qquad
\tilde\pi_{t,dn}^{RT}=\hat\pi_t^{RT}+\kappa^{RT}
\]

### 经济含义
- 若实时超发 \(Q_t^{over}>0\)，收益按更保守的低侧价格 \(\tilde\pi_{t,up}^{RT}\) 计入；
- 若实时欠发 \(Q_t^{under}>0\)，损失按更保守的高侧价格 \(\tilde\pi_{t,dn}^{RT}\) 扣除。

这样处理后，实时价格不再被视为精确套利依据，而是被视为一个对机组更谨慎的收益边界，从而直接抑制错误套利驱动。

---

## 3.4 调频里程收益

**保持不变**：

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

### 经济含义
参与调频的机组按预测调频价格、预期深度和性能系数获得辅助服务收入。  
建议报告未要求修改此项，因此保持原逻辑不变。

---

## 3.5 调频补偿收益：保守鲁棒 + 稳定参考成本口径（建议[1]、[5]）

原模型补偿收益：

\[
\Pi^{comp}=\sum_t\left(R_t^{comp,up}+R_t^{comp,dn}\right)
\]

其中依赖逐时边际段报价映射 \(c_{marg}(t)\) 与多层 min/max + binary 线性化。  
根据建议[5]，改为采用稳定参考成本 \(c^{ref}\)；根据建议[1]，价差中的实时价格改用鲁棒边界。

定义：

\[
c^{ref}=\sum_{m=1}^{M}\omega_m MC_m,\qquad
\omega_m=\frac{W_m}{\sum_{k=1}^M W_k}
\]

\[
c^{cap}=\min(c^{ref},1.2P_{base}),\qquad
c^{floor}=\max(c^{ref},0.85P_{base})
\]

上调补偿价差：

\[
spread_t^{up}=[c^{cap}-\tilde\pi_{t,dn}^{RT}]^+
\]

下调补偿价差：

\[
spread_t^{dn}=[\tilde\pi_{t,up}^{RT}-c^{floor}]^+
\]

则补偿收益写为：

\[
\Pi^{comp,rob}
=
\sum_{t=1}^{24}
\left(
Q_t^{over} \cdot spread_t^{up}
+
Q_t^{under}\cdot spread_t^{dn}
\right)\Delta t
\]

### 经济含义
- **上调补偿**：当机组因调频等原因超发，而保守高侧实时价格仍低于参考成本封顶口径 \(c^{cap}\) 时，市场应补偿该成本倒挂；
- **下调补偿**：当机组减发，而保守低侧实时价格仍高于参考成本保底口径 \(c^{floor}\) 时，市场补偿其放弃的机会收益。

与原模型相比，补偿不再随逐时边际报价段识别频繁跳变，而由一个稳定、可解释的参考成本驱动，更符合“投标优化而非精确结算复盘”的用途。

---

## 3.6 发电燃料成本

**保持不变**：

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t
\]

---

## 3.7 启动费用

**保持不变**：

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

---

## 3.8 空载费用

**保持不变**：

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

---

## 3.9 软单调惩罚项（建议[2]）

\[
C^{mono}=\lambda^{mono}\sum_{m=1}^{M-1}s_m^{mono}
\]

### 经济含义
该项不是物理成本，而是**策略稳定性惩罚**。  
若某两段报价没有拉开至少 \(\Delta c^{min}\) 的层差，模型可允许，但必须支付惩罚，从而减少“多个报价段一起塌缩或一起抬升”的跳变倾向。

---

## 3.10 再调度惩罚项（建议[4]）

\[
C^{redis}=\lambda^{redis}\sum_{t=1}^{24}(\Delta p_t^++\Delta p_t^-)
\]

### 经济含义
该项表示模型为修正实时预测误差而进行内生调整所付出的代价。  
它的作用不是禁止再调度，而是防止模型无代价地任意偏离保守实时基准值 \(\tilde p_t^{RT}\)。

---

## 3.11 目标函数完整展开

\[
\max \ \Pi^{new}
=
\underbrace{\sum_{t=1}^{24}\bar\pi_t^{DA}p_t\Delta t}_{\Pi^{DA,new}}
\]

\[
+\underbrace{\sum_{t=1}^{24}
\left(
\tilde\pi_{t,up}^{RT}Q_t^{over}
-
\tilde\pi_{t,dn}^{RT}Q_t^{under}
\right)\Delta t}_{\Pi^{RT,rob}}
\]

\[
+\underbrace{\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s}_{\Pi^{FR}}
\]

\[
+\underbrace{\sum_{t=1}^{24}
\left(
Q_t^{over}spread_t^{up}
+
Q_t^{under}spread_t^{dn}
\right)\Delta t}_{\Pi^{comp,rob}}
\]

\[
-\underbrace{\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t}_{C^{gen}}
\]

\[
-\underbrace{C^{SU}\sum_{t=1}^{24}v_t}_{C^{start}}
-\underbrace{C^{NL}\sum_{t=1}^{24}u_t}_{C^{NL,total}}
-\underbrace{\lambda^{mono}\sum_{m=1}^{M-1}s_m^{mono}}_{C^{mono}}
-\underbrace{\lambda^{redis}\sum_{t=1}^{24}(\Delta p_t^++\Delta p_t^-)}_{C^{redis}}
\]

---

# 4. 改进后模型的完整决策流程

为满足“完整可执行”的要求，改进后的联合投标逻辑按如下顺序执行：

### 步骤1：输入预处理
依据建议[3]与建议[1]，由原始点预测构造：
- \(\bar\pi_t^{DA}=\hat\pi_t^{DA}+6.29\)
- \(\tilde\pi_t^{DA}=\bar\pi_t^{DA}-6.29\)
- \(\tilde p_t^{RT}=\max\{0,\hat p_t^{RT}-\max(8.01,0.15\hat p_t^{RT})\}\)
- \(\tilde\pi_{t,up}^{RT}=\hat\pi_t^{RT}-78\)
- \(\tilde\pi_{t,dn}^{RT}=\hat\pi_t^{RT}+78\)

### 步骤2：形成报价曲线
依据建议[2]，优化 \(c_m^E\) 时不再要求绝对硬单调，而要求：
\[
c_{m+1}^E \ge c_m^E+5-s_m^{mono}
\]
并对 \(s_m^{mono}\) 进行惩罚。

### 步骤3：日前出清判定
依据建议[6]，用 \(\tilde\pi_t^{DA}\) 和 \(\epsilon^{DA}=5\) 判定各报价段是否完全中标，得到 \(z_{t,m},\delta_{t,m},p_t^m,p_t\)。

### 步骤4：调频参与决策
在原有调频容量预留、出力可行区间约束下，确定 \(x_s,r_s^{up},r_s^{dn}\)。  
**此部分物理约束保持不变。**

### 步骤5：实时交付决策
依据建议[4]，实时交付量不再被强制等于预测值，而是：
\[
p_t^{rt}=\tilde p_t^{RT}+\Delta p_t^+-\Delta p_t^-
\]
并受再调度上限与物理出力上限约束。

### 步骤6：偏差与补偿计算
- 偏差电量由 \(Q_t^{over},Q_t^{under}\) 表示；
- 实时偏差收益采用建议[1]的保守价格边界；
- 调频补偿采用建议[5]的稳定参考成本 \(c^{ref}\)，并结合建议[1]的保守实时价格边界计算。

### 步骤7：利润最大化
最终在所有时段、所有调频情景下，最大化改进后的全天净利润 \(\Pi^{new}\)。

---

# 5. 与原模型的差异对比说明

下面按建议编号逐条给出“改动前/改动后/原因/预期效果”。

---

## 建议[1]：实时偏差收益与调频补偿收益改为保守鲁棒收益口径

### 改动前
- 实时偏差收益直接使用 \(\hat\pi_t^{RT}\)：
  \[
  \Pi^{RT}=\sum_t \hat\pi_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
  \]
- 补偿收益价差直接使用 \(\hat\pi_t^{RT}\)

### 改动后
- 定义：
  \[
  \tilde\pi_{t,up}^{RT}=\hat\pi_t^{RT}-78,\quad
  \tilde\pi_{t,dn}^{RT}=\hat\pi_t^{RT}+78
  \]
- 实时偏差收益改为：
  \[
  \Pi^{RT,rob}=\sum_t
  \left(\tilde\pi_{t,up}^{RT}Q_t^{over}-\tilde\pi_{t,dn}^{RT}Q_t^{under}\right)\Delta t
  \]
- 补偿价差改为：
  \[
  spread_t^{up}=[c^{cap}-\tilde\pi_{t,dn}^{RT}]^+,\quad
  spread_t^{dn}=[\tilde\pi_{t,up}^{RT}-c^{floor}]^+
  \]

### 为什么这样改
因为建议报告指出 \(\pi^{RT}\) 预测失效，不能继续作为精确套利依据。

### 预期效果
降低 \(\Pi^{RT}\) 与 \(\Pi^{comp}\) 对实时价格误差的放大敏感性，减少利润跳变。

---

## 建议[2]：硬单调报价改为软单调 + 最小价差间隔

### 改动前
\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

### 改动后
\[
0\le c_m^E\le \overline c^E
\]
\[
c_{m+1}^E\ge c_m^E+\Delta c^{min}-s_m^{mono}
\]
\[
C^{mono}=\lambda^{mono}\sum_m s_m^{mono}
\]

### 为什么这样改
原硬单调会把局部错误收益信号沿报价段传导，造成整条报价曲线共振式跳变。

### 预期效果
降低 \(c_E\) 的联动抬升/压平程度，使报价曲线更稳定。

---

## 建议[3]：\(\pi^{DA}\) 做 MBE 修正，\(\hat p^{RT}\) 加 15% 安全裕量

### 改动前
直接使用：
\[
\hat\pi_t^{DA},\quad \hat p_t^{RT}
\]

### 改动后
\[
\bar\pi_t^{DA}=\hat\pi_t^{DA}+6.29
\]
\[
\tilde p_t^{RT}=\max\{0,\hat p_t^{RT}-\max(8.01,0.15\hat p_t^{RT})\}
\]

### 为什么这样改
这是对稳定系统偏差的A类修正，不改结构，只修正输入偏差和安全裕量。

### 预期效果
减少日前收益估计偏差，降低实时交付量被系统性高估的风险。

---

## 建议[4]：将 \(p_t^{rt}=\hat p_t^{RT}\) 改为“区间交付 + 再调度变量”

### 改动前
当开机时，实时出力被强制等于预测值。

### 改动后
\[
p_t^{rt}=\tilde p_t^{RT}+\Delta p_t^+-\Delta p_t^-
\]
\[
0\le \Delta p_t^+,\Delta p_t^-\le \overline\Delta u_t
\]
\[
C^{redis}=\lambda^{redis}\sum_t(\Delta p_t^++\Delta p_t^-)
\]

### 为什么这样改
把实时出力误差从不可控外生冲击，变成可缓冲的内生调整。

### 预期效果
降低 \(Q_t^{over},Q_t^{under}\) 的极端值，缓解实时偏差收益与补偿收益失真。

---

## 建议[5]：重构调频补偿函数，减少多层 min/max + binary 开关变量

### 改动前
补偿链基于逐时边际段报价 \(c_{marg}(t)\) 和多层 binary 变量。

### 改动后
\[
c^{ref}=\sum_m \omega_m MC_m,\quad \omega_m=\frac{W_m}{\sum_k W_k}
\]
\[
c^{cap}=\min(c^{ref},1.2P_{base}),\quad
c^{floor}=\max(c^{ref},0.85P_{base})
\]
\[
spread_t^{up}=[c^{cap}-\tilde\pi_{t,dn}^{RT}]^+
\]
\[
spread_t^{dn}=[\tilde\pi_{t,up}^{RT}-c^{floor}]^+
\]

### 为什么这样改
补偿项用于投标优化时，不必逐时精确拟合到边际报价段；稳定参考成本更能抑制活跃集雪崩切换。

### 预期效果
显著减少补偿链 binary/min/max 引发的跳变和求解不稳定。

---

## 建议[6]：提高日前出清硬判定阈值，增加价格安全带

### 改动前
\[
\hat\pi_t^{DA}-c_m^E \ge 0.01 + (0.01-\overline c^E)(1-z_{t,m})
\]

### 改动后
\[
\tilde\pi_t^{DA}-c_m^E \ge \epsilon^{DA}+(\epsilon^{DA}-\overline c^E)(1-z_{t,m})
\]
其中
\[
\epsilon^{DA}=5,\qquad \tilde\pi_t^{DA}=\bar\pi_t^{DA}-6.29
\]

### 为什么这样改
减少“擦线中标”造成的 \(z_{t,m}\)、\(p_t^m\)、\(p_t\) 离散切换。

### 预期效果
提高日前中标判定稳定性，减少出清状态跳变。

---

# 6. 未改动部分说明

以下逻辑**保持不变**，因为改进建议未要求修改：

1. 机组启停逻辑 \(C1\)–\(C5\)
2. 机组出力上下限 \(C6\)–\(C8\)
3. 爬坡约束 \(C9\)–\(C10\)
4. 固定分段宽度 \(W_m\) 及其总量覆盖约束 \(C12\)–\(C12a\)
5. 段中标出力计算 \(C14\)–\(C17\) 的基本结构
6. 调频参与约束 \(C18\)–\(C21\)
7. 发电燃料成本、启动成本、空载成本的定义方式

---

如果你需要，我下一步可以把上述内容进一步整理成一版**“论文/报告可直接粘贴的标准数学模型排版稿”**，即按“模型假设—目标函数—约束—变量域—经济解释”格式精炼成正式文稿。