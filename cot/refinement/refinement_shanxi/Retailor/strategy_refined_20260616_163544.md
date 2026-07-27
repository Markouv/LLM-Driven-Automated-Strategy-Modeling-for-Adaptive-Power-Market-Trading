以下给出**基于建议[1]~[4]逐条落实后的完整优化模型**。  
我将严格遵循“**精确对应、最小改动、可追溯**”原则：

- **仅修改建议中明确要求修改的部分**
- **未被建议要求改动的部分，明确标注“保持不变”**
- **每一处改动均标注来源建议编号**
- **保留原策略的价格输入形式为单点预测**
- **在负荷侧，按照建议要求，从原始单点预测改为“偏差校正 + 区间鲁棒 + 滚动优化”的使用方式**

---

# 一、改进后的完整优化模型

---

## 1. 符号定义

## 1.1 集合与下标

**保持不变**

- \(d \in D\)：日期集合（本模型针对特定日期 \(d\)）
- \(t \in T\)：时段集合，\(T=\{1,2,\dots,96\}\)
- \(s \in S\)：申报分段集合，\(S=\{1,2\}\)

---

## 1.2 已知参数（输入数据）

### 1.2.1 原有价格类参数

**保持不变**

- \(P^{LT}_{d,t}\)：旬度中长期市场出清价格，单位：元/MWh  
- \(P^{DA}_{d,t}\)：日前现货市场预测价格，单位：元/MWh
- \(P^{bid,max}_{d,t},P^{bid,min}_{d,t}\)：申报价格上下限，单位：元/MWh

---

### 1.2.2 原有负荷输入参数的调整定义

#### 改动1：原始负荷预测不再直接进入约束，而先做偏差校正  
**来源：建议[1]**

新增：

- \(\hat Q_{d,t}\)：原始负荷点预测值（即原 `forecast_load`）
- \(b\)：负荷系统性偏差校正值，推荐 \(b=24.16\)，保守时可取 \(27.32\)

定义校正后负荷基准：

\[
\tilde Q_{d,t}=\hat Q_{d,t}+b
\]

含义：  
原模型中直接使用负荷点预测作为考核与上界基准；改进后先将其上移，以修正系统性低估。

---

#### 改动2：引入负荷不确定区间  
**来源：建议[4]**

新增：

- \(e^{L}\)：负荷误差下界，推荐 \(e^{L}=-27.32\)；更保守时可取 \(-65.30\)
- \(e^{U}\)：负荷误差上界，推荐 \(e^{U}=30.66\)

定义鲁棒负荷区间端点：

\[
Q^{L}_{d,t}=\hat Q_{d,t}+e^{L}
\]
\[
Q^{U}_{d,t}=\hat Q_{d,t}+e^{U}
\]

并要求：

\[
Q_{d,t}\in[Q^{L}_{d,t},Q^{U}_{d,t}]
\]

说明：  
建议[4]给出的鲁棒 counterpart 是基于原始预测 \(\hat Q_{d,t}\) 构造区间，因此此处严格按建议执行，不额外改成基于 \(\tilde Q_{d,t}\) 构造区间。

---

### 1.2.3 原有上界参数的重定义

#### 改动3：申报上界改为基于校正后负荷基准的更高安全系数  
**来源：建议[2]**

新增：

- \(\beta\)：申报上界放大系数，推荐 \(\beta=1.30\)，可选范围 \([1.28,1.35]\)

定义：

\[
Q^{bid,max}_{d,t}=\beta \tilde Q_{d,t}
\]

说明：  
原模型中的 \(Q^{bid,max}_{d,t}\) 作为外部输入；若未单独给定，则按建议[2]改为上述默认定义。  
若业务侧已显式给出时段上界，则该显式上界**保持不变**。

---

### 1.2.4 原有考核阈值参数的重标定

#### 改动4：四类阈值参数重标定  
**来源：建议[2]**

原模型隐含阈值：

- 申报缺额阈值：\(0.30\)
- 申报超额阈值：\(1.08\)
- 曲线低偏差阈值：\(0.80\)
- 曲线高偏差阈值：\(1.15\)

根据建议[2]，重新参数化为：

- \(\theta^- = 0.33\)：申报缺额触发比例
- \(\theta^+ = 1.05\)：申报超额触发比例
- \(\gamma^- = 0.24\)：负偏差补足比例参数，对应净合约下限 \(0.6+\gamma^-=0.84\)
- \(\gamma^+ = 0.50\)：正偏差上浮比例参数，对应净合约上限 \(0.6+\gamma^+=1.10\)

