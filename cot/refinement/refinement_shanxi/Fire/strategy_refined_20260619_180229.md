以下给出**严格依据建议[1]–[5]**修订后的完整优化模型。  
说明原则如下：

- **仅改动建议要求改动的部分**；
- **未被建议涉及的逻辑明确标注“保持不变”**；
- 每一处改动均标注对应的**建议编号**；
- 保持原模型以**预测值作为输入**的基本框架不变，只对其**使用方式**做稳健化改造。

---

# 非供热燃煤机组现货 + 调频联合报价优化模型（改进版）

---

## 0. 改进总览

相对原模型，改进仅涉及以下五部分：

1. **[建议1]** 将日前出清判定由“单点硬切换”改为“带价格安全带的鲁棒判定”；
2. **[建议2]** 将报价曲线由“直接报价 + 链式单调约束”改为“基准价 + 非负增量”的参数化，并增加局部平滑限制；
3. **[建议3]** 对实时价格预测先做 **MBE 修正**，再施加 **5% 安全裕量**，并以修正后的实时价格进入目标函数与补偿计算；
4. **[建议4]** 将原 `epsilon=0.01` 的单一数值容差拆分为与误差尺度匹配的 **经济判定容差**：\(\epsilon^{DA}\)、\(\epsilon^{RT}\)；
5. **[建议5]** 将调频补偿项由单点预测下的硬切换收益，改为多场景下的**期望补偿收益 - 风险惩罚**。

其余未涉及的机组启停、最小开停机、爬坡、调频容量预留等约束，**保持不变**。

---

# 1. 符号定义

---

## 1.1 集合与下标

在原集合基础上，新增实时补偿场景集合。其余集合**保持不变**。

| 符号 | 类型 | 含义 |
|------|------|------|
| \(\mathcal{T}=\{1,2,\ldots,24\}\) | 集合 | 现货市场时段集合 |
| \(\mathcal{S}=\{1,2,3,4,5\}\) | 集合 | 调频交易时段集合 |
| \(\mathcal{T}_s \subset \mathcal{T}\) | 集合 | 第 \(s\) 个调频时段对应的现货时段集合 |
| \(\mathcal{M}=\{1,2,\ldots,M\}\) | 集合 | 报价分段集合，\(M=10\) |
| \(\Omega=\{1,2,\ldots,N_\omega\}\) | 集合 | **[建议5]** 实时补偿收益评估场景集合，推荐 \(N_\omega=5\sim10\) |
| \(t,s,m,\omega\) | 下标 | 分别对应时段、调频段、报价段、场景索引 |

---

## 1.2 已知参数

### 1.2.1 原参数

原模型中机组物理参数、成本参数、调频预测参数、初始状态参数，**保持不变**。

### 1.2.2 调整后的实时价格输入参数  **[建议3]**

| 符号 | 单位 | 含义 |
|------|------|------|
| \(\hat{\pi}_t^{RT}\) | 元/MWh | 原始实时节点电价预测值 |
| \(b^{RT}\) | 元/MWh | 实时价格预测的 MBE 修正值，推荐 \(b^{RT}=4.09\) |
| \(\rho^{RT}\) | — | 实时价格安全裕量比例，推荐 \(\rho^{RT}=0.05\) |
| \(\tilde{\pi}_t^{RT}\) | 元/MWh | 经 MBE 修正后的实时价格 |
| \(\bar{\pi}_t^{RT}\) | 元/MWh | 经 MBE 修正和安全裕量处理后的保守实时价格 |

定义为：

\[
\tilde{\pi}_t^{RT}=\hat{\pi}_t^{RT}-b^{RT},\qquad \forall t
\]

进一步按建议[3]的“正价95%、负价105%”保守化处理：

\[
\bar{\pi}_t^{RT}=
\begin{cases}
(1-\rho^{RT})\tilde{\pi}_t^{RT}, & \tilde{\pi}_t^{RT}\ge 0\\[4pt]
(1+\rho^{RT})\tilde{\pi}_t^{RT}, & \tilde{\pi}_t^{RT}< 0
\end{cases}
\qquad \forall t
\]

> 经济含义：  
> 先剔除系统性正偏差，再将实时价格向不利方向保守收缩，避免高估实时偏差收益和调频补偿收益。

---

### 1.2.3 日前出清安全带与经济判定容差  **[建议1][建议4]**

| 符号 | 单位 | 含义 |
|------|------|------|
| \(\Delta^{DA}\) | 元/MWh | 日前出清安全带宽度，推荐 \(20\sim25\)，基准值 \(22\) |
| \(\epsilon^{DA}\) | 元/MWh | 日前出清辅助经济容差，推荐 \(4.3\) |
| \(\epsilon^{RT}\) | 元/MWh | 实时补偿符号切换辅助经济容差，推荐 \(1.8\) |

