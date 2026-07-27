以下给出**严格依据建议[1]–[5]**改进后的完整优化模型。  
我将遵循以下原则：

- **每一处改动均标注建议编号**
- **未被建议要求修改的部分明确写“保持不变”**
- **只改建议涉及的逻辑，不引入额外结构性变化**
- **保留原有预测值输入形式为单点预测值**，仅按建议进行偏差修正、加安全裕量、软化出清与补偿基准重构

---

# 非供热燃煤机组现货+调频联合报价优化模型（改进版）

---

## 0. 改进总览

相对于原模型，本次仅对以下五部分进行改进：

1. **日前出清逻辑软化**：将原 C13–C17 的“基于 \(\hat\pi_t^{DA}\) 的硬阈值整段全中/全不中判定”改为“带缓冲区的三态鲁棒出清机制”  
   **来源：建议[1]**

2. **报价曲线柔性化**：在保留单调非降约束的同时，新增“成本锚定”和“相邻段价差上限”  
   **来源：建议[2]**

3. **补偿收益基准重构**：取消对“唯一边际段报价”的强依赖，改为基于中标出力加权的参考报价  
   **来源：建议[3]**

4. **实时出力预测修正**：对 \(\hat p_t^{RT}\) 做 MBE 偏差修正并增加 15% 安全裕量  
   **来源：建议[4]**

5. **实时电价预测修正**：对 \(\hat\pi_t^{RT}\) 做 MBE 修正，并对补偿价差分别引入 5% 方向性安全裕量  
   **来源：建议[5]**

其余机组启停、最小开停机、爬坡、调频容量预留、变量域等逻辑：**保持不变**。

---

# 1. 符号定义

---

## 1.1 集合与下标

与原模型**保持不变**：

- 现货时段集合：\(\mathcal T=\{1,2,\dots,24\}\)
- 调频时段集合：\(\mathcal S=\{1,2,3,4,5\}\)
- 分段集合：\(\mathcal M=\{1,2,\dots,M\}\), \(M=10\)
- \(t\in\mathcal T\), \(s\in\mathcal S\), \(m\in\mathcal M\)

---

## 1.2 已知参数

### 1.2.1 原参数中保持不变的部分

以下参数定义**保持不变**：

- \(\overline P^{rated}\), \(P_s^{min}\), \(P_s^{max}\), \(W_m\)
- \(UT,DT,RU,RD,\Delta t\)
- \(C^{SU},C^{NL},MC_m,P_{base},\overline c^E\)
- \(\hat\pi_t^{DA}\)
- \(\hat f_s^{FR},\hat D_s^R,\hat K_s\)
- 初始状态 \(u_0=1\), \(T^{on,init}\ge UT\)

---

### 1.2.2 实时预测修正参数与修正后输入  
#### （新增，来源：建议[4]、建议[5]）

#### 针对实时出力预测的修正参数（建议[4]）

| 符号 | 单位 | 含义 |
|------|------|------|
| \(MBE_{pRT}\) | MW | 实时出力预测的平均偏差，推荐值 \(-8.12\) |
| \(\alpha^{pRT}\) | — | 实时出力安全裕量比例，推荐值 \(0.15\) |

先进行偏差修正：
\[
\tilde p_t^{RT}=\hat p_t^{RT}-MBE_{pRT}
\]
由于建议给出 \(MBE_{pRT}=-8.12\)，故默认：
\[
\tilde p_t^{RT}=\hat p_t^{RT}+8.12
\]

再加入保守裕量，得到用于优化的实时出力输入：
\[
p_t^{RT,use}=(1-\alpha^{pRT})\tilde p_t^{RT}
\]
默认推荐值：
\[
\alpha^{pRT}=0.15
\]

---

#### 针对实时电价预测的修正参数（建议[5]）

| 符号 | 单位 | 含义 |
|------|------|------|
| \(MBE_{\pi RT}\) | 元/MWh | 实时电价预测平均偏差，推荐值 \(-10.64\) |
| \(\alpha^{\pi RT}\) | — | 实时补偿价差安全裕量比例，推荐值 \(0.05\) |

先进行偏差修正：
\[
\tilde\pi_t^{RT}=\hat\pi_t^{RT}-MBE_{\pi RT}
\]
由于建议给出 \(MBE_{\pi RT}=-10.64\)，故默认：
\[
\tilde\pi_t^{RT}=\hat\pi_t^{RT}+10.64
\]

再构造补偿价差计算所用的方向性保守价格：

- 上调补偿价差用电价：
\[
\pi_{t,up}^{RT,safe}=(1+\alpha^{\pi RT})\tilde\pi_t^{RT}
\]

- 下调补偿价差用电价：
\[
\pi_{t,dn}^{RT,safe}=(1-\alpha^{\pi RT})\tilde\pi_t^{RT}
\]

默认推荐值：
\[
\alpha^{\pi RT}=0.05
\]

> 说明：  
> - \(\tilde\pi_t^{RT}\) 用于实时偏差结算项  
> - \(\pi_{t,up}^{RT,safe},\pi_{t,dn}^{RT,safe}\) 仅用于补偿价差触发边界  
> **来源：建议[5]**

---

### 1.2.3 日前软化出清参数  
#### （新增，来源：建议[1]）