因此：

- 缺额触发线由 \(0.30Q\) 改为 \(\theta^- Q=0.33Q\)
- 超额触发线由 \(1.08Q\) 改为 \(\theta^+ Q=1.05Q\)
- 净合约低偏差触发线由 \(0.80Q\) 改为 \((0.6+\gamma^-)Q=0.84Q\)
- 净合约高偏差触发线由 \(1.15Q\) 改为 \((0.6+\gamma^+)Q=1.10Q\)

---

### 1.2.5 软约束与分层惩罚参数

#### 改动5：新增软带宽和软惩罚系数  
**来源：建议[3]**

新增：

- \(\rho_{def}=0.03\)：缺额软带比例
- \(\rho_{exc}=0.03\)：超额软带比例  
- \(\rho_{dev-}=0.03\)：负偏差软带比例
- \(\rho_{dev+}=0.03\)：正偏差软带比例

新增软惩罚系数：

- \(\kappa^{def,soft}=0.75\)，\(\kappa^{def,hard}=1.50\)
- \(\kappa^{exc,soft}=0.60\)，\(\kappa^{exc,hard}=1.20\)
- \(\kappa^{dev-,soft}=0.55\)，\(\kappa^{dev-,hard}=1.10\)
- \(\kappa^{dev+,soft}=0.45\)，\(\kappa^{dev+,hard}=0.90\)

其中：

\[
\kappa^{soft}<\kappa^{hard}
\]

说明：  
建议[3]仅明确给出了 `def` 和 `dev-` 的推荐软惩罚系数，以及其余 soft 系数按原系数 40%~60% 取值。故这里严格在该范围内设置：
- \(0.60 = 1.20 \times 50\%\)
- \(0.45 = 0.90 \times 50\%\)

---

### 1.2.6 方向性价差系数

**由原目标函数保持不变，仅写成便于表达的形式**

定义：

\[
\Delta^+_{d,t}=\max(P^{LT}_{d,t}-P^{DA}_{d,t},0)
\]
\[
\Delta^-_{d,t}=\max(P^{DA}_{d,t}-P^{LT}_{d,t},0)
\]

则有：

\[
P^{LT}_{d,t}-P^{DA}_{d,t}=\Delta^+_{d,t}-\Delta^-_{d,t}
\]

---

## 1.3 决策变量

### 1.3.1 原有决策变量

**保持不变**

- \(Q^{bid}_{d,t,s}\)：第 \(s\) 段申报电量
- \(P^{bid}_{d,t,s}\)：第 \(s\) 段申报价格
- \(x_{d,t,s}\in\{0,1\}\)：第 \(s\) 段是否成交
- \(Q^{clear}_{d,t,s}\)：第 \(s\) 段成交电量
- \(Q^{LT,bid}_{d,t}\)：旬度中长期总申报电量
- \(Q^{LT,clear}_{d,t}\)：旬度中长期总成交电量
- \(Q^{net}_{d,t}\)：净合约电量

---

### 1.3.2 偏差变量的分层拆分

#### 改动6：四类偏差变量由单层改为“soft + hard”两层  
**来源：建议[3]**

新增：

- \(Q^{def,soft}_{d,t}\ge 0\)，\(Q^{def,hard}_{d,t}\ge 0\)
- \(Q^{exc,soft}_{d,t}\ge 0\)，\(Q^{exc,hard}_{d,t}\ge 0\)
- \(Q^{dev-,soft}_{d,t}\ge 0\)，\(Q^{dev-,hard}_{d,t}\ge 0\)
- \(Q^{dev+,soft}_{d,t}\ge 0\)，\(Q^{dev+,hard}_{d,t}\ge 0\)

并定义总偏差量：

\[
Q^{def}_{d,t}=Q^{def,soft}_{d,t}+Q^{def,hard}_{d,t}
\]
\[
Q^{exc}_{d,t}=Q^{exc,soft}_{d,t}+Q^{exc,hard}_{d,t}
\]
\[
Q^{dev-}_{d,t}=Q^{dev-,soft}_{d,t}+Q^{dev-,hard}_{d,t}
\]
\[
Q^{dev+}_{d,t}=Q^{dev+,soft}_{d,t}+Q^{dev+,hard}_{d,t}
\]