其中推荐值来自建议[4]：

\[
\epsilon^{DA}=0.1\times MAE_{\pi^{DA}}\approx 4.3
\]

\[
\epsilon^{RT}=0.2\times MAE_{\pi^{RT}}\approx 1.8
\]

> 说明：原 \(\epsilon=0.01\) 若仅用于数值稳定，可保留为极小的数值容差 \(\epsilon^{num}\)，但**不再承担经济阈值作用**。这是建议[4]要求。

---

### 1.2.4 报价曲线增量参数  **[建议2]**

| 符号 | 单位 | 含义 |
|------|------|------|
| \(c_0^E\) | 元/MWh | 报价曲线基准价 |
| \(\Delta c_m\) | 元/MWh | 第 \(m\) 段相对前一段的非负增量参数上界 |
| \(\overline{\Delta c}\) | 元/MWh | 单段增量上界，推荐 \(20\sim35\) |
| \(\overline{\Delta\Delta c}\) | 元/MWh | 相邻段增量变化上界，推荐 \(10\sim15\) |

---

### 1.2.5 实时补偿场景参数  **[建议5]**

| 符号 | 单位 | 含义 |
|------|------|------|
| \(q_\omega\) | — | 场景 \(\omega\) 的概率，\(\sum_{\omega\in\Omega}q_\omega=1\) |
| \(\pi_{t,\omega}^{RT}\) | 元/MWh | 场景 \(\omega\) 下时段 \(t\) 的实时价格 |
| \(p_{t,\omega}^{RT}\) | MW | 场景 \(\omega\) 下时段 \(t\) 的实时出力 |
| \(\alpha\) | — | 尾部风险置信水平，推荐 \(\alpha=90\%\) |
| \(\lambda^{comp}\) | — | 补偿收益风险惩罚系数，推荐 \(0.1\sim0.3\) |

> 说明：  
> 依建议[5]，补偿收益不再仅用单一 \((\hat{\pi}_t^{RT},\hat{p}_t^{RT})\) 点预测评估，而改为场景集 \(\{(\pi_{t,\omega}^{RT},p_{t,\omega}^{RT})\}_{\omega\in\Omega}\) 评估。

---

## 1.3 决策变量

### 1.3.1 原决策变量中保持不变者

以下变量**保持不变**：

- \(u_t,v_t,w_t\)：机组启停变量；
- \(x_s,r_s^{up},r_s^{dn}\)：调频参与与容量预留变量；
- \(z_{t,m},\delta_{t,m},p_t^m,p_t\)：出清及出力变量。

### 1.3.2 调整后的报价变量  **[建议2]**

原变量 \(c_m^E\) 仍保留为报价结果变量，但其表达方式改变。

新增变量：

| 符号 | 类型 | 单位 | 含义 |
|------|------|------|------|
| \(c_{base}^E\) | 连续 | 元/MWh | 报价曲线基准价 |
| \(\eta_m\) | 连续 | 元/MWh | 第 \(m\) 段增量，\(\eta_m\ge 0\) |
| \(g_m\) | 连续 | 元/MWh | 相邻增量变化辅助量 |

并令报价曲线由下式生成：

\[
c_1^E=c_{base}^E
\]

\[
c_m^E=c_{base}^E+\sum_{k=2}^{m}\eta_k,\qquad m=2,\ldots,M
\]

> 含义：  
> 通过“基准价 + 累积非负增量”自动保证报价单调非降，而非再使用原 C11 链式约束。

---

### 1.3.3 场景化补偿辅助变量  **[建议5]**

| 符号 | 类型 | 单位 | 含义 |
|------|------|------|------|
| \(Q_{t,\omega}^{over}\) | 连续 | MWh | 场景 \(\omega\) 下超发电量 |
| \(Q_{t,\omega}^{under}\) | 连续 | MWh | 场景 \(\omega\) 下欠发电量 |
| \(R_{t,\omega}^{comp,up}\) | 连续 | 元 | 场景 \(\omega\) 下上调补偿收益 |
| \(R_{t,\omega}^{comp,dn}\) | 连续 | 元 | 场景 \(\omega\) 下下调补偿收益 |
| \(L_\omega^{comp}\) | 连续 | 元 | 场景 \(\omega\) 下补偿收益损失度量 |
| \(\zeta^{comp}\) | 连续 | 元 | CVaR 基准变量 |
| \(\xi_\omega^{comp}\) | 连续 | 元 | CVaR 超额损失变量 |

此外，为适配原补偿规则中的边际报价，定义边际报价近似变量：

| 符号 | 类型 | 单位 | 含义 |
|------|------|------|------|
| \(c_t^{mar}\) | 连续 | 元/MWh | 时段 \(t\) 的边际报价近似值 |

