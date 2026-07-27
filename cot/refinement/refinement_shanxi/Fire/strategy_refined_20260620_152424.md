以下给出**严格基于建议[1]–[6]**改进后的完整优化模型。  
我将遵循“**最小改动原则**”：

- **未被建议要求修改的部分：保持不变**
- **每一处改动均明确标注建议编号**
- **不引入建议中未提及的结构性改动**
- **保留原模型“以预测值为输入”的框架**，只是按建议对输入做偏差校正、对若干硬逻辑做鲁棒化/软化处理

---

# 非供热燃煤机组现货+调频联合报价优化模型（改进后）

---

## 0. 改进总览

本次改进仅针对以下六类内容：

1. **建议[1]**：将日前出清逻辑由基于单点 \(\hat\pi_t^{DA}\) 的硬阈值，改为**带安全边际的鲁棒出清逻辑**
2. **建议[2]**：取消 \(p_t^{rt}\approx \hat p_t^{RT}\) 的硬绑定，改为**“日前计划 + 再调度”结构**
3. **建议[3]**：将调频补偿模块由多层二元-双线性精确链条改为**分段线性近似链条**
4. **建议[4]**：将严格单调报价曲线改为**“最小价差 + 平滑惩罚”的柔性单调曲线**
5. **建议[5]**：对 \(\pi^{DA},\pi^{RT},p^{RT}\) 统一实施**滚动偏差校正与输入安全边际**
6. **建议[6]**：对最小出力与下降爬坡加入**小幅安全裕量**

除上述内容外，其余逻辑**保持不变**。

---

# 1. 符号定义

---

## 1.1 集合与下标

以下集合与下标**保持不变**：

- \(\mathcal T=\{1,2,\dots,24\}\)：现货时段集合
- \(t\in\mathcal T\)：现货时段索引
- \(\mathcal S=\{1,2,3,4,5\}\)：调频交易时段集合
- \(s\in\mathcal S\)：调频时段索引
- \(\mathcal T_s\subset\mathcal T\)：第 \(s\) 个调频时段对应的现货子集
- \(\mathcal M=\{1,2,\dots,M\}\)：报价分段集合，\(M=10\)
- \(m\in\mathcal M\)：报价段索引

### 新增集合（建议[3]）

为刻画调频补偿的分段线性近似，引入：

- \(\mathcal L^{up}=\{1,2,\dots,L_{up}\}\)：上调补偿分段集合
- \(\mathcal L^{dn}=\{1,2,\dots,L_{dn}\}\)：下调补偿分段集合

通常取 \(L_{up}=L_{dn}=n_{pwl\_segments}\)，推荐 \(4\sim 6\) 段。

---

## 1.2 已知参数

### 1.2.1 原物理参数、成本参数、市场规则参数

除特别注明修改者外，以下参数**保持不变**：

- \(\overline P^{rated}\), \(UT\), \(DT\), \(RU\), \(RD\), \(\Delta t\)
- \(C^{SU}\), \(C^{NL}\), \(MC_m\), \(P_{base}\), \(\overline c^E\)
- \(P_s^{max}=\overline P^{rated}\)
- \(W_m>0\)，且 \(\sum_m W_m=P_s^{max}-P_s^{min}\)

---

### 1.2.2 预测输入参数的“原始值”

保留原始预测输入，记为：

- \(\hat\pi_t^{DA}\)：原始日前节点电价预测
- \(\hat\pi_t^{RT}\)：原始实时节点电价预测
- \(\hat p_t^{RT}\)：原始实时出力预测
- \(\hat f_s^{FR}\)：调频出清价格预测
- \(\hat D_s^{R}\)：预期调节深度
- \(\hat K_s\)：预期性能折算系数

---

### 1.2.3 新增输入偏差修正参数（建议[5]）

引入滚动偏差校正与安全边际参数：

- \(b_{DA}\) ：日前价格预测滚动偏差修正值，单位元/MWh  
- \(b_{RT}\) ：实时价格预测滚动偏差修正值，单位元/MWh  
- \(b_p\) ：实时出力预测滚动偏差修正值，单位MW  
- \(q_{DA}\ge 0\)：日前价格厚尾保守折减，单位元/MWh  

推荐值依据建议报告：

- \(b_{DA}=2.08\)
- \(b_{RT}=-2.09\)
- \(b_p=-1.43\)
- \(q_{DA}=65.0\)

据此定义校正后输入：

\[
\hat\pi_t^{DA,adj}=\hat\pi_t^{DA}-b_{DA}-q_{DA}
\tag{P5-1}
\]

\[
\hat\pi_t^{RT,adj}=\hat\pi_t^{RT}-b_{RT}
\tag{P5-2}
\]

\[
\hat p_t^{RT,adj}=\hat p_t^{RT}-b_p
\tag{P5-3}
\]

> 说明：  
> - **建议[5]要求统一实施滚动偏差校正与输入安全边际**  
> - 对于日前价格，既做系统偏差修正，也做厚尾保守折减  
> - 对于实时价格和实时出力，仅做偏差修正  
> - 这些校正后的值作为模型后续约束与收益项的输入基准

---

### 1.2.4 新增鲁棒出清参数（建议[1]）

引入日前出清安全边际参数：

- \(\kappa_{DA}\ge 0\)：日前出清鲁棒安全边际，单位元/MWh

推荐值：\(65\sim 70\) 元/MWh。

定义用于日前出清判定的鲁棒电价：

\[
\tilde\pi_t^{DA}=\hat\pi_t^{DA,adj}-\kappa_{DA}
\tag{P1-1}
\]

> 说明：  
> 建议[1]给出快速方案为“保守阈值版”，即用 \(\hat\pi_t^{DA}-\kappa_{DA}\) 替代原 \(\hat\pi_t^{DA}\) 进入出清二元判定。  
> 考虑建议[5]已先做输入偏差校正，因此这里采用**“先校正、再鲁棒折减”**的组合：
> \[
> \tilde\pi_t^{DA}=(\hat\pi_t^{DA}-b_{DA}-q_{DA})-\kappa_{DA}
> \]
> 这仍然严格属于建议[1]+建议[5]的范围。