---

## 1.4 滚动优化相关定义

#### 改动7：引入滚动决策时域  
**来源：建议[4]**

新增：

- \(\tau\)：当前滚动重优化时点
- \(T(\tau)=\{\tau,\tau+1,\dots,96\}\)：从当前时点到日终的剩余决策时段集合

执行规则：  
在每个滚动时点 \(\tau\)，仅对 \(t\in T(\tau)\) 的变量重新优化；  
对已执行时段 \(t<\tau\)，申报与成交结果视为已固定，**保持不变**。

---

# 二、更新后的约束条件集合

---

## 2.1 申报规则约束

### 2.1.1 两段电量相等约束

**保持不变**

\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2},\quad \forall t
\]

---

### 2.1.2 总申报电量定义

**保持不变**

\[
Q^{LT,bid}_{d,t}=\sum_{s\in S}Q^{bid}_{d,t,s}=2Q^{bid}_{d,t,1},\quad \forall t
\]

---

### 2.1.3 申报价格限价约束

**保持不变**

\[
P^{bid,min}_{d,t}\le P^{bid}_{d,t,s}\le P^{bid,max}_{d,t},\quad \forall t,s
\]

---

### 2.1.4 申报电量上界约束

#### 改动8：上界替换为基于校正后负荷的重标定上界  
**来源：建议[1] + 建议[2]**

原约束：

\[
0\le Q^{LT,bid}_{d,t}\le Q^{bid,max}_{d,t}
\]

改进后写为：

\[
0\le Q^{LT,bid}_{d,t}\le \beta \tilde Q_{d,t},\quad \forall t
\]

其中

\[
\tilde Q_{d,t}=\hat Q_{d,t}+b
\]

若业务侧已外部给定更严格的上界，则取两者中的可执行上界；除此之外，原逻辑**保持不变**。

---

## 2.2 市场出清逻辑

**保持不变**

- 成交判定仍由已知 \(P^{LT}_{d,t}\) 控制
- 买入方向下：
  - 想成交时，报价高于出清价
  - 不想成交时，报价低于出清价

约束保持为：

\[
Q^{clear}_{d,t,s}=x_{d,t,s}\cdot Q^{bid}_{d,t,s},\quad \forall t,s
\]

\[
Q^{LT,clear}_{d,t}=\sum_{s\in S}Q^{clear}_{d,t,s},\quad \forall t
\]

\[
x_{d,t,s}=1 \Rightarrow P^{bid}_{d,t,s}\ge P^{LT}_{d,t}+\epsilon
\]

\[
x_{d,t,s}=0 \Rightarrow P^{bid}_{d,t,s}\le P^{LT}_{d,t}-\epsilon
\]

---

## 2.3 净合约电量定义

**保持不变**

原模型中旬度以上中长期合约电量定义为 \(0.6\) 倍实际/基准负荷。  
在预测执行模型中，为了与改进建议一致并使约束可执行，净合约考核中的额外部分仍通过参数 \(0.6\) 体现在阈值结构中，不额外改动市场持仓计算逻辑。

因此净成交持仓定义保持：

\[
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clear}_{d,t}
\]

若在预测求解阶段 \(Q^{above}_{d,t}\) 仍按业务规则给定，则**保持不变**。  
同时，在曲线偏差触发约束中，按建议[4]直接使用其鲁棒 counterpart，不再额外改写该部分结构。

---

## 2.4 四类考核触发约束：由“确定性硬阈值”改为“鲁棒输入 + 软硬分层”

这是本次改造的核心部分。

---

### 2.4.1 缺额电量约束

#### 改动9：由原始确定性约束改为鲁棒 counterpart  
**来源：建议[4]**

原约束：

\[
Q^{def}_{d,t}=\max(0,0.3Q^{actual}_{d,t}-Q^{LT,bid}_{d,t})
\]

在预测执行场景中，其思想已转为“以预测负荷为基准”。  
改进后，按建议[1][2][4]：

- 不再直接使用原始 \(\hat Q_{d,t}\)
- 触发比例改为 \(\theta^-=0.33\)
- 鲁棒上界场景取 \(Q^U_{d,t}\)

因此总缺额量满足：