其定义方式保持与原“边际段报价参与补偿”逻辑一致：  
由中标边际段 \(\delta_{t,m}\) 决定，且在无边际段时取最后中标段或保守近似。为保持最小改动，可写为：

\[
c_t^{mar}=\sum_{m=1}^M c_m^E \delta_{t,m} + c_1^E\left(1-\sum_{m=1}^M \delta_{t,m}\right)
\]

> 注：这里不引入建议之外的新结算逻辑，仅保留“补偿以边际报价参与计算”的原意。

---

# 2. 目标函数

---

## 2.1 改进后的总目标函数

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
}
\]

其中：

- \(\Pi^{DA}\)：**保持原有经济含义**，但受改进后的出清逻辑影响；
- \(\Pi^{RT,rob}\)：使用修正后的保守实时价格 \(\bar{\pi}_t^{RT}\)；
- \(\Pi^{comp,rob}\)：由单点补偿改为**场景期望补偿收益减风险惩罚**；
- 其余成本项**保持不变**。

---

## 2.2 日前电能量收益 \(\Pi^{DA}\)

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat{\pi}_t^{DA}\,p_t\,\Delta t
\]

### 经济含义
**保持不变。**

即：按日前节点电价结算日前出清电量。  
但由于 **[建议1]** 改变了 \(z_{t,m}\) 的判定方式，\(p_t\) 将不再在边际报价附近发生过于剧烈的整段跳变，因此该项收益评估更稳健。

---

## 2.3 实时偏差结算收益 \(\Pi^{RT,rob}\)  **[建议3]**

原模型：

\[
\Pi^{RT}=\sum_t \hat{\pi}_t^{RT}(\hat{p}_t^{RT}-p_t)\Delta t
\]

改为：

\[
\Pi^{RT,rob}=\sum_{t=1}^{24}\bar{\pi}_t^{RT}\,(\hat{p}_t^{RT}-p_t)\,\Delta t
\]

其中：

\[
\bar{\pi}_t^{RT}=
\begin{cases}
(1-\rho^{RT})(\hat{\pi}_t^{RT}-b^{RT}), & \hat{\pi}_t^{RT}-b^{RT}\ge 0\\[4pt]
(1+\rho^{RT})(\hat{\pi}_t^{RT}-b^{RT}), & \hat{\pi}_t^{RT}-b^{RT}<0
\end{cases}
\]

### 经济含义
- **MBE 修正部分** \((\hat{\pi}_t^{RT}-b^{RT})\)：用于消除历史统计上实时价格预测的系统性正偏；
- **5% 安全裕量部分**：将修正后的实时价格向对机组更不利的方向调整，避免高估偏差电量结算收益；
- 因此该项不再是“乐观的单点收益”，而是“经偏差修正后的保守偏差结算收益”。

### 预期效果
降低模型对实时高价的系统性乐观判断，抑制因 \(\pi^{RT}\) 正偏而导致的过度压低日前出清或过度依赖补偿收益的倾向。

---

## 2.4 调频里程收益 \(\Pi^{FR}\)

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\,\hat{f}_s^{FR}\,\hat{D}_s^R\,\hat{K}_s
\]

### 经济含义
**保持不变。**

---

## 2.5 调频补偿收益 \(\Pi^{comp,rob}\)  **[建议5]**

### 2.5.1 原模型
原模型采用单点预测：

\[
\Pi^{comp}=\sum_t \left(R_t^{comp,up}+R_t^{comp,dn}\right)
\]

且各 \(R_t^{comp,\cdot}\) 由  
\(\min/\max\) + 正部函数 + 偏差方向判定 的多层硬切换决定。

### 2.5.2 改进后：场景期望收益 + 风险惩罚

定义场景 \(\omega\) 下的补偿收益：

\[
R_\omega^{comp}=\sum_{t=1}^{24}\left(R_{t,\omega}^{comp,up}+R_{t,\omega}^{comp,dn}\right)
\]

则鲁棒补偿收益为：

\[
\Pi^{comp,rob}
=
\sum_{\omega\in\Omega} q_\omega R_\omega^{comp}
-\lambda^{comp}\cdot \mathrm{CVaR}_{\alpha}\big(L_\omega^{comp}\big)
\]

其中补偿收益损失定义为：

\[
L_\omega^{comp}=-R_\omega^{comp}
\]

采用标准 CVaR 线性表达：

\[
\mathrm{CVaR}_{\alpha}(L_\omega^{comp})
=
\zeta^{comp}
+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}q_\omega \xi_\omega^{comp}
\]

\[
\xi_\omega^{comp}\ge L_\omega^{comp}-\zeta^{comp},\qquad \xi_\omega^{comp}\ge 0,\quad \forall \omega
\]

故可写成：