---

### 1.2.5 新增最小出力与下降爬坡安全裕量参数（建议[6]）

- \(r^{flex,down}\ge 0\)：日前计划向下调节预留量，单位MW
- \(\eta_{RD}\ge 0\)：下降爬坡安全折减量，单位MW/h

推荐值：

- \(r^{flex,down}=10\sim 20\) MW
- \(\eta_{RD}=5\sim 10\) MW/h

---

### 1.2.6 新增再调度惩罚参数（建议[2]）

- \(\lambda^{redis}\ge 0\)：实时再调度惩罚系数，单位元/MWh

推荐值：\(20\sim 40\) 元/MWh。

---

### 1.2.7 新增报价曲线平滑参数（建议[4]）

- \(\underline{\Delta c}\ge 0\)：相邻报价段最小价差，单位元/MWh
- \(\lambda^{smooth}\ge 0\)：报价曲线平滑惩罚系数

推荐值：

- \(\underline{\Delta c}=1\sim 3\) 元/MWh
- \(\lambda^{smooth}=2\sim 5\)

---

### 1.2.8 新增调频补偿分段线性近似参数（建议[3]）

- \(n_{pwl\_segments}\)：补偿近似分段数，推荐 \(4\sim 6\)
- `comp_price_mode = avg_segment_price`：采用加权平均报价近似边际报价

此外，为构造 PWL，需要给定补偿函数折点参数。  
对每个时段 \(t\)，设：

- \(0=\bar Q_{t,0}^{up}<\bar Q_{t,1}^{up}<\cdots<\bar Q_{t,L_{up}}^{up}\)：上调补偿电量折点
- \(0=\bar Q_{t,0}^{dn}<\bar Q_{t,1}^{dn}<\cdots<\bar Q_{t,L_{dn}}^{dn}\)：下调补偿电量折点

这些折点用于定义分段线性补偿函数。

---

## 1.3 决策变量

### 1.3.1 保持不变的原决策变量

以下变量**保持不变**：

- \(u_t\in\{0,1\}\)：开停状态
- \(v_t\in\{0,1\}\)：启动指示
- \(w_t\in\{0,1\}\)：停机指示
- \(c_m^E\ge 0\)：第 \(m\) 段电能量报价
- \(x_s\in\{0,1\}\)：是否参与调频
- \(r_s^{up}\ge 0\)：调频上调预留容量
- \(r_s^{dn}\ge 0\)：调频下调预留容量
- \(z_{t,m}\in\{0,1\}\)：第 \(m\) 段是否完全中标
- \(\delta_{t,m}\in\{0,1\}\)：第 \(m\) 段是否为边际段
- \(p_t^m\ge 0\)：第 \(m\) 段中标出力
- \(p_t\ge 0\)：日前出清总出力

---

### 1.3.2 新增实时再调度变量（建议[2]）

- \(p_t^{rt}\ge 0\)：实时实际上网出力
- \(\Delta p_t^{+}\ge 0\)：相对日前计划的实时上调量
- \(\Delta p_t^{-}\ge 0\)：相对日前计划的实时下调量

满足：
\[
p_t^{rt}=p_t+\Delta p_t^{+}-\Delta p_t^{-}
\]

---

### 1.3.3 新增报价平滑辅助变量（建议[4]）

为刻画相邻报价段价差变化，引入：

- \(d_m \ge 0\)，\(m=1,\dots,M-1\)：相邻段报价增量
\[
d_m=c_{m+1}^E-c_m^E
\]

- \(h_m\ge 0\)，\(m=1,\dots,M-2\)：相邻增量变化的绝对值上界，用于平滑惩罚
\[
h_m \ge d_{m+1}-d_m,\qquad h_m\ge -(d_{m+1}-d_m)
\]

> 说明：建议[4]要求“新增平滑变量并在目标中惩罚曲线折点”，这里用 \(h_m\) 表示折点强度。

---

### 1.3.4 新增调频补偿近似变量（建议[3]）

- \(c_t^{avg}\ge 0\)：时段 \(t\) 的发电加权平均报价近似值
- \(Q_t^{over}\ge 0\)：超发电量
- \(Q_t^{under}\ge 0\)：欠发电量
- \(\psi_t^{up}\ge 0\)：上调补偿价差近似
- \(\psi_t^{dn}\ge 0\)：下调补偿价差近似
- \(R_t^{comp,up}\ge 0\)：上调补偿收益
- \(R_t^{comp,dn}\ge 0\)：下调补偿收益

为构造 PWL 近似，再引入凸组合变量（或等价SOS2权重）：

- \(\alpha_{t,\ell}^{up}\ge 0,\ \ell\in\mathcal L^{up}\cup\{0\}\)
- \(\alpha_{t,\ell}^{dn}\ge 0,\ \ell\in\mathcal L^{dn}\cup\{0\}\)

用于将 \(R_t^{comp,up}\)、\(R_t^{comp,dn}\) 表示为 \(Q\) 的分段线性函数。

---

## 1.4 中间量定义

---

### 1.4.1 原中间量

- \(s(t)\)：时段 \(t\) 所属调频时段索引  
- 原出清中间量逻辑保留

---

### 1.4.2 新的有效最小出力与有效下降爬坡（建议[6]）

定义：

\[
P_s^{min,plan}=P_s^{min}+r^{flex,down}
\tag{P6-1}
\]

\[
RD^{safe}=\max(RD-\eta_{RD},\,0)
\tag{P6-2}
\]

> 说明：  
> 建议[6]明确要求仅在**计划层**加入小幅安全裕量，不改变机组物理参数本身。  
> 因此：
> - 机组物理最小出力 \(P_s^{min}\) **保持不变**
> - 日前计划约束中的最小出力下界替换为 \(P_s^{min,plan}\)
> - 下降爬坡约束中的 \(RD\) 替换为 \(RD^{safe}\)

---

# 2. 目标函数

---

## 2.1 改进后的总目标

依据建议[2][3][4][5]，目标函数更新为：