\[
Q^{def}_{d,t}\ge \theta^- Q^U_{d,t}-Q^{LT,bid}_{d,t},\quad \forall t
\]
\[
Q^{def}_{d,t}\ge 0,\quad \forall t
\]

其中

\[
Q^{def}_{d,t}=Q^{def,soft}_{d,t}+Q^{def,hard}_{d,t}
\]

#### 改动10：增加缺额软带约束  
**来源：建议[3]**

\[
0\le Q^{def,soft}_{d,t}\le \rho_{def}\tilde Q_{d,t},\quad \forall t
\]

\[
Q^{def,hard}_{d,t}\ge 0,\quad \forall t
\]

这意味着：
- 轻微缺额优先落入 soft 层
- 超出 soft 带后的部分进入 hard 层并承受更高惩罚

---

### 2.4.2 超额电量约束

#### 改动11：由原始确定性约束改为鲁棒 counterpart  
**来源：建议[4]**

原约束：

\[
Q^{excess}_{d,t}=\max(0,Q^{LT,bid}_{d,t}-1.08Q^{actual}_{d,t})
\]

改进后：

- 阈值比例改为 \(\theta^+=1.05\)
- 超额风险在低负荷场景更容易发生，因此采用鲁棒下界 \(Q^L_{d,t}\)

约束为：

\[
Q^{exc}_{d,t}\ge Q^{LT,bid}_{d,t}-\theta^+ Q^L_{d,t},\quad \forall t
\]
\[
Q^{exc}_{d,t}\ge 0,\quad \forall t
\]

并分层：

\[
Q^{exc}_{d,t}=Q^{exc,soft}_{d,t}+Q^{exc,hard}_{d,t}
\]

#### 改动12：增加超额软带约束  
**来源：建议[3]**

\[
0\le Q^{exc,soft}_{d,t}\le \rho_{exc}\tilde Q_{d,t},\quad \forall t
\]

\[
Q^{exc,hard}_{d,t}\ge 0,\quad \forall t
\]

---

### 2.4.3 负偏差电量约束

#### 改动13：由原始确定性约束改为鲁棒 counterpart  
**来源：建议[4]**

原模型低偏差逻辑实质为：

\[
Q^{dev,low}_{d,t}=\max(0,0.8Q-Q^{net})
\]

建议[2]将 \(\gamma^-\) 从 \(0.20\) 提高到 \(0.24\)，结合原有 \(Q^{above}\approx 0.6Q\) 的结构，其净合约下限变为：

\[
(0.6+\gamma^-)Q = 0.84Q
\]

建议[4]给出的鲁棒 counterpart 写法为：

\[
Q^{dev-}_{d,t}\ge \gamma^- Q^U_{d,t}-Q^{LT,clear}_{d,t}
\]

故严格按建议执行：

\[
Q^{dev-}_{d,t}\ge \gamma^- Q^U_{d,t}-Q^{LT,clear}_{d,t},\quad \forall t
\]
\[
Q^{dev-}_{d,t}\ge 0,\quad \forall t
\]

并分层：

\[
Q^{dev-}_{d,t}=Q^{dev-,soft}_{d,t}+Q^{dev-,hard}_{d,t}
\]

#### 改动14：增加负偏差软带约束  
**来源：建议[3]**

\[
0\le Q^{dev-,soft}_{d,t}\le \rho_{dev-}\tilde Q_{d,t},\quad \forall t
\]

\[
Q^{dev-,hard}_{d,t}\ge 0,\quad \forall t
\]

---

### 2.4.4 正偏差电量约束

#### 改动15：由原始确定性约束改为鲁棒 counterpart  
**来源：建议[4]**

原模型高偏差逻辑实质为：

\[
Q^{dev,high}_{d,t}=\max(0,Q^{net}-1.15Q)
\]

建议[2]将 \(\gamma^+\) 从 \(0.55\) 调整为 \(0.50\)，因此净合约上限变为：

\[
(0.6+\gamma^+)Q = 1.10Q
\]

严格按建议[4]的 counterpart：

\[
Q^{dev+}_{d,t}\ge Q^{LT,clear}_{d,t}-\gamma^+ Q^L_{d,t},\quad \forall t
\]
\[
Q^{dev+}_{d,t}\ge 0,\quad \forall t
\]

并分层：

\[
Q^{dev+}_{d,t}=Q^{dev+,soft}_{d,t}+Q^{dev+,hard}_{d,t}
\]