| 符号 | 单位 | 含义 |
|------|------|------|
| \(\Delta^{DA}\) | 元/MWh | 日前出清缓冲区宽度，推荐值 \(32.5\) |

推荐取值区间：
\[
\Delta^{DA}\in[30,40]\ \text{元/MWh}
\]
推荐初值：
\[
\Delta^{DA}=32.5\ \text{元/MWh}
\]

---

### 1.2.4 柔性报价曲线参数  
#### （新增，来源：建议[2]）

| 符号 | 单位 | 含义 |
|------|------|------|
| \(\overline\mu\) | 元/MWh | 相对边际成本的最大加价幅度，推荐值 \(80\) |
| \(\Delta c^{max}\) | 元/MWh | 相邻报价段最大价差，推荐值 \(40\) |

---

### 1.2.5 补偿参考价参数  
#### （新增，来源：建议[3]）

| 符号 | 单位 | 含义 |
|------|------|------|
| \(\eta\) | 元/MWh | 若采用成本加成参考价时的附加项，推荐值 \(20\) |
| \(\varepsilon^{comp}\) | — | 补偿参考价分母稳定项，推荐值 \(10^{-3}\) |

> 根据建议[3]，补偿参考价可选两种形式：  
> 1. 中标出力加权报价  
> 2. 中标出力加权成本再加 \(\eta\)  
>
> 为保持与原报价决策的联动，改进版主模型采用**中标出力加权报价**作为默认形式：
\[
\bar c_t=\frac{\sum_{m=1}^M c_m^E p_t^m}{\sum_{m=1}^M p_t^m+\varepsilon^{comp}}
\]
其中 \(\varepsilon^{comp}=10^{-3}\)。

---

## 1.3 决策变量

### 1.3.1 保持不变的决策变量

以下变量定义**保持不变**：

- 机组状态：\(u_t,v_t,w_t\)
- 报价变量：\(c_m^E\)
- 调频决策：\(x_s,r_s^{up},r_s^{dn}\)
- 分段中标出力：\(p_t^m\)
- 日前总出力：\(p_t\)

---

### 1.3.2 被替换/新增的出清状态变量  
#### （来源：建议[1]）

原模型中的
- \(z_{t,m}\)：第 \(m\) 段是否完全中标
- \(\delta_{t,m}\)：第 \(m\) 段是否为唯一边际段

不再按原定义使用。改为引入：

| 符号 | 类型 | 含义 |
|------|------|------|
| \(z_{t,m}^{full}\) | 二元 | 第 \(t\) 时段第 \(m\) 段处于“确定全中标”状态 |
| \(z_{t,m}^{rej}\) | 二元 | 第 \(t\) 时段第 \(m\) 段处于“确定不中标”状态 |

并保留：
- \(p_t^m\)：第 \(t\) 时段第 \(m\) 段中标出力，连续变量，且可在缓冲区内部分中标

> 解释：  
> 三态逻辑为：
> - 全中标：\(z_{t,m}^{full}=1\)
> - 不中标：\(z_{t,m}^{rej}=1\)
> - 部分中标：\(z_{t,m}^{full}=0,\ z_{t,m}^{rej}=0\)

---

### 1.3.3 新增补偿参考价变量  
#### （来源：建议[3]）

| 符号 | 类型 | 单位 | 含义 |
|------|------|------|------|
| \(\bar c_t\) | 连续 | 元/MWh | 第 \(t\) 时段补偿参考价（中标出力加权报价） |

---

### 1.3.4 保持不变的偏差电量与补偿变量

原模型中用于定义：
- \(Q_t^{over}\)
- \(Q_t^{under}\)
- \(R_t^{comp,up}\)
- \(R_t^{comp,dn}\)

的连续变量及其辅助变量，**若已存在则保留其角色不变**；  
但其所依赖的参考价格基准和实时价格输入按建议[3][5]修改。

---

# 2. 目标函数

---

## 2.1 改进后的总目标

\[
\boxed{
\max\ \Pi
=
\Pi^{DA}
+\Pi^{RT}
+\Pi^{FR}
+\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
}
\]

**总结构保持不变**；  
改动仅发生在：
- \(\Pi^{RT}\) 使用修正后的 \(\tilde\pi_t^{RT}\) 和保守实时出力输入对应的偏差量  
  **来源：建议[4]、建议[5]**
- \(\Pi^{comp}\) 使用新的补偿参考价 \(\bar c_t\)，并使用方向性保守实时价格  
  **来源：建议[3]、建议[5]**

---

## 2.2 日前电能量收益 \(\Pi^{DA}\)

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat\pi_t^{DA}\,p_t\,\Delta t
\]

**保持不变。**

### 经济含义
该项表示机组在日前市场中，按预测日前节点电价 \(\hat\pi_t^{DA}\) 对日前出清电量 \(p_t\) 获得的电能量收入。  
尽管收益表达式不变，但由于建议[1]将日前出清从“硬阈值整段跳变”改为“带缓冲区的平滑中标”，因此该项对报价的小幅变化和电价预测误差的响应将更连续，降低利润离散跳变风险。

---

## 2.3 实时偏差结算 \(\Pi^{RT}\)  
### （修改，来源：建议[4]、建议[5]）