\[
\boxed{
\max \Pi
=
\Pi^{DA}
+\Pi^{RT}
+\Pi^{FR}
+\Pi^{comp}
-C^{gen}
-C^{start}
-C^{NL,total}
-C^{redis}
-C^{smooth}
}
\tag{OBJ-0}
\]

与原模型相比：

- **保留**：日前收益、实时偏差收益、调频里程收益、调频补偿收益、燃料成本、启动费用、空载费用
- **新增**：
  - \(C^{redis}\)：实时再调度惩罚项（建议[2]）
  - \(C^{smooth}\)：报价曲线平滑惩罚项（建议[4]）

---

## 2.2 日前电能量收益 \(\Pi^{DA}\)

\[
\Pi^{DA}=\sum_{t=1}^{24}\hat\pi_t^{DA,adj}\cdot p_t\cdot \Delta t
\tag{OBJ-1}
\]

### 经济含义
这仍表示机组在日前市场出售中标电量获得的收入。  
与原模型不同的是，**结算收入使用经偏差校正后的日前价格输入** \(\hat\pi_t^{DA,adj}\)，来源于建议[5]。这样做的原因是：

- 原始 \(\hat\pi_t^{DA}\) 存在系统偏差与厚尾误差；
- 若直接用于收益评估，会放大利润估计偏差；
- 使用校正值可使报价优化对“名义高价”的依赖更谨慎。

> 注：  
> 建议[1]要求把**出清判定**改为鲁棒价格 \(\tilde\pi_t^{DA}\)；  
> 建议[5]要求对输入做偏差修正。  
> 因此这里区分：
> - **收益评估**：用 \(\hat\pi_t^{DA,adj}\)
> - **出清判定**：用更保守的 \(\tilde\pi_t^{DA}\)

---

## 2.3 实时偏差结算 \(\Pi^{RT}\)

依据建议[2]，实时出力不再等于 \(\hat p_t^{RT}\)，而由再调度决定，因此：

\[
\Pi^{RT}
=
\sum_{t=1}^{24}
\hat\pi_t^{RT,adj}\cdot\left(p_t^{rt}-p_t\right)\cdot \Delta t
\tag{OBJ-2}
\]

### 经济含义
这是“日前+实时”双结算机制中的偏差结算项：

- 若 \(p_t^{rt}>p_t\)，表示实时超发，多发电量按实时价格结算；
- 若 \(p_t^{rt}<p_t\)，表示实时欠发，差额按实时价格冲回。

与原模型相比，最关键变化是：

- **改前**：偏差量由 \(\hat p_t^{RT}-p_t\) 给出，等于把错误预测当成真实执行；
- **改后**：偏差量由 \(p_t^{rt}-p_t\) 给出，\(p_t^{rt}\) 由模型根据调节能力内生决定。

这样改动的依据是建议[2]：  
原先“\(p_t^{rt}\approx \hat p_t^{RT}\)”的硬绑定会把失效预测直接写入收益和成本核心项，导致严重失真。

---

## 2.4 调频里程收益 \(\Pi^{FR}\)

该项**保持不变**：

\[
\Pi^{FR}=\sum_{s=1}^{5} x_s\cdot \hat f_s^{FR}\cdot \hat D_s^R\cdot \hat K_s
\tag{OBJ-3}
\]

### 经济含义
仍表示机组参与调频后因调节深度与性能获得的辅助服务收入。  
建议报告未要求修改调频里程收益结构，因此此项**保持不变**。

---

## 2.5 调频量价补偿 \(\Pi^{comp}\)

依据建议[3]，将原“多层二元 + 精确双线性链条”改为“加权平均报价 + 分段线性近似链条”，定义：

\[
\Pi^{comp}=\sum_{t=1}^{24}\left(R_t^{comp,up}+R_t^{comp,dn}\right)
\tag{OBJ-4}
\]

其中补偿基础变量定义为：

\[
Q_t^{over}\ge p_t^{rt}-p_t,\qquad Q_t^{over}\ge 0
\tag{OBJ-4a}
\]

\[
Q_t^{under}\ge p_t-p_t^{rt},\qquad Q_t^{under}\ge 0
\tag{OBJ-4b}
\]

并采用加权平均报价近似边际报价：

\[
c_t^{avg}
=
\frac{\sum_{m=1}^{M} c_m^E\, p_t^m}
{\sum_{m=1}^{M} p_t^m+\varepsilon_p}
\tag{OBJ-4c}
\]

其中 \(\varepsilon_p>0\) 为极小正数，避免分母为零。  
在优化实现中，\(c_t^{avg}\) 采用分段平均价或线性近似方式处理；此处保留其经济定义。

定义上调、下调补偿价差近似值：

\[
\psi_t^{up}
=
\left[
\min\!\left(c_t^{avg},\,1.2P_{base}\right)-\hat\pi_t^{RT,adj}
\right]^+
\tag{OBJ-4d}
\]

\[
\psi_t^{dn}
=
\left[
\hat\pi_t^{RT,adj}-\max\!\left(c_t^{avg},\,0.85P_{base}\right)
\right]^+
\tag{OBJ-4e}
\]

进而：

\[
R_t^{comp,up}\approx \mathrm{PWL}^{up}_t\!\left(Q_t^{over};\,\psi_t^{up}\right)
\tag{OBJ-4f}
\]

\[
R_t^{comp,dn}\approx \mathrm{PWL}^{dn}_t\!\left(Q_t^{under};\,\psi_t^{dn}\right)
\tag{OBJ-4g}
\]

其中 \(\mathrm{PWL}^{up}_t(\cdot)\)、\(\mathrm{PWL}^{dn}_t(\cdot)\) 为关于补偿电量的分段线性函数；其斜率由价差近似值 \(\psi_t^{up},\psi_t^{dn}\) 决定。

### 经济含义
该项仍代表调频偏差的量价补偿，但建模方式由“精确追踪边际段报价并做 \(Q\times spread\) 双线性”改为“平均报价近似 + PWL补偿收益”。

这样修改的因果逻辑是：