#### 改动16：增加正偏差软带约束  
**来源：建议[3]**

\[
0\le Q^{dev+,soft}_{d,t}\le \rho_{dev+}\tilde Q_{d,t},\quad \forall t
\]

\[
Q^{dev+,hard}_{d,t}\ge 0,\quad \forall t
\]

---

## 2.5 滚动优化约束

#### 改动17：加入滚动重优化机制  
**来源：建议[4]**

在滚动时点 \(\tau\) 上，模型仅对剩余时段 \(t\in T(\tau)\) 优化：

\[
t\in T(\tau)=\{\tau,\tau+1,\dots,96\}
\]

对已执行时段 \(t<\tau\)：

- 申报电量、申报价格、成交状态、成交电量视为既定
- 不再作为决策变量重新优化

即：

\[
Q^{bid}_{d,t,s}= \bar Q^{bid}_{d,t,s},\quad \forall t<\tau,s
\]
\[
P^{bid}_{d,t,s}= \bar P^{bid}_{d,t,s},\quad \forall t<\tau,s
\]
\[
x_{d,t,s}= \bar x_{d,t,s},\quad \forall t<\tau,s
\]
\[
Q^{clear}_{d,t,s}= \bar Q^{clear}_{d,t,s},\quad \forall t<\tau,s
\]

其中横线表示历史已执行值。

---

# 三、更新后的目标函数

---

## 3.1 中长期与现货价差项

**保持不变**

\[
C_{spread}=\sum_{t\in T(\tau)}(P^{LT}_{d,t}-P^{DA}_{d,t})Q^{LT,clear}_{d,t}
\]

---

## 3.2 缺额罚项：改为软硬分层惩罚

#### 改动18  
**来源：建议[3]**

原项：

\[
C_{deficit}=\sum_t \max\bigl(0,1.5(P^{LT}_{d,t}-P^{DA}_{d,t})Q^{def}_{d,t}\bigr)
\]

改进后：

\[
C_{def}=\sum_{t\in T(\tau)} \Delta^+_{d,t}
\left(
\kappa^{def,soft}Q^{def,soft}_{d,t}
+
\kappa^{def,hard}Q^{def,hard}_{d,t}
\right)
\]

其中推荐：

\[
\kappa^{def,soft}=0.75,\qquad \kappa^{def,hard}=1.50
\]

---

## 3.3 超额罚项：改为软硬分层惩罚

#### 改动19  
**来源：建议[3]**

原项：

\[
C_{excess}=\sum_t \max\bigl(0,1.2(P^{DA}_{d,t}-P^{LT}_{d,t})Q^{excess}_{d,t}\bigr)
\]

改进后：

\[
C_{exc}=\sum_{t\in T(\tau)} \Delta^-_{d,t}
\left(
\kappa^{exc,soft}Q^{exc,soft}_{d,t}
+
\kappa^{exc,hard}Q^{exc,hard}_{d,t}
\right)
\]

其中推荐：

\[
\kappa^{exc,soft}=0.60,\qquad \kappa^{exc,hard}=1.20
\]

---

## 3.4 负偏差罚项：改为软硬分层惩罚

#### 改动20  
**来源：建议[3]**

原项：

\[
C_{dev,low}=\sum_t \max\bigl(0,1.1(P^{LT}_{d,t}-P^{DA}_{d,t})Q^{dev,low}_{d,t}\bigr)
\]

改进后：

\[
C_{dev-}=\sum_{t\in T(\tau)} \Delta^+_{d,t}
\left(
\kappa^{dev-,soft}Q^{dev-,soft}_{d,t}
+
\kappa^{dev-,hard}Q^{dev-,hard}_{d,t}
\right)
\]

其中推荐：

\[
\kappa^{dev-,soft}=0.55,\qquad \kappa^{dev-,hard}=1.10
\]

---

## 3.5 正偏差罚项：改为软硬分层惩罚

#### 改动21  
**来源：建议[3]**

原项：

\[
C_{dev,high}=\sum_t \max\bigl(0,0.9(P^{DA}_{d,t}-P^{LT}_{d,t})Q^{dev,high}_{d,t}\bigr)
\]

改进后：

\[
C_{dev+}=\sum_{t\in T(\tau)} \Delta^-_{d,t}
\left(
\kappa^{dev+,soft}Q^{dev+,soft}_{d,t}
+
\kappa^{dev+,hard}Q^{dev+,hard}_{d,t}
\right)
\]