\[
\Pi^{comp,rob}
=
\sum_{\omega\in\Omega} q_\omega R_\omega^{comp}
-\lambda^{comp}\left(
\zeta^{comp}
+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}q_\omega \xi_\omega^{comp}
\right)
\]

### 经济含义
该项由两部分组成：

1. **期望补偿收益**  
   \[
   \sum_{\omega} q_\omega R_\omega^{comp}
   \]
   表示在多个实时价格/实时出力场景下，调频补偿的平均可获得收益。

2. **尾部风险惩罚**  
   \[
   \lambda^{comp}\cdot \mathrm{CVaR}_{\alpha}(L_\omega^{comp})
   \]
   表示对补偿收益“厚尾下行风险”的惩罚。  
   当少数场景中补偿收益显著偏低甚至恶化时，模型会主动降低对这类不稳定补偿收益的依赖。

### 与建议[5]的因果对应
- 为什么这样改：原补偿模型对 \(\pi^{RT}\) 和 \(p^{RT}\) 误差的方向切换极敏感；
- 改了什么：从单点精确切换改为多场景平均评估，并对尾部损失惩罚；
- 预期效果：补偿收益响应由“硬开关”转为“分布平均”，减少利润大起大落。

---

## 2.6 发电燃料成本 \(C^{gen}\)

\[
C^{gen}=
\sum_{t=1}^{24}
\left(
MC_1 P_{s(t)}^{min}u_t+\sum_{m=1}^M MC_m p_t^m
\right)\Delta t
\]

### 经济含义
**保持不变。**

---

## 2.7 启动费用 \(C^{start}\)

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

### 经济含义
**保持不变。**

---

## 2.8 空载费用 \(C^{NL,total}\)

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

### 经济含义
**保持不变。**

---

# 3. 约束条件

---

## 3.1 机组启停逻辑

原约束 **(C1)–(C5) 保持不变**：

\[
v_t-w_t=u_t-u_{t-1},\quad \forall t
\]

\[
v_t+w_t\le 1,\quad \forall t
\]

\[
\sum_{\tau=t}^{\min(t+UT-1,24)}u_\tau\ge UT\cdot v_t,\quad \forall t
\]

\[
\sum_{\tau=t}^{\min(t+DT-1,24)}(1-u_\tau)\ge DT\cdot w_t,\quad \forall t
\]

\[
u_0=1,\qquad T^{on,init}\ge UT
\]

---

## 3.2 出力上下限

原约束 **(C6)–(C8) 保持不变**：

\[
P_{s(t)}^{min}u_t\le p_t\le P_{s(t)}^{max}u_t,\quad \forall t
\]

\[
P_s^{min}=0.30\overline{P}^{rated},\quad \forall s
\]

\[
P_s^{max}=\overline{P}^{rated},\quad \forall s
\]

---

## 3.3 爬坡约束

原约束 **(C9)–(C10) 保持不变**：

\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}v_t,\quad \forall t
\]

\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}w_t,\quad \forall t
\]

---

## 3.4 报价曲线约束（重构）  **[建议2]**

### 3.4.1 原逻辑
原模型采用：

\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline{c}^E
\]

即原 **(C11)** 链式单调约束。

### 3.4.2 改进后逻辑

#### (C11-new-1) 报价生成式
\[
c_1^E=c_{base}^E
\]

\[
c_m^E=c_{base}^E+\sum_{k=2}^{m}\eta_k,\qquad m=2,\ldots,M
\]

#### (C11-new-2) 基准价与增量非负性
\[
0\le c_{base}^E\le \overline{c}^E
\]

\[
0\le \eta_m\le \overline{\Delta c},\qquad m=2,\ldots,M
\]

#### (C11-new-3) 自动保证单调非降
由 \(\eta_m\ge 0\) 可得：

\[
c_m^E\le c_{m+1}^E,\qquad \forall m=1,\ldots,M-1
\]

因此**不再需要原链式 C11 作为主约束**。

#### (C11-new-4) 相邻增量平滑约束
为抑制局部误差沿整条报价曲线传播，引入：

\[
-\overline{\Delta\Delta c}\le \eta_{m+1}-\eta_m\le \overline{\Delta\Delta c},
\qquad m=2,\ldots,M-1
\]

并保持总报价上界：

\[
c_M^E\le \overline{c}^E
\]

### 经济含义
- \(c_{base}^E\)：整条报价曲线的基础定价水平；
- \(\eta_m\)：每往高一段所增加的报价幅度；
- \(\overline{\Delta c}\)：限制单段突升过大；
- \(\overline{\Delta\Delta c}\)：限制相邻段“增量变化”过于剧烈。

### 与建议[2]的对应说明
- **为什么这样改**：切断原链式单调约束“一处紧约束带动全曲线漂移”的传播机制；
- **改了什么**：将“直接价位比较约束”改成“增量参数化 + 局部平滑”；
- **预期效果**：局部预测误差主要由局部增量吸收，不再导致整条报价曲线同步异常抬升或压低。