原模型：
\[
\Pi^{RT}=\sum_{t=1}^{24}\hat\pi_t^{RT}(\hat p_t^{RT}-p_t)\Delta t
\]

改为：
\[
\Pi^{RT}=\sum_{t=1}^{24}\tilde\pi_t^{RT}\left(p_t^{RT,use}-p_t\right)\Delta t
\]

其中：
\[
\tilde\pi_t^{RT}=\hat\pi_t^{RT}-MBE_{\pi RT}
\]
\[
p_t^{RT,use}=(1-\alpha^{pRT})(\hat p_t^{RT}-MBE_{pRT})
\]

默认参数下即：
\[
\tilde\pi_t^{RT}=\hat\pi_t^{RT}+10.64
\]
\[
p_t^{RT,use}=0.85(\hat p_t^{RT}+8.12)
\]

### 经济含义
该项表示机组日前出清与实时交付之间偏差的结算收益。

- 若 \(p_t^{RT,use}>p_t\)，表示预期实时交付高于日前计划，形成超发偏差收益；
- 若 \(p_t^{RT,use}<p_t\)，表示预期实时交付低于日前计划，形成欠发偏差成本。

与原模型相比，改进后的结算逻辑不再直接使用原始点预测，而是先做：
1. **系统偏差修正**：纠正预测模型的长期低估/低报；
2. **安全裕量处理**：对实时可交付出力使用保守口径，降低偏差收益被高估的风险。

这样做的直接效果是：  
在实时出力预测存在系统性低估、且误差分布厚尾时，能够减少对超发/欠发规模的乐观估计，提高日前报价与实时偏差联动决策的稳健性。

---

## 2.4 调频里程收益 \(\Pi^{FR}\)

\[
\Pi^{FR}=\sum_{s=1}^{5}x_s\cdot \hat f_s^{FR}\cdot \hat D_s^R\cdot \hat K_s
\]

**保持不变。**

### 经济含义
该项表示机组参与调频市场获得的辅助服务收入，取决于是否参与调频、调频价格、预期调节深度和性能系数。  
本次改进未改变调频收益主结构，仅通过建议[3][4][5]降低补偿项与偏差量测算的不稳定性，从而间接改善联合报价决策的稳健性。

---

## 2.5 调频量价补偿 \(\Pi^{comp}\)  
### （修改，来源：建议[3]、建议[5]）

总补偿收益仍定义为：
\[
\Pi^{comp}=\sum_{t=1}^{24}\left(R_t^{comp,up}+R_t^{comp,dn}\right)
\]

---

### 2.5.1 偏差电量定义

\[
Q_t^{over}=\max\left(0,\ p_t^{RT,use}-p_t\right)\Delta t
\]
\[
Q_t^{under}=\max\left(0,\ p_t-p_t^{RT,use}\right)\Delta t
\]

> 与原模型相比，唯一变化是将 \(\hat p_t^{RT}\) 替换为 \(p_t^{RT,use}\)。  
> **来源：建议[4]**

---

### 2.5.2 补偿参考价定义  
#### （重构，来源：建议[3]）

原模型采用唯一边际段报价 \(c_{m^*(t)}^E\) 作为补偿参考基准。  
改进后改为：

\[
\bar c_t=\frac{\sum_{m=1}^{M}c_m^E\,p_t^m}{\sum_{m=1}^{M}p_t^m+\varepsilon^{comp}}
\]

其中：
\[
\varepsilon^{comp}=10^{-3}
\]

### 经济含义
\(\bar c_t\) 表示该时段日前中标增量出力部分对应的**加权参考报价**。  
它不是由某一个“唯一边际段”决定，而是由**各中标分段共同决定**。因此：

- 若某一段的中标状态略有变化，\(\bar c_t\) 只会连续变化；
- 不会再出现原模型中“边际段识别错位 \(\Rightarrow\) 补偿基准价格整段跳变”的问题。

这正是建议[3]要解决的核心：  
将补偿基准从**离散跳变型**改为**连续平滑型**。

---

### 2.5.3 上调补偿

原模型：
\[
R_t^{comp,up}=\hat Q_t^{over}\left[\min(c_{m^*(t)}^E,1.2P_{base})-\hat\pi_t^{RT}\right]^+
\]

改为：
\[
R_t^{comp,up}
=
Q_t^{over}
\left[
\min(\bar c_t,\ 1.2P_{base})
-
\pi_{t,up}^{RT,safe}
\right]^+
\]

其中：
\[
\pi_{t,up}^{RT,safe}=(1+\alpha^{\pi RT})\tilde\pi_t^{RT}
\]

### 经济含义
上调补偿表示：机组因调频上调而超发时，若其参考补偿价格上限口径高于保守处理后的实时价格，则对该价差进行补偿。

与原模型相比：
- 价格基准从“唯一边际段报价”改为“加权参考报价”；
- 实时价格从 \(\hat\pi_t^{RT}\) 改为经 MBE 修正后、再向上做 5% 保守处理的 \(\pi_{t,up}^{RT,safe}\)。

这样修改后，上调补偿不再因某一个边际段识别误差而突变，同时也减少了因实时电价系统低估导致的补偿高估。

---

### 2.5.4 下调补偿