其中推荐：

\[
\kappa^{dev+,soft}=0.45,\qquad \kappa^{dev+,hard}=0.90
\]

---

## 3.6 综合目标函数

#### 改动22：总目标函数更新为“原套利项 + 四类分层偏差罚项”  
**来源：建议[3] + 建议[4]**

\[
\min Z(\tau)=C_{spread}+C_{def}+C_{exc}+C_{dev-}+C_{dev+}
\]

展开为：

\[
\begin{aligned}
\min \sum_{t\in T(\tau)} \Big[ \,
& (P^{LT}_{d,t}-P^{DA}_{d,t})Q^{LT,clear}_{d,t} \\
& + \Delta^+_{d,t}\big(\kappa^{def,soft}Q^{def,soft}_{d,t}+\kappa^{def,hard}Q^{def,hard}_{d,t}\big) \\
& + \Delta^-_{d,t}\big(\kappa^{exc,soft}Q^{exc,soft}_{d,t}+\kappa^{exc,hard}Q^{exc,hard}_{d,t}\big) \\
& + \Delta^+_{d,t}\big(\kappa^{dev-,soft}Q^{dev-,soft}_{d,t}+\kappa^{dev-,hard}Q^{dev-,hard}_{d,t}\big) \\
& + \Delta^-_{d,t}\big(\kappa^{dev+,soft}Q^{dev+,soft}_{d,t}+\kappa^{dev+,hard}Q^{dev+,hard}_{d,t}\big)
\,\Big]
\end{aligned}
\]

---

# 四、改进后的完整决策执行逻辑

---

## 4.1 每个滚动时点的输入更新

#### 改动23  
**来源：建议[1] + 建议[4]**

在每个滚动时点 \(\tau\)，先读取剩余时段 \(t\in T(\tau)\) 的：

- 原始负荷预测 \(\hat Q_{d,t}\)
- 中长期价格预测/已知值 \(P^{LT}_{d,t}\)
- 日前现货价格预测 \(P^{DA}_{d,t}\)

然后按以下顺序处理负荷输入：

1. **偏差校正**
\[
\tilde Q_{d,t}=\hat Q_{d,t}+b
\]

2. **构造鲁棒区间**
\[
Q^L_{d,t}=\hat Q_{d,t}+e^L,\qquad Q^U_{d,t}=\hat Q_{d,t}+e^U
\]

3. **构造申报上界**
\[
Q^{bid,max}_{d,t}=\beta \tilde Q_{d,t}
\]

---

## 4.2 对剩余时段求解优化模型

#### 改动24  
**来源：建议[4]**

在时点 \(\tau\)，求解上述目标函数与约束，仅优化 \(t\in T(\tau)\) 的决策变量。  
已执行时段固定不变。

---

## 4.3 申报价格输出逻辑

**保持不变**

对每个 \(t\in T(\tau)\)、\(s\in S\)：

- 若 \(x_{d,t,s}=1\)，则
\[
P^{bid}_{d,t,s}=P^{bid,max}_{d,t}
\]

- 若 \(x_{d,t,s}=0\)，则
\[
P^{bid}_{d,t,s}=P^{bid,min}_{d,t}
\]

原因保持不变：  
在已知中长期出清价的“上帝视角”框架下，买入申报若希望成交，则报顶价最稳妥；若不希望成交，则报底价最稳妥。

---

## 4.4 申报电量输出逻辑

#### 改动25  
**来源：建议[1][2][3][4]共同作用下的结果表达**

对每个 \(t\in T(\tau)\)：

\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2}=\frac{1}{2}Q^{LT,bid}_{d,t,*}
\]

其中 \(Q^{LT,bid}_{d,t,*}\) 为优化解，受以下因素共同决定：

- 负荷基准已由 \(\hat Q_{d,t}\) 改为 \(\tilde Q_{d,t}\) 以修正系统低估（建议[1]）
- 上界已改为 \(\beta \tilde Q_{d,t}\)，并提高安全裕量（建议[2]）
- 缺额/超额/偏差约束采用负荷区间鲁棒边界（建议[4]）
- 偏差处罚由硬阈值改为 soft/hard 分层（建议[3]）

---

# 五、与原模型的差异对比说明

以下按建议编号逐条给出“改动前/改动后/为什么改/预期效果”。