---

## 3.5 固定报量段宽约束

原约束 **(C12)、(C12a) 保持不变**：

\[
W_m>0,\quad \forall m
\]

\[
\sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\quad \forall s
\]

---

## 3.6 日前出清逻辑约束（鲁棒安全带版）  **[建议1][建议4]**

这是本次改造的核心之一。

### 3.6.1 原逻辑
原 **(C13)** 为：

\[
\hat{\pi}_t^{DA}-c_m^E\le \overline{c}^E z_{t,m}
\]

\[
\hat{\pi}_t^{DA}-c_m^E\ge \epsilon+(\epsilon-\overline{c}^E)(1-z_{t,m})
\]

其本质是“零宽度边界的硬切换”。

### 3.6.2 改进后的鲁棒安全带逻辑

定义价差：

\[
d_{t,m}^{DA}=\hat{\pi}_t^{DA}-c_m^E
\]

按建议[1]，引入安全带 \(\Delta^{DA}\)，将状态分成：

- **确定中标区**：\(d_{t,m}^{DA}\ge \Delta^{DA}\)
- **确定不中标区**：\(d_{t,m}^{DA}\le -\Delta^{DA}\)
- **不确定区**：\(-\Delta^{DA}<d_{t,m}^{DA}<\Delta^{DA}\)

依建议“对临界区不做硬切换，改为保守处理或软惩罚处理”，在本模型中采用**保守处理**：  
仅当价差显著高于报价时才允许“完全中标”，否则不判定为完全中标。

因此将原完全中标变量 \(z_{t,m}\) 改为“**稳健完全中标指示**”，满足：

#### (C13-new-1) 若完全中标，则必须穿越正安全带
\[
d_{t,m}^{DA}\ge \Delta^{DA}+\epsilon^{DA}-(\overline{c}^E+\Delta^{DA})(1-z_{t,m}),
\qquad \forall t,m
\]

即当 \(z_{t,m}=1\) 时，强制：

\[
\hat{\pi}_t^{DA}-c_m^E\ge \Delta^{DA}+\epsilon^{DA}
\]

#### (C13-new-2) 若显著低于报价，则不得完全中标
\[
d_{t,m}^{DA}\le \Delta^{DA}+(\overline{c}^E+\Delta^{DA})z_{t,m},
\qquad \forall t,m
\]

并辅以保守下侧排除：

\[
d_{t,m}^{DA}\le -\Delta^{DA}-\epsilon^{DA}+(\overline{c}^E+\Delta^{DA})z_{t,m},
\qquad \forall t,m
\]

等价表达的经济含义是：

\[
\hat{\pi}_t^{DA}-c_m^E\le -\Delta^{DA}-\epsilon^{DA}\Rightarrow z_{t,m}=0
\]

### 3.6.3 不确定区处理
对于

\[
-\Delta^{DA}<\hat{\pi}_t^{DA}-c_m^E<\Delta^{DA}
\]

的临界区，模型**不强制整段完全中标**。  
因此该部分出力只允许通过边际段变量 \(\delta_{t,m}\) 进入，而不再像原模型那样因极小价差差异触发整段 \(z_{t,m}=1\)。

这正是建议[1]中“对临界区不做硬切换，改为保守处理”的具体化。

---

## 3.7 边际段判定与段出力约束

原 **(C14)–(C17)** 基本结构保留，但其经济解释随新 C13 调整。

### (C14) 边际段判定  
**保持不变**：

\[
\delta_{t,m}\le 1-z_{t,m},\quad \forall t,m
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\quad \forall t
\]

### (C15) 各段中标出力  
**保持不变**：

\[
p_t^m\ge W_m(z_{t,m}+u_t-1),\quad \forall t,m
\]

\[
p_t^m\le W_m(z_{t,m}+\delta_{t,m}),\quad \forall t,m
\]

\[
p_t^m\le W_m u_t,\quad \forall t,m
\]

### (C16) 段序一致性  
**保持不变**：

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},
\quad \forall t,\ m=1,\ldots,M-1
\]

### (C17) 日前总出力  
**保持不变**：

\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\]

### 改进效果说明
虽然这些约束形式基本不变，但由于 **[建议1]** 已将 \(z_{t,m}\) 的触发机制改为“必须跨过安全带才可完全中标”，故：
- 完全中标段更稳健；
- 边际段 \(\delta_{t,m}\) 吸收更多临界区不确定性；
- 总出力 \(p_t\) 的离散跳变被抑制。

---

## 3.8 调频市场约束

原 **(C18)–(C21) 保持不变**：

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\quad \forall s
\]

\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\quad
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\quad \forall t
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline{P}^{rated}x_s,\quad \forall s
\]