原模型：
\[
R_t^{comp,dn}=\hat Q_t^{under}\left[\hat\pi_t^{RT}-\max(c_{m^*(t)}^E,0.85P_{base})\right]^+
\]

改为：
\[
R_t^{comp,dn}
=
Q_t^{under}
\left[
\pi_{t,dn}^{RT,safe}
-
\max(\bar c_t,\ 0.85P_{base})
\right]^+
\]

其中：
\[
\pi_{t,dn}^{RT,safe}=(1-\alpha^{\pi RT})\tilde\pi_t^{RT}
\]

### 经济含义
下调补偿表示：机组因调频下调而减发时，若保守处理后的实时价格仍高于参考补偿底价，则对该放弃收益进行补偿。

与原模型相比：
- 基准价格不再由唯一边际段跳变决定，而由中标出力结构加权平滑形成；
- 实时价格采用 MBE 修正后再向下保守处理的版本，以减少补偿方向误触发。

---

## 2.6 发电燃料成本 \(C^{gen}\)

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_m p_t^m
\right)\Delta t
\]

**保持不变。**

### 经济含义
该项表示机组在最小技术出力及其以上增量出力所对应的分段燃料成本。  
本次改进不改变成本计算方式，因为建议报告未要求修改成本曲线，只要求将报价曲线锚定在成本附近，以避免报价异常漂移。故成本表达式本身保持不变。

---

## 2.7 启动费用 \(C^{start}\)

\[
C^{start}=C^{SU}\sum_{t=1}^{24}v_t
\]

**保持不变。**

### 经济含义
表示机组启动所需的一次性固定成本。  
本次改进未涉及启停成本口径，因此保持不变。

---

## 2.8 空载费用 \(C^{NL,total}\)

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\]

**保持不变。**

### 经济含义
表示机组保持开机状态所持续发生的固定运行成本。  
本次改进未涉及空载费用口径，因此保持不变。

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

## 3.3 出力上下限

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
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}v_t,\quad \forall t
\tag{C9}
\]

\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}w_t,\quad \forall t
\tag{C10}
\]

---

## 3.5 报价曲线约束  
### （修改，来源：建议[2]）

---

### 3.5.1 保留的单调非降约束

原约束：
\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

改进后仍保留单调非降，但不再仅依赖这一条约束，而是叠加成本锚定和相邻价差上限。

保留：
\[
c_m^E\le c_{m+1}^E,\quad \forall m=1,\dots,M-1
\tag{C11a}
\]

---

### 3.5.2 成本锚定约束  
#### （新增，来源：建议[2]）

\[
MC_m\le c_m^E\le MC_m+\overline\mu,\quad \forall m
\tag{C11b}
\]

推荐取值：
\[
\overline\mu=80\ \text{元/MWh}
\]

### 经济逻辑
该约束把报价限制在“边际成本附近的合理区间”内。  
其作用不是改变成本本身，而是避免在预测误差较大时，某一段报价被单调链条带动发生大范围异常漂移。

---

### 3.5.3 相邻段价差上限  
#### （新增，来源：建议[2]）

\[
0\le c_{m+1}^E-c_m^E\le \Delta c^{max},\quad \forall m=1,\dots,M-1
\tag{C11c}
\]

推荐取值：
\[
\Delta c^{max}=40\ \text{元/MWh}
\]

### 经济逻辑
该约束允许报价随段位上升而上升，但不允许相邻段之间发生过陡跳变。  
这会将原模型中“局部修正被单调链条扩散为全曲线联动漂移”的问题，压缩为“局部可调、相邻平滑传导”。

---

### 3.5.4 价格上限

原模型中 \(c_m^E\le\overline c^E\) 由 C11 给出。  
改进后由于 C11b 已给出更严格上界 \(MC_m+\overline\mu\)，但为保持原规则上限约束完整性，仍保留：

\[
0\le c_m^E\le \overline c^E,\quad \forall m
\tag{C11d}
\]

> 说明：  
> 若 \(MC_m+\overline\mu<\overline c^E\)，则实际起约束作用的是 C11b。  
> 该保留属于**未被建议要求删除的原逻辑，故保持不变**。

---

### 3.5.5 段宽约束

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

## 3.6 日前出清逻辑  
### （重构，来源：建议[1]）

这是本次改动的核心部分。

---

### 3.6.1 原逻辑删除说明

原模型中以下逻辑不再采用原形式：

- 基于 \(\hat\pi_t^{DA}-c_m^E\) 的硬阈值全中标二元判定 C13
- 唯一边际段识别 C14
- 依赖 \(z_{t,m},\delta_{t,m}\) 的中标量逻辑 C15–C16

其原因：  
建议[1]明确指出，这些约束会把日前价格预测误差离散放大为整段中标状态翻转与总出力跳变，因此必须改为带缓冲区的软化/鲁棒出清机制。

---

### 3.6.2 三态判定规则  
#### （新增，来源：建议[1]）

对每个时段 \(t\)、每个报价段 \(m\)，定义价差：
\[
d_{t,m}=\hat\pi_t^{DA}-c_m^E
\]

采用如下三态逻辑：

- **确定全中标区**：
\[
d_{t,m}\ge \Delta^{DA}
\Rightarrow z_{t,m}^{full}=1,\ z_{t,m}^{rej}=0,\ p_t^m=W_m u_t
\]