---

## 差异1：负荷输入基准

### 对应建议编号
**建议[1]**

### 改动前
原模型直接把负荷预测当作真实基准使用：

\[
\hat Q_{d,t}\rightarrow \text{直接进入考核约束与上界}
\]

### 改动后
先做系统性偏差校正：

\[
\tilde Q_{d,t}=\hat Q_{d,t}+b,\quad b=24.16\ (\text{推荐})
\]

并将所有**需要负荷中心基准**的部分替换为 \(\tilde Q_{d,t}\)，尤其是：

- 申报上界基准
- soft band 宽度基准

### 为什么这样改
因为负荷预测存在显著系统性低估（MBE=-24.16），直接使用会导致申报量、阈值和上界整体偏低。

### 预期效果
将模型的中心负荷基准向上修正，减少真实高负荷场景下的缺额和负偏差暴露。

---

## 差异2：申报上界与阈值参数

### 对应建议编号
**建议[2]**

### 改动前
\[
Q^{bid,max}_{d,t}\approx 1.2\hat Q_{d,t}
\]
\[
0.30,\ 1.08,\ 0.20,\ 0.55
\]

### 改动后
\[
Q^{bid,max}_{d,t}=\beta \tilde Q_{d,t},\quad \beta=1.30
\]
\[
\theta^-=0.33,\quad \theta^+=1.05,\quad \gamma^-=0.24,\quad \gamma^+=0.50
\]

### 为什么这样改
原模型的上界和阈值共同依赖失效负荷输入，形成“双重收缩”。  
调整后，模型：
- 允许在高负荷风险时段申报更多
- 更早识别少报风险
- 同时适度压缩过量申报容忍区间

### 预期效果
缓解“想多报却被上界卡死、少报又被错误阈值掩盖”的问题。

---

## 差异3：偏差考核结构

### 对应建议编号
**建议[3]**

### 改动前
四类偏差均采用硬阈值：

\[
Q=\max(0,\cdot)
\]

并以单一罚率进入目标函数。

### 改动后
四类偏差统一改为：

\[
Q=Q^{soft}+Q^{hard}
\]

并增加 soft band 约束，例如：

\[
0\le Q^{def,soft}_{d,t}\le \rho_{def}\tilde Q_{d,t}
\]

目标函数改为分层罚率：

\[
\kappa^{soft}<\kappa^{hard}
\]

### 为什么这样改
硬阈值在厚尾误差下会导致申报量在阈值附近突然跳变；  
改为软硬两层后，轻微越界先缓罚，超出部分再重罚，边际成本更平滑。

### 预期效果
降低阈值附近解的突变性，改善策略稳定性与尾部鲁棒性。

---

## 差异4：负荷处理范式

### 对应建议编号
**建议[4]**

### 改动前
全模型使用单点负荷预测：

\[
Q_{d,t}=\hat Q_{d,t}
\]

### 改动后
改为负荷区间鲁棒：

\[
Q_{d,t}\in[Q^L_{d,t},Q^U_{d,t}]
\]
\[
Q^L_{d,t}=\hat Q_{d,t}+e^L,\qquad Q^U_{d,t}=\hat Q_{d,t}+e^U
\]

并在四类约束中使用最不利边界：

\[
Q^{def}_{d,t}\ge \theta^- Q^U_{d,t}-Q^{LT,bid}_{d,t}
\]
\[
Q^{exc}_{d,t}\ge Q^{LT,bid}_{d,t}-\theta^+ Q^L_{d,t}
\]
\[
Q^{dev-}_{d,t}\ge \gamma^- Q^U_{d,t}-Q^{LT,clear}_{d,t}
\]
\[
Q^{dev+}_{d,t}\ge Q^{LT,clear}_{d,t}-\gamma^+ Q^L_{d,t}
\]

同时采用滚动优化：

\[
T(\tau)=\{\tau,\dots,96\}
\]

### 为什么这样改
当负荷预测已被判定失效时，仅靠修正均值不足以支撑稳定决策，必须将其视为不确定量处理。

### 预期效果
把最坏情形风险显式纳入优化，减少样本外极端负荷偏差对策略造成的损失。

---

# 六、改进后模型的完整汇总表达

若将改进后的模型浓缩为一个统一形式，则在滚动时点 \(\tau\) 上，优化问题为：

\[
\min Z(\tau)
\]