\[
x_s\le u_t,\quad \forall t\in\mathcal{T}_s,\forall s
\]

---

## 3.9 调频补偿场景化约束  **[建议3][建议4][建议5]**

这是第二个核心改动区域。

---

### 3.9.1 原逻辑
原模型用单点预测 \((\hat{\pi}_t^{RT},\hat{p}_t^{RT})\) 定义：

\[
\hat{Q}_t^{over}=\max(0,\hat{p}_t^{RT}-p_t)\Delta t
\]

\[
\hat{Q}_t^{under}=\max(0,p_t-\hat{p}_t^{RT})\Delta t
\]

并进一步通过
\(\min(\cdot), \max(\cdot), [\cdot]^+\) 和方向二元变量精确切换补偿收益。

### 3.9.2 改进后：逐场景定义偏差电量

对每个场景 \(\omega\)，定义：

\[
Q_{t,\omega}^{over}\ge (p_{t,\omega}^{RT}-p_t)\Delta t,\qquad \forall t,\omega
\]

\[
Q_{t,\omega}^{over}\ge 0,\qquad \forall t,\omega
\]

\[
Q_{t,\omega}^{under}\ge (p_t-p_{t,\omega}^{RT})\Delta t,\qquad \forall t,\omega
\]

\[
Q_{t,\omega}^{under}\ge 0,\qquad \forall t,\omega
\]

并采用互斥近似的保守方式：

\[
Q_{t,\omega}^{over}\cdot Q_{t,\omega}^{under}=0
\]

若为保持线性可执行性，则按原模型的“方向切换”思想保留方向判定辅助变量，但其作用从“单点收益驱动”弱化为“场景内偏差方向识别”，且使用 \(\epsilon^{RT}\) 而非 0.01。  
在自然语言层面可写为：

- 当 \(p_{t,\omega}^{RT}-p_t \ge \epsilon^{RT}\) 时，视为超发场景；
- 当 \(p_t-p_{t,\omega}^{RT} \ge \epsilon^{RT}\) 时，视为欠发场景；
- 当二者差值绝对值小于 \(\epsilon^{RT}\) 时，视为偏差不显著，不触发补偿收益放大。

这正对应建议[4]。

---

### 3.9.3 上下调补偿价差的稳健定义  **[建议3][建议4][建议5]**

#### 上调补偿价差
在场景 \(\omega\) 下，定义经修正后的保守实时价格 \(\bar{\pi}_{t,\omega}^{RT}\)。若场景价格已直接给出，则也应先按建议[3]作同样处理：

\[
\bar{\pi}_{t,\omega}^{RT}=
\begin{cases}
(1-\rho^{RT})(\pi_{t,\omega}^{RT}-b^{RT}), & \pi_{t,\omega}^{RT}-b^{RT}\ge 0\\[4pt]
(1+\rho^{RT})(\pi_{t,\omega}^{RT}-b^{RT}), & \pi_{t,\omega}^{RT}-b^{RT}<0
\end{cases}
\]

上调补偿价差定义为：

\[
\Delta_{t,\omega}^{up}
=
\left[\min(c_t^{mar},1.2P_{base})-\bar{\pi}_{t,\omega}^{RT}-\epsilon^{RT}\right]^+
\]

则：

\[
R_{t,\omega}^{comp,up}
=
Q_{t,\omega}^{over}\cdot \Delta_{t,\omega}^{up}
\]

#### 下调补偿价差
\[
\Delta_{t,\omega}^{dn}
=
\left[\bar{\pi}_{t,\omega}^{RT}-\max(c_t^{mar},0.85P_{base})-\epsilon^{RT}\right]^+
\]

\[
R_{t,\omega}^{comp,dn}
=
Q_{t,\omega}^{under}\cdot \Delta_{t,\omega}^{dn}
\]

### 经济含义
- **[建议3]**：所有与实时价格相关的补偿价差，都用**偏差修正 + 安全裕量**后的价格；
- **[建议4]**：正部函数切换时引入 \(\epsilon^{RT}\)，避免价格仅因 0.01 的微小扰动触发补偿收益翻转；
- **[建议5]**：补偿收益在多个 \(\omega\) 场景下评估，不再单独押注某一个预测点。

---

### 3.9.4 场景总补偿收益与风险约束  **[建议5]**

\[
R_\omega^{comp}=\sum_{t=1}^{24}\left(R_{t,\omega}^{comp,up}+R_{t,\omega}^{comp,dn}\right),\qquad \forall \omega
\]

\[
L_\omega^{comp}=-R_\omega^{comp},\qquad \forall \omega
\]

\[
\xi_\omega^{comp}\ge L_\omega^{comp}-\zeta^{comp},\qquad \forall \omega
\]

\[
\xi_\omega^{comp}\ge 0,\qquad \forall \omega
\]