- **确定不中标区**：
\[
d_{t,m}\le -\Delta^{DA}
\Rightarrow z_{t,m}^{full}=0,\ z_{t,m}^{rej}=1,\ p_t^m=0
\]

- **缓冲区/部分中标区**：
\[
|d_{t,m}|<\Delta^{DA}
\Rightarrow z_{t,m}^{full}=0,\ z_{t,m}^{rej}=0,\ 0\le p_t^m\le W_m u_t
\]

其中：
\[
\Delta^{DA}=32.5\ \text{元/MWh} \quad \text{(推荐初值)}
\]

---

### 3.6.3 全中标与不中标状态约束  
#### （新增，来源：建议[1]）

用大 \(M\) 方式表达三态区间：

**全中标触发约束：**
\[
\hat\pi_t^{DA}-c_m^E \ge \Delta^{DA} - \overline c^E(1-z_{t,m}^{full}),
\quad \forall t,m
\tag{C13a-new}
\]

\[
\hat\pi_t^{DA}-c_m^E \le (\Delta^{DA}-\epsilon)+\overline c^E z_{t,m}^{full} + \overline c^E(1-z_{t,m}^{full})
\quad \text{可省略为逻辑解释，不单独强制}
\]

为避免引入建议未要求的复杂多重逻辑，改进模型采用“**充分条件触发 + 出力量约束**”表达即可。

**不中标触发约束：**
\[
c_m^E-\hat\pi_t^{DA} \ge \Delta^{DA} - \overline c^E(1-z_{t,m}^{rej}),
\quad \forall t,m
\tag{C13b-new}
\]

并要求：
\[
z_{t,m}^{full}+z_{t,m}^{rej}\le 1,\quad \forall t,m
\tag{C13c-new}
\]

> 说明：  
> 该建模的本质是：  
> - \(z^{full}=1\) 时，该段必须落入“明显高于报价”的全中标区；  
> - \(z^{rej}=1\) 时，该段必须落入“明显低于报价”的不中标区；  
> - 二者都为 0 时，自动落入缓冲区并允许部分中标。  
>
> 这正对应建议[1]的三态思想。

---

### 3.6.4 分段中标量约束  
#### （新增，来源：建议[1]）

\[
0\le p_t^m\le W_m u_t,\quad \forall t,m
\tag{C14a-new}
\]

若为确定全中标，则强制整段中标：
\[
p_t^m\ge W_m(z_{t,m}^{full}+u_t-1),\quad \forall t,m
\tag{C14b-new}
\]

\[
p_t^m\le W_m u_t,\quad \forall t,m
\tag{C14c-new}
\]

若为确定不中标，则强制该段为零：
\[
p_t^m\le W_m(1-z_{t,m}^{rej})u_t,\quad \forall t,m
\tag{C14d-new}
\]

当
\[
z_{t,m}^{full}=0,\quad z_{t,m}^{rej}=0
\]
时，由 C14a、C14c、C14d 自动得到：
\[
0\le p_t^m\le W_m u_t
\]
即允许缓冲区内**部分中标**。

---

### 3.6.5 分段顺序一致性约束  
#### （由原 C16 软化改写，来源：建议[1]）

原模型中：
\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m}
\]
用于确保较高报价段不会先于较低报价段中标。

在取消唯一边际段 \(\delta\) 后，保留“中标次序不逆转”的经济含义，改为：

\[
p_t^{m+1}\le W_{m+1}\cdot \frac{p_t^m}{W_m} + W_{m+1}(1-u_t),\quad \forall t,\ m=1,\dots,M-1
\tag{C15-new}
\]

若希望保持更直接的“低段优先中标”结构，也可写成更强但简单的约束：
\[
\frac{p_t^{m+1}}{W_{m+1}}\le \frac{p_t^m}{W_m},\quad \forall t,m=1,\dots,M-1
\tag{C15-new'}
\]

本模型采用：
\[
\boxed{
\frac{p_t^{m+1}}{W_{m+1}}\le \frac{p_t^m}{W_m},\quad \forall t,m=1,\dots,M-1
}
\]
表示高段的中标比例不能超过低段的中标比例。

### 经济逻辑
这保证了报价曲线对应的出清顺序仍然合理：  
低价段应先于高价段被接受；若高段只有部分中标，则低段至少应不低于其接受比例。

这属于建议[1]要求的“从整段跳变改为中标量平滑调整”，同时又保留原模型中按段有序出清的基本市场含义。

---

### 3.6.6 日前总出力定义

总出力定义形式**保持不变**：
\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\tag{C16-new}
\]

> 说明：  
> 虽然编号位置变化，但该等式的经济含义和结构均**保持不变**。  
> 变化仅在于 \(p_t^m\) 的生成机制由“硬判定整段切换”改为“带缓冲区的部分中标”。

---

## 3.7 调频市场约束

以下约束**保持不变**：

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\quad \forall s
\tag{C18}
\]

\[
p_t\le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\quad \forall t
\]
\[
p_t\ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t,\quad \forall t
\tag{C19}
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}\ge 0.35\overline P^{rated}x_s,\quad \forall s
\tag{C20}
\]

\[
x_s\le u_t,\quad \forall t\in\mathcal T_s,\forall s
\tag{C21}
\]