- **为什么改**：建议[3]指出原补偿链条对 \(\pi_t^{RT}\) 与 \(p_t^{RT}\) 误差高度敏感，且多层二元变量翻转会放大误差；
- **改了什么**：保留上调/下调补偿方向、价格帽/底规则不变，但不再精确追踪瞬时边际报价和不再直接构造多层双线性；
- **预期效果**：补偿收益对预测误差的敏感性下降，利润波动显著减弱。

---

## 2.6 发电燃料成本 \(C^{gen}\)

依据建议[2]，燃料成本应与**实时实际发电量**关联，而不再与原错误绑定的 \(\hat p_t^{RT}\) 隐含挂钩。  
因此修改为：

\[
C^{gen}
=
\sum_{t=1}^{24}
\left(
MC_1\cdot P_{s(t)}^{min}\cdot u_t
+
\sum_{m=1}^{M} MC_m\cdot p_t^m
+
MC^{redis}\cdot (\Delta p_t^++\Delta p_t^-)
\right)\Delta t
\tag{OBJ-5}
\]

其中 \(MC^{redis}\) 为再调度增量成本近似参数。若不单独设定，则可取 \(MC_M\) 或按实际运维口径给定。

> 说明：  
> 建议[2]的核心是“取消 \(p_t^{rt}\approx \hat p_t^{RT}\) 的硬绑定，并引入再调度结构”；  
> 建议文本指出原代码中 \(p_rt\) 被用于 \(C^{gen}\) 与 \(\Pi^{RT}\)。  
> 因此改进后必须承认：实时调整会带来附加运行成本。  
> 这里采用**最小改动式近似**：保留原分段燃料成本主体不变，并给再调度量增加增量成本项。

若坚持与原模型更接近，也可将 \(C^{gen}\) 保持原主结构，并由 \(C^{redis}\) 单独反映再调度代价。为避免重复计量，下面目标函数中我们将 \(C^{redis}\) 单独定义为“偏离日前计划的惩罚成本”，其经济含义与纯燃料增量不同。

---

## 2.7 启动费用 \(C^{start}\)

**保持不变**：

\[
C^{start}=C^{SU}\sum_{t=1}^{24} v_t
\tag{OBJ-6}
\]

---

## 2.8 空载费用 \(C^{NL,total}\)

**保持不变**：

\[
C^{NL,total}=C^{NL}\sum_{t=1}^{24}u_t
\tag{OBJ-7}
\]

---

## 2.9 再调度惩罚 \(C^{redis}\)（建议[2]）

\[
C^{redis}
=
\lambda^{redis}
\sum_{t=1}^{24}
(\Delta p_t^+ + \Delta p_t^-)\Delta t
\tag{OBJ-8}
\]

### 经济含义
该项不是市场结算规则中的显式费用，而是策略优化中对“依赖实时纠偏”的内生约束化惩罚，代表：

- 额外调节操作负担；
- 机组灵活性消耗；
- 对实时不确定性过度押注的风险代价。

建议[2]明确要求“在目标函数中加入再调度惩罚项，避免模型过度依赖实时纠偏”。  
因此这一项是建议[2]的直接落实。

---

## 2.10 报价曲线平滑惩罚 \(C^{smooth}\)（建议[4]）

\[
C^{smooth}
=
\lambda^{smooth}\sum_{m=1}^{M-2} h_m
\tag{OBJ-9}
\]

### 经济含义
该项用于抑制报价曲线局部折点过大，避免某一报价段的微小修正通过严格单调链传导成整条曲线的大幅扭曲。

- \(h_m\) 越大，表示相邻价差变化越剧烈；
- 惩罚后，曲线仍可非线性上升，但会更平滑、更稳定。

这正对应建议[4]中的“新增平滑变量并在目标中惩罚曲线折点”。

---

# 3. 约束条件

---

## 3.1 机组启停逻辑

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

## 3.2 最小开停机时间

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
u_0=1,\quad T^{on,init}\ge UT
\tag{C5}
\]

---

## 3.3 出力上下限

### 改前
原约束为：
\[
P_{s(t)}^{min}u_t \le p_t \le P_{s(t)}^{max}u_t
\]

### 改后（建议[6]）

日前计划下界改为含安全裕量的最小出力：