> 若后续实现中需完全线性化乘积 \(Q\times \Delta\)，可在实现层做分段 McCormick 或其他线性化处理；  
> 但本回答严格按用户要求，仅给出**自然语言 + 数学表达**，不展开代码。

---

## 3.10 变量域

在原 **(C22)** 基础上扩展。

### 二元变量
原二元变量 **保持不变**：

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\]

### 连续变量
新增连续变量满足：

\[
c_{base}^E,\eta_m,g_m,c_t^{mar},Q_{t,\omega}^{over},Q_{t,\omega}^{under},
R_{t,\omega}^{comp,up},R_{t,\omega}^{comp,dn},
L_\omega^{comp},\zeta^{comp},\xi_\omega^{comp}\ge 0
\]

其中：
- \(c_m^E\) 为连续变量；
- 若 \(L_\omega^{comp}\) 允许取负，则可放宽其下界；  
  此处为便于统一表达，可定义其为自由变量，或通过等价重写处理。  
  该点不改变策略逻辑，属于实现细节。

---

# 4. 改进后的完整模型汇总

综合以上，改进后模型为：

\[
\max\ \Pi
=
\sum_{t=1}^{24}\hat{\pi}_t^{DA}p_t\Delta t
+\sum_{t=1}^{24}\bar{\pi}_t^{RT}(\hat{p}_t^{RT}-p_t)\Delta t
+\sum_{s=1}^{5}x_s\hat{f}_s^{FR}\hat{D}_s^R\hat{K}_s
\]

\[
+\sum_{\omega\in\Omega} q_\omega R_\omega^{comp}
-\lambda^{comp}\left(
\zeta^{comp}+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}q_\omega\xi_\omega^{comp}
\right)
\]

\[
-\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_mp_t^m
\right)\Delta t
-C^{SU}\sum_{t=1}^{24}v_t
-C^{NL}\sum_{t=1}^{24}u_t
\]

满足：

- **机组启停约束 (C1)–(C5)：保持不变**
- **出力上下限约束 (C6)–(C8)：保持不变**
- **爬坡约束 (C9)–(C10)：保持不变**
- **报价曲线新参数化约束：替代原 C11**
- **固定报量段宽约束 (C12)(C12a)：保持不变**
- **日前出清鲁棒安全带约束：替代原 C13**
- **边际段与出力逻辑 (C14)–(C17)：形式基本保持不变**
- **调频容量约束 (C18)–(C21)：保持不变**
- **调频补偿场景化约束：替代原单点补偿模块**
- **变量域约束：按新增变量扩展**

---

# 5. 与原模型的差异对比说明

以下逐条对应建议编号说明。

---

## 5.1 建议[1]：日前出清判定改为带价格安全带的鲁棒判定

### 改动前
原模型使用单点硬切换：

\[
\hat{\pi}_t^{DA}-c_m^E \ge \epsilon \Rightarrow z_{t,m}=1
\]

\[
\hat{\pi}_t^{DA}-c_m^E < \epsilon \Rightarrow z_{t,m}=0
\]

本质上只要价格略高于报价，就触发整段完全中标。

### 改动后
改为三分区：

- \( \hat{\pi}_t^{DA}-c_m^E \ge \Delta^{DA}+\epsilon^{DA}\)：确定完全中标；
- \( \hat{\pi}_t^{DA}-c_m^E \le -\Delta^{DA}-\epsilon^{DA}\)：确定完全不中标；
- 中间安全带内：不做整段硬切换，保守交由边际段处理。

### 保持不变
- \(z,\delta,p_t^m,p_t\) 的基本出清结构；
- 段序一致性与总出力汇总逻辑。

### 预期效果
减少 \(z\) 的 0/1 翻转，抑制 \(p_t\) 在边际段附近的大幅跳变。

---

## 5.2 建议[2]：重构报价曲线参数化，替代 C11 链式单调约束

### 改动前
\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline{c}^E
\]

单调性靠逐段链式约束传递。

### 改动后
改为：

\[
c_1^E=c_{base}^E,\qquad
c_m^E=c_{base}^E+\sum_{k=2}^{m}\eta_k
\]

\[
\eta_k\ge 0
\]

并加入：

\[
0\le \eta_k\le \overline{\Delta c}
\]

\[
-\overline{\Delta\Delta c}\le \eta_{m+1}-\eta_m\le \overline{\Delta\Delta c}
\]

### 保持不变
- 单调非降的市场规则要求**保持不变**；
- 报价上限 \(\overline{c}^E\) **保持不变**。

### 预期效果
保留合法单调报价，同时避免某一相邻段成为紧约束后带动整条曲线同步漂移。

---

## 5.3 建议[3]：对实时价格预测做 MBE 修正，并引入 5% 安全裕量