其中

\[
\begin{aligned}
Z(\tau)=\sum_{t\in T(\tau)} \Big[ \,
& (P^{LT}_{d,t}-P^{DA}_{d,t})Q^{LT,clear}_{d,t} \\
& + \Delta^+_{d,t}\big(\kappa^{def,soft}Q^{def,soft}_{d,t}+\kappa^{def,hard}Q^{def,hard}_{d,t}\big) \\
& + \Delta^-_{d,t}\big(\kappa^{exc,soft}Q^{exc,soft}_{d,t}+\kappa^{exc,hard}Q^{exc,hard}_{d,t}\big) \\
& + \Delta^+_{d,t}\big(\kappa^{dev-,soft}Q^{dev-,soft}_{d,t}+\kappa^{dev-,hard}Q^{dev-,hard}_{d,t}\big) \\
& + \Delta^-_{d,t}\big(\kappa^{dev+,soft}Q^{dev+,soft}_{d,t}+\kappa^{dev+,hard}Q^{dev+,hard}_{d,t}\big)
\,\Big]
\end{aligned}
\]

满足：

\[
\tilde Q_{d,t}=\hat Q_{d,t}+b
\]
\[
Q^L_{d,t}=\hat Q_{d,t}+e^L,\qquad Q^U_{d,t}=\hat Q_{d,t}+e^U
\]
\[
0\le Q^{LT,bid}_{d,t}\le \beta \tilde Q_{d,t}
\]
\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2}
\]
\[
Q^{LT,bid}_{d,t}=\sum_{s\in S}Q^{bid}_{d,t,s}
\]
\[
Q^{clear}_{d,t,s}=x_{d,t,s}Q^{bid}_{d,t,s}
\]
\[
Q^{LT,clear}_{d,t}=\sum_{s\in S}Q^{clear}_{d,t,s}
\]
\[
P^{bid,min}_{d,t}\le P^{bid}_{d,t,s}\le P^{bid,max}_{d,t}
\]
\[
x_{d,t,s}=1 \Rightarrow P^{bid}_{d,t,s}\ge P^{LT}_{d,t}+\epsilon
\]
\[
x_{d,t,s}=0 \Rightarrow P^{bid}_{d,t,s}\le P^{LT}_{d,t}-\epsilon
\]

四类鲁棒分层约束：

\[
Q^{def,soft}_{d,t}+Q^{def,hard}_{d,t}\ge \theta^- Q^U_{d,t}-Q^{LT,bid}_{d,t}
\]
\[
0\le Q^{def,soft}_{d,t}\le \rho_{def}\tilde Q_{d,t},\qquad Q^{def,hard}_{d,t}\ge 0
\]

\[
Q^{exc,soft}_{d,t}+Q^{exc,hard}_{d,t}\ge Q^{LT,bid}_{d,t}-\theta^+ Q^L_{d,t}
\]
\[
0\le Q^{exc,soft}_{d,t}\le \rho_{exc}\tilde Q_{d,t},\qquad Q^{exc,hard}_{d,t}\ge 0
\]

\[
Q^{dev-,soft}_{d,t}+Q^{dev-,hard}_{d,t}\ge \gamma^- Q^U_{d,t}-Q^{LT,clear}_{d,t}
\]
\[
0\le Q^{dev-,soft}_{d,t}\le \rho_{dev-}\tilde Q_{d,t},\qquad Q^{dev-,hard}_{d,t}\ge 0
\]

\[
Q^{dev+,soft}_{d,t}+Q^{dev+,hard}_{d,t}\ge Q^{LT,clear}_{d,t}-\gamma^+ Q^L_{d,t}
\]
\[
0\le Q^{dev+,soft}_{d,t}\le \rho_{dev+}\tilde Q_{d,t},\qquad Q^{dev+,hard}_{d,t}\ge 0
\]

以及滚动固定条件：

\[
Q^{bid}_{d,t,s},P^{bid}_{d,t,s},x_{d,t,s},Q^{clear}_{d,t,s}\ \text{对}\ t<\tau\ \text{保持历史已执行值不变}
\]

---

如果你需要，我下一步可以继续把这份内容整理成一版更适合直接放入报告/方案文档的格式，即：

1. **“改进后策略说明书”版**  
2. **“原策略 vs 改进策略”表格版**  
3. **“可直接给业务/算法团队评审”的条款化版本**