---

## 3.8 实时出力、偏差电量与补偿参考价定义约束  
### （局部修改，来源：建议[3]、[4]、[5]）

---

### 3.8.1 实时出力使用值

原模型若存在“\(p_{rt,t}\approx \hat p_t^{RT}\)”的绑定约束，则仅将其中的输入替换为修正且保守后的值：

\[
p_{rt,t}=p_t^{RT,use}\cdot u_t,\quad \forall t
\tag{C22a-new}
\]

若保留原上下界等价绑定形式，则改为：

\[
p_{rt,t}\le p_t^{RT,use}+P_{s(t)}^{max}(1-u_t),\quad \forall t
\tag{C22b-new}
\]
\[
p_{rt,t}\ge p_t^{RT,use}-P_{s(t)}^{max}(1-u_t),\quad \forall t
\tag{C22c-new}
\]

> 核心变化只有一个：  
> **把原 \(\hat p_t^{RT}\) 替换为 \(p_t^{RT,use}\)**  
> **来源：建议[4]**

---

### 3.8.2 偏差电量定义

\[
Q_t^{over}\ge (p_{rt,t}-p_t)\Delta t,\quad \forall t
\tag{C23a}
\]
\[
Q_t^{over}\ge 0,\quad \forall t
\tag{C23b}
\]
\[
Q_t^{under}\ge (p_t-p_{rt,t})\Delta t,\quad \forall t
\tag{C23c}
\]
\[
Q_t^{under}\ge 0,\quad \forall t
\tag{C23d}
\]

若原模型已有更完整的正部线性化定义，则**保持原线性化结构不变**，仅其输入 \(p_{rt,t}\) 改为基于 \(p_t^{RT,use}\) 的版本。

---

### 3.8.3 补偿参考价定义  
#### （新增/替换，来源：建议[3]）

原来的
\[
c_{marginal,t}=\sum_m \delta_{t,m}c_m^E
\]
及与 \(\phi\)-price、唯一边际段识别相关的约束 **删除**。

改为：

\[
\bar c_t\left(\sum_{m=1}^{M}p_t^m+\varepsilon^{comp}\right)=\sum_{m=1}^{M}c_m^E p_t^m,\quad \forall t
\tag{C24}
\]

其中：
\[
\varepsilon^{comp}=10^{-3}
\]

> 说明：  
> 这是建议[3]明确要求的“中标出力加权参考价”定义。  
> 若实现时需要线性化/分式处理，那是求解技术问题；此处按策略模型自然数学形式表述即可。

---

### 3.8.4 补偿价差定义  
#### （修改，来源：建议[3]、建议[5]）

上调补偿价差：
\[
Spread_t^{up}
=
\left[
\min(\bar c_t,1.2P_{base})-\pi_{t,up}^{RT,safe}
\right]^+
\tag{C25a-def}
\]

下调补偿价差：
\[
Spread_t^{dn}
=
\left[
\pi_{t,dn}^{RT,safe}-\max(\bar c_t,0.85P_{base})
\right]^+
\tag{C25b-def}
\]

若原模型采用辅助变量和正部函数线性化，则**保留正部函数辅助变量结构不变**，但其中：

- \(c_{marginal,t}\) 替换为 \(\bar c_t\)
- \(\hat\pi_t^{RT}\) 替换为 \(\pi_{t,up}^{RT,safe}\) 或 \(\pi_{t,dn}^{RT,safe}\)

---

### 3.8.5 补偿收益定义

\[
R_t^{comp,up}=Q_t^{over}\cdot Spread_t^{up},\quad \forall t
\tag{C26a}
\]
\[
R_t^{comp,dn}=Q_t^{under}\cdot Spread_t^{dn},\quad \forall t
\tag{C26b}
\]

> 与原模型相比，乘积结构**保持不变**；  
> 变化只在于：
> - \(Q_t^{over},Q_t^{under}\) 由保守修正后的实时出力决定  
> - \(Spread_t^{up},Spread_t^{dn}\) 使用新的加权参考价与修正后的实时价格  
> **来源：建议[3][4][5]**

---

## 3.9 变量域

变量域在原基础上更新为：

\[
u_t,v_t,w_t,x_s,z_{t,m}^{full},z_{t,m}^{rej}\in\{0,1\},\quad \forall t,m,s
\tag{C27a}
\]

\[
c_m^E,p_t^m,p_t,r_s^{up},r_s^{dn},\bar c_t,Q_t^{over},Q_t^{under},R_t^{comp,up},R_t^{comp,dn}\ge 0
\tag{C27b}
\]

原 \(\delta_{t,m}\) 不再作为变量保留。  
**来源：建议[1]、建议[3]**

---

# 4. 改进后的完整模型汇总

---

## 4.1 目标函数

\[
\max \ \Pi
=
\sum_{t=1}^{24}\hat\pi_t^{DA}p_t\Delta t
+\sum_{t=1}^{24}\tilde\pi_t^{RT}(p_t^{RT,use}-p_t)\Delta t
+\sum_{s=1}^{5}x_s\hat f_s^{FR}\hat D_s^R\hat K_s
+\sum_{t=1}^{24}(R_t^{comp,up}+R_t^{comp,dn})
\]
\[
-\sum_{t=1}^{24}\left(MC_1P_{s(t)}^{min}u_t+\sum_{m=1}^{M}MC_m p_t^m\right)\Delta t
-C^{SU}\sum_{t=1}^{24}v_t
-C^{NL}\sum_{t=1}^{24}u_t
\]