### 改动前
直接使用：

\[
\hat{\pi}_t^{RT}
\]

进入 \(\Pi^{RT}\) 和 \(\Pi^{comp}\)。

### 改动后
改用：

\[
\tilde{\pi}_t^{RT}=\hat{\pi}_t^{RT}-b^{RT}
\]

\[
\bar{\pi}_t^{RT}=
\begin{cases}
(1-\rho^{RT})\tilde{\pi}_t^{RT}, & \tilde{\pi}_t^{RT}\ge 0\\
(1+\rho^{RT})\tilde{\pi}_t^{RT}, & \tilde{\pi}_t^{RT}<0
\end{cases}
\]

并将 \(\bar{\pi}_t^{RT}\) 用于：
- 实时偏差结算项；
- 调频补偿价差项；
- 场景化补偿中的场景实时价格保守化。

### 保持不变
- 实时市场“双结算”机制的经济含义**保持不变**；
- 调频补偿中 cap/floor 的规则含义**保持不变**。

### 预期效果
消除系统正偏，降低模型对实时与补偿收益的系统性高估。

---

## 5.4 建议[4]：按预测误差尺度重设 epsilon 和判定安全参数

### 改动前
全局仅使用：

\[
\epsilon=0.01
\]

既承担数值容差，又隐含承担经济判定阈值。

### 改动后
拆分为：

\[
\epsilon^{DA}\approx 4.3,\qquad \epsilon^{RT}\approx 1.8
\]

其中：
- \(\epsilon^{DA}\) 用于日前出清边界辅助判定；
- \(\epsilon^{RT}\) 用于实时补偿中方向判定和正部切换辅助。

### 保持不变
- 若需要极小数值容差，可保留 \(\epsilon^{num}\)，但其角色仅限数值稳定。

### 预期效果
减少“统计噪声越界”导致的非经济性切换，提升活跃集稳定性。

---

## 5.5 建议[5]：将调频补偿项由单点硬切换改为场景化鲁棒收益评估

### 改动前
补偿收益按单一预测点计算：

\[
R_t^{comp,up}=\hat{Q}_t^{over}\cdot[\min(c_t^{mar},1.2P_{base})-\hat{\pi}_t^{RT}]^+
\]

\[
R_t^{comp,dn}=\hat{Q}_t^{under}\cdot[\hat{\pi}_t^{RT}-\max(c_t^{mar},0.85P_{base})]^+
\]

### 改动后
对每个场景 \(\omega\) 计算：

\[
R_{t,\omega}^{comp,up}
=
Q_{t,\omega}^{over}
\cdot
\left[\min(c_t^{mar},1.2P_{base})-\bar{\pi}_{t,\omega}^{RT}-\epsilon^{RT}\right]^+
\]

\[
R_{t,\omega}^{comp,dn}
=
Q_{t,\omega}^{under}
\cdot
\left[\bar{\pi}_{t,\omega}^{RT}-\max(c_t^{mar},0.85P_{base})-\epsilon^{RT}\right]^+
\]

再取期望并扣除 CVaR 风险惩罚：

\[
\Pi^{comp,rob}
=
\sum_{\omega}q_\omega R_\omega^{comp}
-
\lambda^{comp}\mathrm{CVaR}_{\alpha}(L_\omega^{comp})
\]

### 保持不变
- 调频补偿的**市场规则含义**保持不变：
  - 上调仍按 \(\min(报价,1.2P_{base})\) 参与；
  - 下调仍按 \(\max(报价,0.85P_{base})\) 参与。
- 变化的只是**模型内部的收益评估方式**，由单点切换改为多场景稳健评估。

### 预期效果
显著降低补偿收益对厚尾实时误差的脆弱性，减少极端日收益回撤。

---

# 6. 最终说明：哪些部分保持不变

为满足“最小改动原则”，以下内容明确**保持不变**：

1. **机组物理约束体系**：启停、最小开停机、爬坡、出力上下限；
2. **固定报量段结构**：\(M=10\)、\(W_m\) 固定、\(\sum_m W_m=P^{max}-P^{min}\)；
3. **调频容量预留约束**：\(r_s^{up},r_s^{dn},x_s\) 的基本物理逻辑；
4. **日前收益、调频里程收益、发电成本、启动成本、空载成本**的基本经济定义；
5. **报价仍为单点形输入决策，价格预测仍为单点/场景化外生输入**，未改变用户原有输入框架，只改变其在优化中的稳健使用方式。

---

如果你愿意，我下一步可以把上面这份内容继续整理成更适合直接提交的**“正式报告版”排版**，例如：

1. **“原模型—改进模型”逐条对照表**  
2. **按建议编号插入到原章节结构中的定稿版**  
3. **只保留最终模型、不带解释的精简论文版**

你可以直接回复我想要哪一种版本。