\[
P_{s(t)}^{min,plan}\cdot u_t \le p_t \le P_{s(t)}^{max}\cdot u_t,\qquad \forall t
\tag{C6'}
\]

其中
\[
P_s^{min,plan}=P_s^{min}+r^{flex,down}
\]

同时以下定义参数约束**保持不变**：

\[
P_s^{min}=0.30\cdot \overline P^{rated},\qquad \forall s
\tag{C7}
\]

\[
P_s^{max}=\overline P^{rated},\qquad \forall s
\tag{C8}
\]

### 改动原因
- 来源：**建议[6]**
- 为什么这样改：让日前计划点远离最小技术出力边界，降低预测误差下贴边运行的可行性风险
- 预期效果：减少 \(C6\) 边界误触发与下行可行性冲突

---

## 3.4 爬坡约束

### 保持不变的上爬坡约束

\[
p_t-p_{t-1}\le RU\cdot u_{t-1}+P_{s(t)}^{min}\cdot v_t,\qquad \forall t
\tag{C9}
\]

### 修改后的下降爬坡约束（建议[6]）

原约束：
\[
p_{t-1}-p_t\le RD\cdot u_t+P_{s(t)}^{min}\cdot w_t
\]

修改为：

\[
p_{t-1}-p_t
\le
RD^{safe}\cdot u_t + P_{s(t)}^{min}\cdot w_t,
\qquad \forall t
\tag{C10'}
\]

其中
\[
RD^{safe}=\max(RD-\eta_{RD},0)
\]

### 改动原因
- 来源：**建议[6]**
- 为什么这样改：在计划层收紧下降爬坡，给真实执行保留缓冲
- 改了什么：不是修改机组物理爬坡能力，而是修改日前计划使用的安全下降爬坡
- 预期效果：降低 \(C10\) 在预测误差下的被动触发概率

---

## 3.5 报价曲线约束

### 3.5.1 原报价上界与非负性

原约束 \(0\le c_1^E \le \cdots \le c_M^E \le \overline c^E\) 中，  
建议[4]只要求修改“严格单调链”，因此：

- 报价非负与总上限**保持不变**
- 单调结构改写为“最小价差 + 平滑惩罚”

### 修改后约束（建议[4]）

\[
0\le c_1^E,\qquad c_M^E\le \overline c^E
\tag{C11a'}
\]

\[
c_{m+1}^E-c_m^E\ge \underline{\Delta c},
\qquad \forall m=1,\dots,M-1
\tag{C11b'}
\]

定义相邻增量变量：

\[
d_m=c_{m+1}^E-c_m^E,\qquad \forall m=1,\dots,M-1
\tag{C11c'}
\]

定义平滑惩罚辅助变量：

\[
h_m\ge d_{m+1}-d_m,\qquad \forall m=1,\dots,M-2
\tag{C11d'}
\]

\[
h_m\ge -(d_{m+1}-d_m),\qquad \forall m=1,\dots,M-2
\tag{C11e'}
\]

### 改动原因
- 来源：**建议[4]**
- 改前：\(c_1^E\le c_2^E\le\cdots\le c_M^E\) 的严格链式绑定
- 改后：以 \(\underline{\Delta c}\) 保证合规非降，以 \(h_m\) 和目标惩罚塑造平滑曲线
- 预期效果：减少局部报价修正对整条报价曲线的传导放大

---

## 3.6 固定段宽约束

以下约束**保持不变**：

\[
W_m>0,\qquad \forall m
\tag{C12}
\]

\[
\sum_{m=1}^M W_m=P_s^{max}-P_s^{min},\qquad \forall s
\tag{C12a}
\]

---

## 3.7 日前出清逻辑约束

### 改前
原模型中，完全中标判定使用 \(\hat\pi_t^{DA}\)：

\[
\hat{\pi}_t^{DA} - c_m^E \le \overline c^E z_{t,m}
\]
\[
\hat{\pi}_t^{DA} - c_m^E \ge \epsilon + (\epsilon-\overline c^E)(1-z_{t,m})
\]

### 改后（建议[1] + 建议[5]）

将用于判定的价格替换为鲁棒价格 \(\tilde\pi_t^{DA}\)：

\[
\tilde\pi_t^{DA}-c_m^E\le \overline c^E z_{t,m},
\qquad \forall t,m
\tag{C13a'}
\]

\[
\tilde\pi_t^{DA}-c_m^E
\ge
\epsilon+(\epsilon-\overline c^E)(1-z_{t,m}),
\qquad \forall t,m
\tag{C13b'}
\]

其中
\[
\tilde\pi_t^{DA}=\hat\pi_t^{DA,adj}-\kappa_{DA}
\]

### 改动原因
- 来源：**建议[1]**，并结合**建议[5]**的输入校正
- 为什么这样改：减少 \(\pi_t^{DA}\) 预测误差穿越报价阈值时引起的整段翻转
- 改了什么：不是取消二元出清结构，而是把阈值从原始点预测改为保守阈值
- 预期效果：降低 \(z,\delta,p_t^m,p_t\) 的离散跳变频率

---

## 3.8 边际段判定

以下约束**保持不变**：

\[
\delta_{t,m}\le 1-z_{t,m},\qquad \forall t,m
\tag{C14a}
\]

\[
\sum_{m=1}^{M}\delta_{t,m}\le 1,\qquad \forall t
\tag{C14b}
\]

> 说明：  
> 建议[1]未要求删除边际段结构，只要求修改日前出清阈值机制；因此这里**保持不变**。

---

## 3.9 各段中标出力与顺序约束

以下约束**保持不变**：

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

\[
z_{t,m+1}+\delta_{t,m+1}\le z_{t,m},
\qquad \forall t,\ m=1,\dots,M-1
\tag{C16}
\]

日前总出力定义仍为：

\[
p_t=P_{s(t)}^{min}\cdot u_t+\sum_{m=1}^{M}p_t^m,
\qquad \forall t
\tag{C17}
\]

> 说明：  
> 建议[6]仅要求对**计划层下界约束**加入安全裕量，并未要求修改分段出力基线结构。  
> 因此 \(p_t\) 的分段定义式 **保持不变**。  
> 计划下界的安全裕量通过 \(C6'\) 体现，而不是重写 \(C17\)。

---

## 3.10 实时出力与再调度约束（建议[2]）

这是本次改造的核心之一。

### 改前
原结构存在“在线时 \(p_t^{rt}\approx \hat p_t^{RT}\)”的硬绑定。

### 改后

#### 3.10.1 实时出力由日前计划与再调度决定

\[
p_t^{rt}=p_t+\Delta p_t^+-\Delta p_t^-,
\qquad \forall t
\tag{C17b-1'}
\]

#### 3.10.2 再调度非负性

\[
\Delta p_t^+\ge 0,\qquad \Delta p_t^-\ge 0,\qquad \forall t
\tag{C17b-2'}
\]

#### 3.10.3 实时再调度幅度受爬坡能力约束

\[
\Delta p_t^+ \le RU,\qquad \forall t
\tag{C17b-3'}
\]

\[
\Delta p_t^- \le RD,\qquad \forall t
\tag{C17b-4'}
\]

#### 3.10.4 实时出力上下限约束

\[
P_{s(t)}^{min}\cdot u_t
\le
p_t^{rt}
\le
P_{s(t)}^{max}\cdot u_t,
\qquad \forall t
\tag{C17b-5'}
\]

> 注：这里使用物理最小出力 \(P_{s(t)}^{min}\)，而不是计划下界 \(P_{s(t)}^{min,plan}\)。  
> 因为建议[6]只要求“计划层”加安全裕量，不改变实时物理可行域。

#### 3.10.5 与校正后实时出力预测的关系

建议[2]要求取消硬绑定，并未要求完全删除预测输入。  
为保留预测信息但不使其成为硬约束，引入**软参考解释**：

\[
\hat p_t^{RT,adj}
\quad \text{不再作为等式约束右端，只作为外部参考输入，不直接入硬约束}
\]

即模型中不再强制：
\[
p_t^{rt}\approx \hat p_t^{RT,adj}
\]

### 改动原因
- 来源：**建议[2]**
- 为什么这样改：把失效预测从“硬约束”改为“可通过调度能力吸收的不确定参考”
- 改了什么：由“预测决定实时出力”改为“日前计划 + 有成本的实时调节决定实时出力”
- 预期效果：显著降低 \(p_t^{rt}\)、\(Q_t^{over}\)、\(Q_t^{under}\)、\(\Pi^{RT}\)、\(R^{comp}\) 的联动失真

---

## 3.11 调频市场约束

### 3.11.1 保持不变的调频容量约束

\[
r_s^{up}+r_s^{dn}\le (P_s^{max}-P_s^{min})x_s,\qquad \forall s
\tag{C18}
\]

\[
P_s^{max}-P_s^{min}-r_s^{up}-r_s^{dn}
\ge
0.35\overline P^{rated}x_s,
\qquad \forall s
\tag{C20}
\]

\[
x_s\le u_t,\qquad \forall t\in\mathcal T_s,\forall s
\tag{C21}
\]

### 3.11.2 日前计划与调频预留的协调约束

原约束为：
\[
p_t \le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,\qquad
p_t \ge (P_{s(t)}^{min}+r_{s(t)}^{dn})u_t
\]

考虑建议[6]的计划安全下界，将下界部分同步更新为：

\[
p_t \le (P_{s(t)}^{max}-r_{s(t)}^{up})u_t,
\qquad \forall t
\tag{C19a'}
\]

\[
p_t \ge (P_{s(t)}^{min}+r_{s(t)}^{dn}+r^{flex,down})u_t,
\qquad \forall t
\tag{C19b'}
\]

### 改动原因
- 来源：**建议[6]**
- 为什么这样改：当机组既参与调频又需要保留向下调节缓冲时，仅用 \(P_{min}+r^{dn}\) 作为计划下界仍可能贴边
- 改了什么：在计划下界里叠加 \(r^{flex,down}\)
- 预期效果：避免计划点同时挤占最小出力边界与调频下调空间

---

## 3.12 调频补偿近似约束（建议[3]）

这是替换原多层二元-双线性补偿链条的约束集合。

### 3.12.1 超发/欠发电量定义

基于实时出力与日前计划差额：

\[
Q_t^{over}\ge p_t^{rt}-p_t,\qquad \forall t
\tag{C23a'}
\]

\[
Q_t^{under}\ge p_t-p_t^{rt},\qquad \forall t
\tag{C23b'}
\]

\[
Q_t^{over}\ge 0,\quad Q_t^{under}\ge 0,\qquad \forall t
\tag{C23c'}
\]

> 说明：  
> 原模型通过更多辅助二元变量精确刻画 \(Q^{over}=\max(0,p^{rt}-p)\)、\(Q^{under}=\max(0,p-p^{rt})\)。  
> 依据建议[3]，这里不再保留该长链条，而采用更稳定的线性上包络表达，并由目标函数自然压缩冗余量。

---

### 3.12.2 加权平均报价近似

依据建议[3]，不再精确追踪边际段报价，而改用平均报价近似。  
可定义为：

\[
c_t^{avg}\approx \sum_{m=1}^{M}\omega_{t,m} c_m^E
\tag{C24a'}
\]

其中 \(\omega_{t,m}\) 为基于出力段占比得到的权重，满足：

\[
\omega_{t,m}\ge 0,\qquad \sum_{m=1}^{M}\omega_{t,m}=1
\tag{C24b'}
\]

\[
\omega_{t,m}\approx \frac{p_t^m}{\sum_{j=1}^{M}p_t^j+\varepsilon_p}
\tag{C24c'}
\]

在数学表达层面，可直接将 \(c_t^{avg}\) 视为由当前分段中标结构计算出的近似均价。  
这符合建议[3]“用加权平均报价或分段平均价近似 \(c_{marginal}\)”的要求。

---

### 3.12.3 上下调补偿价差近似

\[
\psi_t^{up}\ge \min(c_t^{avg},1.2P_{base})-\hat\pi_t^{RT,adj}
\tag{C25a'}
\]

\[
\psi_t^{up}\ge 0
\tag{C25b'}
\]

\[
\psi_t^{dn}\ge \hat\pi_t^{RT,adj}-\max(c_t^{avg},0.85P_{base})
\tag{C25c'}
\]

\[
\psi_t^{dn}\ge 0
\tag{C25d'}
\]

> 说明：  
> 建议[3]要求保留规则口径中的“上调/下调方向、价格帽/底”，因此这里保留：
> - 上调价格帽：\(1.2P_{base}\)
> - 下调价格底：\(0.85P_{base}\)

---

### 3.12.4 分段线性补偿函数

对每个时段 \(t\)，构造上调补偿函数 \(R_t^{comp,up}\) 关于 \(Q_t^{over}\) 的分段线性近似：

\[
Q_t^{over}
=
\sum_{\ell=0}^{L_{up}}\alpha_{t,\ell}^{up}\bar Q_{t,\ell}^{up},
\qquad
\sum_{\ell=0}^{L_{up}}\alpha_{t,\ell}^{up}=1,
\qquad
\alpha_{t,\ell}^{up}\ge 0
\tag{C26a'}
\]

\[
R_t^{comp,up}
=
\sum_{\ell=0}^{L_{up}}\alpha_{t,\ell}^{up}\bar R_{t,\ell}^{up}
\tag{C26b'}
\]

其中折点收益满足：

\[
\bar R_{t,\ell}^{up}=\bar Q_{t,\ell}^{up}\cdot \psi_t^{up}
\tag{C26c'}
\]

同理，下调补偿函数为：

\[
Q_t^{under}
=
\sum_{\ell=0}^{L_{dn}}\alpha_{t,\ell}^{dn}\bar Q_{t,\ell}^{dn},
\qquad
\sum_{\ell=0}^{L_{dn}}\alpha_{t,\ell}^{dn}=1,
\qquad
\alpha_{t,\ell}^{dn}\ge 0
\tag{C27a'}
\]

\[
R_t^{comp,dn}
=
\sum_{\ell=0}^{L_{dn}}\alpha_{t,\ell}^{dn}\bar R_{t,\ell}^{dn}
\tag{C27b'}
\]

\[
\bar R_{t,\ell}^{dn}=\bar Q_{t,\ell}^{dn}\cdot \psi_t^{dn}
\tag{C27c'}
\]

> 说明：  
> 这是建议[3]中“用 PWL 或 SOS2 构造 \(R_{comp}^{up/down}\)”的自然语言与数学表达。  
> 原先的 `phi_price / y_up / y_dn / w_comp_* / addQConstr` 链条在改进后被上述分段线性近似替代。

### 改动原因
- 来源：**建议[3]**
- 为什么这样改：减少补偿收益对 \(p_t^{rt}\)、\(\pi_t^{RT}\) 与边际段识别误差的放大
- 改了什么：保留补偿方向和价差规则，但用平均报价和 PWL 近似替代多层二元与双线性乘积
- 预期效果：补偿收益更稳定，求解更稳健

---

## 3.13 变量域

原变量域基础上新增变量域如下：

### 保持不变

\[
u_t,v_t,w_t,x_s,z_{t,m},\delta_{t,m}\in\{0,1\}
\tag{C22a}
\]

### 新增连续变量非负性

\[
p_t^{rt},\Delta p_t^+,\Delta p_t^-,
d_m,h_m,
c_t^{avg},
Q_t^{over},Q_t^{under},
\psi_t^{up},\psi_t^{dn},
R_t^{comp,up},R_t^{comp,dn},
\alpha_{t,\ell}^{up},\alpha_{t,\ell}^{dn}
\ge 0
\tag{C22b'}
\]

并有：

\[
\sum_{\ell=0}^{L_{up}}\alpha_{t,\ell}^{up}=1,\qquad
\sum_{\ell=0}^{L_{dn}}\alpha_{t,\ell}^{dn}=1
\tag{C22c'}
\]

---

# 4. 改进后的完整模型汇总

综合上述，改进后的优化模型为：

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
-C^{redis}
-C^{smooth}
\]

其中：

\[
\Pi^{DA}=\sum_t \hat\pi_t^{DA,adj}p_t\Delta t
\]

\[
\Pi^{RT}=\sum_t \hat\pi_t^{RT,adj}(p_t^{rt}-p_t)\Delta t
\]

\[
\Pi^{FR}=\sum_s x_s\hat f_s^{FR}\hat D_s^R\hat K_s
\]

\[
\Pi^{comp}=\sum_t (R_t^{comp,up}+R_t^{comp,dn})
\]

\[
C^{gen}
=
\sum_t
\left(
MC_1P_{s(t)}^{min}u_t+\sum_m MC_m p_t^m + MC^{redis}(\Delta p_t^++\Delta p_t^-)
\right)\Delta t
\]

\[
C^{start}=C^{SU}\sum_t v_t
\]

\[
C^{NL,total}=C^{NL}\sum_t u_t
\]

\[
C^{redis}=\lambda^{redis}\sum_t(\Delta p_t^++\Delta p_t^-)\Delta t
\]

\[
C^{smooth}=\lambda^{smooth}\sum_{m=1}^{M-2}h_m
\]

满足全部约束：

- 启停逻辑 \(C1\)–\(C5\)
- 出力上下界 \(C6'\), \(C7\), \(C8\)
- 爬坡约束 \(C9\), \(C10'\)
- 报价曲线约束 \(C11a'\)–\(C11e'\)
- 固定段宽约束 \(C12\), \(C12a\)
- 鲁棒出清逻辑 \(C13a'\), \(C13b'\)
- 边际段判定 \(C14a\), \(C14b\)
- 分段出力与顺序约束 \(C15a\)–\(C17\)
- 实时出力与再调度约束 \(C17b\text{-}1' \sim C17b\text{-}5'\)
- 调频市场约束 \(C18\), \(C19a'\), \(C19b'\), \(C20\), \(C21\)
- 调频补偿近似约束 \(C23a' \sim C27c'\)
- 变量域约束 \(C22a, C22b', C22c'\)

---

# 5. 与原模型的差异对比说明

下面按建议编号逐项说明“改动前—改动后—原因—预期效果”。

---

## 建议[1]：日前出清逻辑改为带安全边际的鲁棒出清机制

### 改动前
出清判定直接使用原始点预测 \(\hat\pi_t^{DA}\)：

\[
\hat{\pi}_t^{DA} - c_m^E \le \overline c^E z_{t,m}
\]
\[
\hat{\pi}_t^{DA} - c_m^E \ge \epsilon + (\epsilon-\overline c^E)(1-z_{t,m})
\]

### 改动后
出清判定改为使用鲁棒价格：

\[
\tilde\pi_t^{DA}=\hat\pi_t^{DA,adj}-\kappa_{DA}
\]

\[
\tilde\pi_t^{DA}-c_m^E\le \overline c^E z_{t,m}
\]
\[
\tilde\pi_t^{DA}-c_m^E\ge \epsilon+(\epsilon-\overline c^E)(1-z_{t,m})
\]

### 保持不变
- 二元出清变量 \(z_{t,m}\)
- 边际段变量 \(\delta_{t,m}\)
- 分段中标逻辑与顺序逻辑

### 因果逻辑
- **为什么这样改**：\(\pi^{DA}\) 预测误差大，原硬阈值导致“穿阈值即整段翻转”
- **改了什么**：不是改市场机制，而是把模型内部用于判定的阈值做保守化
- **预期效果**：降低 \(z,\delta,p_t\) 跳变，提升出清稳定性

---

## 建议[2]：取消 \(p_t^{rt}\approx \hat p_t^{RT}\) 的硬绑定，改为“日前计划 + 再调度”结构

### 改动前
实时出力被错误预测硬绑定：

\[
p_t^{rt}\approx \hat p_t^{RT}
\]

### 改动后
实时出力由日前计划和再调度决定：

\[
p_t^{rt}=p_t+\Delta p_t^+-\Delta p_t^-
\]

并满足：

\[
\Delta p_t^+\le RU,\qquad \Delta p_t^-\le RD
\]

\[
P_{s(t)}^{min}u_t\le p_t^{rt}\le P_{s(t)}^{max}u_t
\]

目标函数新增：

\[
C^{redis}=\lambda^{redis}\sum_t(\Delta p_t^++\Delta p_t^-)\Delta t
\]

### 保持不变
- 日前计划变量 \(p_t\)
- 机组启停和物理上下界主框架
- 实时偏差结算项的市场口径

### 因果逻辑
- **为什么这样改**：\(\hat p_t^{RT}\) 已被诊断为失效，不能继续作为等式约束右端
- **改了什么**：把预测值从“硬执行值”降级为“外部参考信息”
- **预期效果**：收益与成本计算更贴近可执行调度逻辑，降低利润失真

---

## 建议[3]：调频补偿模块改为分段线性近似链条

### 改动前
原模型通过：
- \(Q^{over}/Q^{under}\)
- \(phi\_price\)
- \(c\_cap\_up/c\_floor\_dn\)
- 多个二元变量
- 双线性约束 \(R=Q\times spread\)

构成长链条。

### 改动后
采用：
1. 基于 \(p_t^{rt}-p_t\) 的超发/欠发电量
2. 以 \(c_t^{avg}\) 近似边际报价
3. 保留价格帽/底规则
4. 用 PWL / SOS2 近似 \(R_t^{comp,up}\)、\(R_t^{comp,dn}\)

### 保持不变
- 上调/下调补偿方向
- 基准电价帽/底：
  - 上调 \(1.2P_{base}\)
  - 下调 \(0.85P_{base}\)

### 因果逻辑
- **为什么这样改**：原多层二元与双线性链条是误差放大器
- **改了什么**：牺牲局部逐边际段精度，换取整体稳定性
- **预期效果**：补偿收益波动下降，模型求解更稳健

---

## 建议[4]：严格单调报价改为柔性单调曲线

### 改动前
严格链式约束：

\[
c_1^E\le c_2^E\le \cdots \le c_M^E
\]

### 改动后
改为：

\[
c_{m+1}^E-c_m^E\ge \underline{\Delta c}
\]

并定义：

\[
d_m=c_{m+1}^E-c_m^E
\]

\[
h_m\ge d_{m+1}-d_m,\qquad h_m\ge -(d_{m+1}-d_m)
\]

目标函数新增：

\[
C^{smooth}=\lambda^{smooth}\sum_m h_m
\]

### 保持不变
- 报价非负性
- 报价上限 \(\overline c^E\)

### 因果逻辑
- **为什么这样改**：原链式单调会把局部修正传导成整条曲线偏移
- **改了什么**：从“靠硬约束锁形状”改成“靠最小价差+平滑惩罚塑形状”
- **预期效果**：报价曲线更柔性，跨场景变化幅度更小

---

## 建议[5]：统一实施滚动偏差校正与输入安全边际

### 改动前
直接使用原始输入：

\[
\hat\pi_t^{DA},\ \hat\pi_t^{RT},\ \hat p_t^{RT}
\]

### 改动后
统一改为：

\[
\hat\pi_t^{DA,adj}=\hat\pi_t^{DA}-b_{DA}-q_{DA}
\]

\[
\hat\pi_t^{RT,adj}=\hat\pi_t^{RT}-b_{RT}
\]

\[
\hat p_t^{RT,adj}=\hat p_t^{RT}-b_p
\]

### 保持不变
- 预测输入的“点预测”形式并未被取消
- 只是先做偏差校正再入模

### 因果逻辑
- **为什么这样改**：系统偏差和厚尾误差若不先处理，会同时污染收益项和阈值约束
- **改了什么**：在输入层做低成本稳健化处理
- **预期效果**：降低全局敏感性，为B类结构改造提供更稳定输入

---

## 建议[6]：最小出力与下降爬坡加入小幅安全裕量

### 改动前
\[
p_t\ge P_{min}u_t
\]
\[
p_{t-1}-p_t\le RD\cdot u_t+P_{min}w_t
\]

### 改动后
\[
p_t\ge (P_{min}+r^{flex,down})u_t
\]

\[
p_{t-1}-p_t\le (RD-\eta_{RD})u_t+P_{min}w_t
\]

并在与调频下调预留耦合时同步改为：

\[
p_t\ge (P_{min}+r^{dn}+r^{flex,down})u_t
\]

### 保持不变
- 机组物理最小出力定义
- 上爬坡约束
- 物理实时运行域

### 因果逻辑
- **为什么这样改**：计划点贴近最小出力和下行爬坡边界时，轻微误差就会引发可行性问题
- **改了什么**：仅把计划层边界向内收缩一点
- **预期效果**：提高真实运行的缓冲空间，降低边界误触发频率

---

# 6. 说明：未改动部分

根据“最小改动原则”，以下部分**明确保持不变**：

1. **机组启停逻辑** \(C1\)–\(C5\) 保持不变  
2. **最小开停机时间结构** 保持不变  
3. **报价分段宽度 \(W_m\) 的固定输入结构** 保持不变  
4. **边际段变量 \(\delta_{t,m}\) 及其顺序约束** 保持不变  
5. **调频参与二元变量 \(x_s\)、调频上/下预留容量变量 \(r_s^{up},r_s^{dn}\)** 保持不变  
6. **调频里程收益 \(\Pi^{FR}\)** 的市场收益结构保持不变  
7. **启动费用、空载费用** 的计量结构保持不变  
8. **预测值输入仍保持单点预测形式**，只是按建议[5]先做偏差校正，并按建议[1]对日前出清判定加入安全边际；未改成完整随机规划情景树

---

如果你需要，我下一步可以把上述内容进一步整理成一版更适合直接写入报告/论文的格式，即：

1. **“改进后模型正式版”**（可直接放正文）  
2. **“原模型 vs 改进模型 对照表”**（表格化）  
3. **“仅列出最终可执行数学模型，不带解释”**（便于提交）