其中：
\[
\tilde\pi_t^{RT}=\hat\pi_t^{RT}-MBE_{\pi RT}
\]
\[
p_t^{RT,use}=(1-\alpha^{pRT})(\hat p_t^{RT}-MBE_{pRT})
\]

\[
R_t^{comp,up}
=
Q_t^{over}
\left[
\min(\bar c_t,1.2P_{base})-\pi_{t,up}^{RT,safe}
\right]^+
\]

\[
R_t^{comp,dn}
=
Q_t^{under}
\left[
\pi_{t,dn}^{RT,safe}-\max(\bar c_t,0.85P_{base})
\right]^+
\]

\[
\bar c_t=\frac{\sum_{m=1}^{M}c_m^E p_t^m}{\sum_{m=1}^{M}p_t^m+\varepsilon^{comp}}
\]

\[
\pi_{t,up}^{RT,safe}=(1+\alpha^{\pi RT})\tilde\pi_t^{RT},\qquad
\pi_{t,dn}^{RT,safe}=(1-\alpha^{\pi RT})\tilde\pi_t^{RT}
\]

\[
Q_t^{over}=\max(0,p_t^{RT,use}-p_t)\Delta t,\qquad
Q_t^{under}=\max(0,p_t-p_t^{RT,use})\Delta t
\]

---

## 4.2 约束集合

### （1）机组启停与最小开停机
C1–C5：**保持不变**

### （2）出力上下限与爬坡
C6–C10：**保持不变**

### （3）报价曲线
\[
c_m^E\le c_{m+1}^E,\quad \forall m
\]
\[
MC_m\le c_m^E\le MC_m+\overline\mu,\quad \forall m
\]
\[
0\le c_{m+1}^E-c_m^E\le \Delta c^{max},\quad \forall m
\]
\[
0\le c_m^E\le \overline c^E,\quad \forall m
\]
\[
W_m>0,\quad \forall m,\qquad \sum_{m=1}^{M}W_m=P_s^{max}-P_s^{min},\ \forall s
\]

### （4）日前软化出清
\[
z_{t,m}^{full}+z_{t,m}^{rej}\le 1,\quad \forall t,m
\]
\[
\hat\pi_t^{DA}-c_m^E \ge \Delta^{DA} - \overline c^E(1-z_{t,m}^{full}),\quad \forall t,m
\]
\[
c_m^E-\hat\pi_t^{DA} \ge \Delta^{DA} - \overline c^E(1-z_{t,m}^{rej}),\quad \forall t,m
\]
\[
0\le p_t^m\le W_m u_t,\quad \forall t,m
\]
\[
p_t^m\ge W_m(z_{t,m}^{full}+u_t-1),\quad \forall t,m
\]
\[
p_t^m\le W_m(1-z_{t,m}^{rej})u_t,\quad \forall t,m
\]
\[
\frac{p_t^{m+1}}{W_{m+1}}\le \frac{p_t^m}{W_m},\quad \forall t,\ m=1,\dots,M-1
\]
\[
p_t=P_{s(t)}^{min}u_t+\sum_{m=1}^{M}p_t^m,\quad \forall t
\]

### （5）调频市场
C18–C21：**保持不变**

### （6）实时出力、偏差电量与补偿参考价
\[
p_{rt,t}=p_t^{RT,use}u_t,\quad \forall t
\]
或等价上下界绑定形式。

\[
Q_t^{over}=\max(0,p_{rt,t}-p_t)\Delta t,\quad \forall t
\]
\[
Q_t^{under}=\max(0,p_t-p_{rt,t})\Delta t,\quad \forall t
\]

\[
\bar c_t\left(\sum_{m=1}^{M}p_t^m+\varepsilon^{comp}\right)=\sum_{m=1}^{M}c_m^E p_t^m,\quad \forall t
\]

\[
R_t^{comp,up}
=
Q_t^{over}
\left[
\min(\bar c_t,1.2P_{base})-\pi_{t,up}^{RT,safe}
\right]^+,\quad \forall t
\]

\[
R_t^{comp,dn}
=
Q_t^{under}
\left[
\pi_{t,dn}^{RT,safe}-\max(\bar c_t,0.85P_{base})
\right]^+,\quad \forall t
\]

### （7）变量域
\[
u_t,v_t,w_t,x_s,z_{t,m}^{full},z_{t,m}^{rej}\in\{0,1\}
\]
其余连续变量非负。

---

# 5. 与原模型的差异对比说明

下面逐条对应建议编号说明“为什么这样改、改了什么、预期效果是什么”。

---

## 建议[1]：日前出清硬判定改为带缓冲区的软化/鲁棒出清机制

### 原逻辑
原模型 C13–C17 中，依据
\[
\hat\pi_t^{DA}-c_m^E
\]
与零的硬比较，直接决定整段全中标或不中标，并通过 \(\delta_{t,m}\) 识别唯一边际段。  
这会导致电价预测一旦跨过阈值，整段 \(W_m\) 出力发生离散翻转。

### 改进后
改为使用缓冲区 \(\Delta^{DA}\) 的三态机制：

- \(d_{t,m}\ge \Delta^{DA}\)：全中标
- \(|d_{t,m}|<\Delta^{DA}\)：部分中标
- \(d_{t,m}\le -\Delta^{DA}\)：不中标

并用连续变量 \(p_t^m\) 表示缓冲区内的平滑中标量。

### 改动内容
- 删除原 \(z_{t,m}\) + \(\delta_{t,m}\) 的硬判定结构
- 新增 \(z_{t,m}^{full},z_{t,m}^{rej}\)
- 允许部分中标
- 用“中标比例非增”代替“唯一边际段”顺序逻辑

### 预期效果
将原先的“电价误差 \(\to\) 二元翻转 \(\to\) 出力整段跳变”，改为“电价误差 \(\to\) 中标量平滑调整”，显著降低日前收益、实时偏差收益和补偿收益的连锁波动。

---

## 建议[2]：统一单调报价约束改为“成本锚定 + 相邻价差上限”的柔性报价曲线

### 原逻辑
仅有：
\[
0\le c_1^E\le c_2^E\le \cdots \le c_M^E\le \overline c^E
\]

### 改进后
在保留单调非降基础上新增：

\[
MC_m\le c_m^E\le MC_m+\overline\mu
\]
\[
0\le c_{m+1}^E-c_m^E\le \Delta c^{max}
\]

### 改动内容
- 保留单调性
- 新增成本锚定
- 新增相邻段价差上限

### 预期效果
将报价限制在合理成本附近，防止某一段为修正局部误差而带动整条曲线异常漂移，降低报价联动失真。

---

## 建议[3]：重构补偿收益基准，取消对“唯一边际段报价”的强依赖

### 原逻辑
补偿参考价由唯一边际段给出：
\[
c_{marginal,t}=\sum_m\delta_{t,m}c_m^E
\]

### 改进后
改为中标出力加权参考价：
\[
\bar c_t=\frac{\sum_m c_m^E p_t^m}{\sum_m p_t^m+\varepsilon^{comp}}
\]

并在补偿项中用 \(\bar c_t\) 替代 \(c_{marginal,t}\)。

### 改动内容
- 删除 \(\delta_{t,m}\)、\(\phi\)-price、唯一边际段相关约束
- 新增 \(\bar c_t\) 作为平滑补偿基准

### 预期效果
即使个别分段中标状态变化，补偿参考价也只连续变化，不会因为边际段识别错位导致补偿收益跳变放大。

---

## 建议[4]：对 \(p_{RT}^{hat}\) 做偏差修正并增加 15% 安全裕量

### 原逻辑
直接使用 \(\hat p_t^{RT}\)。

### 改进后
先修正偏差：
\[
\tilde p_t^{RT}=\hat p_t^{RT}-MBE_{pRT}
\]
再加安全裕量：
\[
p_t^{RT,use}=(1-\alpha^{pRT})\tilde p_t^{RT}
\]

### 改动内容
- 将所有实时偏差收益、偏差电量和补偿量测算中的 \(\hat p_t^{RT}\) 替换为 \(p_t^{RT,use}\)

### 预期效果
减少对实时交付能力的乐观估计，降低 \(Q_t^{over}\)、\(Q_t^{under}\) 的误判和补偿项波动。

---

## 建议[5]：对 \(\pi_{RT}\) 做 MBE 修正，并对补偿价差引入 5% 安全裕量

### 原逻辑
直接使用 \(\hat\pi_t^{RT}\) 同时计算实时偏差结算和补偿价差。

### 改进后
实时偏差结算使用修正后的：
\[
\tilde\pi_t^{RT}=\hat\pi_t^{RT}-MBE_{\pi RT}
\]

补偿价差额外使用方向性保守价格：

\[
\pi_{t,up}^{RT,safe}=(1+\alpha^{\pi RT})\tilde\pi_t^{RT}
\]
\[
\pi_{t,dn}^{RT,safe}=(1-\alpha^{\pi RT})\tilde\pi_t^{RT}
\]

### 改动内容
- \(\Pi^{RT}\) 中用 \(\tilde\pi_t^{RT}\)
- 上调补偿 spread 用 \(\pi_{t,up}^{RT,safe}\)
- 下调补偿 spread 用 \(\pi_{t,dn}^{RT,safe}\)

### 预期效果
降低实时电价负偏差对补偿方向变量、价差正部函数触发边界的系统性扰动，减少补偿误判。

---

# 6. 最终说明：未改动部分

以下内容**保持不变**：

- 机组启停状态变量及其逻辑
- 最小开停机时间约束
- 出力上下限约束
- 爬坡约束
- 调频参与与备用容量约束
- 发电成本、启动成本、空载成本的计算结构
- 日前收益、调频里程收益的基本计算框架
- 原有输入形式仍为**单点预测值**，本次仅根据建议增加偏差修正和安全裕量，不引入概率分布建模

---

如果你愿意，我下一步可以把上面这份内容进一步整理成一版**适合直接写入论文/报告的“标准数学模型格式”**，即按“模型假设—参数—变量—目标函数—约束（编号统一）—改进点说明”的正式文稿样式重排。