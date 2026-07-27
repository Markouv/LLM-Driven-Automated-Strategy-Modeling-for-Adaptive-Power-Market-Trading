以下给出**严格依据建议[1]—[4]**修订后的完整优化模型。  
我将遵循“**最小改动原则**”：**未被建议要求修改的部分保持不变**，仅对建议明确涉及的部分进行改写，并对每一处改动标注来源建议编号。

---

# 一、改进后的完整优化模型

## 1. 符号定义

## 1.1 集合与下标

**保持不变：**

- \(d \in D\)：日期集合（本模型针对特定日期 \(d\)）。
- \(t \in T\)：时间点集合，\(T=\{1,2,\dots,96\}\)。
- \(s \in S\)：申报分段集合，\(S=\{1,2\}\)。

---

## 1.2 已知参数（输入数据）

在保留原输入形式的基础上，对建议涉及的输入做最小增补。

### 1.2.1 保持不变的原参数

- \(Q^{actual}_{d,t}\)：实际用电量，单位 MWh。  
- \(P^{bid,max}_{d,t}, P^{bid,min}_{d,t}\)：申报价格上下限，单位 元/MWh。  
- \(Q^{bid,max}_{d,t}\)：申报电量上限，单位 MWh。  

### 1.2.2 调整后的价格与负荷输入参数

#### （1）旬度中长期价格预测原值  
- \(P^{LT,raw}_{d,t}\)：旬度中长期市场价格预测原值，单位 元/MWh。  

#### （2）旬度中长期价格偏差修正参数【来源：建议3】  
- \(\beta^{LT}\)：旬度中长期价格系统性偏差修正值，推荐 \(\beta^{LT}=2.11\) 元/MWh。

#### （3）修正后的旬度中长期价格  
- \(P^{LT}_{d,t}\)：偏差修正后的旬度中长期价格输入，定义为
\[
P^{LT}_{d,t}=P^{LT,raw}_{d,t}+\beta^{LT}
\]
【来源：建议3】

#### （4）日前价格规则参考值（仅规则模式使用）【来源：建议1】  
- \(P^{DA,rule}_{d,t}\)：日前价格规则参考值，单位 元/MWh。  
  它不是失效的日前点预测，而是近旬分位值、分时段均值或人工审定参考值。

#### （5）价差模式参数【来源：建议1】  
- \(m^\Delta \in \{\text{safe\_zero},\text{rule\_based},\text{forecast}\}\)：价差生成模式。  
  其中：
  - \(\text{safe\_zero}\)：零价差保守模式；
  - \(\text{rule\_based}\)：规则基准模式；
  - \(\text{forecast}\)：沿用原始日前点预测模式。  
  但根据建议[1]，**推荐默认停用失效日前点预测，因此默认应采用 \(\text{safe\_zero}\)**。

#### （6）保守零价差常数【来源：建议1】  
- \(\Delta^{safe}\)：零价差保守模式下使用的固定价差，推荐 \(\Delta^{safe}=0\) 元/MWh。

#### （7）负荷预测值  
- \(\hat Q_{d,t}\)：负荷预测值，单位 MWh。  
  说明：原策略中与阈值比较所用负荷应理解为预测负荷；该输入形式**保持为单点预测输入**，未改为概率预测。

#### （8）负荷安全裕量参数【来源：建议4】  
- \(b^{low}\)：负荷下侧安全裕量，推荐 \(b^{low}=3.22\) MWh。
- \(b^{high}\)：负荷上侧安全裕量，推荐 \(b^{high}=2.02\) MWh。

#### （9）带安全裕量的负荷基准【来源：建议4】  
- \(\hat Q^{low}_{d,t}\)：下侧保守负荷，定义为
\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-b^{low},\,0)
\]
- \(\hat Q^{high}_{d,t}\)：上侧保守负荷，定义为
\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+b^{high}
\]

### 1.2.3 保持不变的阈值参数

原策略中的比例阈值保留，但其作用对象按建议[4]做替换。

- \(\theta^- = 0.30\)：申报缺额判定比例。
- \(\theta^+ = 1.08\)：申报超额判定比例。
- \(\gamma^- = 0.20\)：曲线低偏差对应集中竞价成交电量下界比例。
- \(\gamma^+ = 0.55\)：曲线高偏差对应集中竞价成交电量上界比例。  

说明：由于原模型中
\[
Q^{net}_{d,t}=0.6Q^{actual}_{d,t}+Q^{LT,clear}_{d,t},
\]
且“净合约低于 \(80\%\)”等价于“集中竞价成交低于 \(20\%\)”，  
“净合约高于 \(115\%\)”等价于“集中竞价成交高于 \(55\%\)”，  
因此 \(\gamma^-=0.20,\gamma^+=0.55\) 的结构**保持不变**，仅将比较基准由原负荷点预测替换为带安全裕量的预测值【来源：建议4】。

### 1.2.4 考核固定惩罚参数【来源：建议2】

新增稳健固定惩罚系数：

- \(\lambda^{def}\)：缺额电量固定惩罚单价，推荐 \(30\) 元/MWh；
- \(\lambda^{exc}\)：超额电量固定惩罚单价，推荐 \(20\) 元/MWh；
- \(\lambda^{dev-}\)：低偏差电量固定惩罚单价，推荐 \(25\) 元/MWh；
- \(\lambda^{dev+}\)：高偏差电量固定惩罚单价，推荐 \(15\) 元/MWh。

#### 惩罚模式参数【来源：建议2】
- \(m^{pen}\in\{\text{fixed},\text{delta\_linked}\}\)：考核惩罚模式。  
  根据建议[2]，**推荐默认 \(m^{pen}=\text{fixed}\)**。

---

## 1.3 决策变量

**保持不变：**

- \(Q^{bid}_{d,t,s}\)：第 \(s\) 段申报电量，单位 MWh。
- \(P^{bid}_{d,t,s}\)：第 \(s\) 浵申报价格，单位 元/MWh。
- \(x_{d,t,s}\in\{0,1\}\)：第 \(s\) 段是否成交。
- \(\delta_{d,t}\)：交易方向。根据原规则，仍为买入方向，**保持不变**。

---

## 1.4 中间变量

### 1.4.1 保持不变的中间变量

- \(Q^{LT,bid}_{d,t}\)：旬度中长期总申报电量。
- \(Q^{LT,clear}_{d,t}\)：旬度中长期总成交电量。
- \(Q^{clear}_{d,t,s}\)：第 \(s\) 段成交电量。
- \(Q^{net}_{d,t}\)：净合约电量。
- \(Q^{deficit}_{d,t}\)：缺额电量。
- \(Q^{excess}_{d,t}\)：超额电量。
- \(Q^{dev,low}_{d,t}\)：低偏差电量。
- \(Q^{dev,high}_{d,t}\)：高偏差电量。

### 1.4.2 新增中间变量

#### （1）保守规则化价差【来源：建议1】
- \(\tilde\Delta_{d,t}\)：替代原确定性价差 \(\hat\Delta_{d,t}\) 的保守规则化价差。

其定义为：
\[
\tilde\Delta_{d,t}=
\begin{cases}
\Delta^{safe}, & m^\Delta=\text{safe\_zero}\\[4pt]
P^{LT}_{d,t}-P^{DA,rule}_{d,t}, & m^\Delta=\text{rule\_based}\\[4pt]
P^{LT}_{d,t}-\hat P^{DA}_{d,t}, & m^\Delta=\text{forecast}
\end{cases}
\]
其中第三种仅作为兼容形式保留；根据建议[1]，默认不应使用失效的 \(\hat P^{DA}_{d,t}\)。

#### （2）价差正负部分  
为保留模型完整性，定义
\[
\tilde\Delta^+_{d,t}=\max(\tilde\Delta_{d,t},0),\qquad
\tilde\Delta^-_{d,t}=\max(-\tilde\Delta_{d,t},0)
\]
但在建议[2]默认固定惩罚模式下，这两个量**不再进入四类考核成本**，只在保留兼容模式时才使用。

---

# 二、更新后的约束条件集合

## 2.1 申报规则约束

**保持不变：**

1. 两段电量相等约束
\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2},\qquad \forall t\in T
\]

2. 总申报电量定义
\[
Q^{LT,bid}_{d,t}=\sum_{s\in S}Q^{bid}_{d,t,s}=2Q^{bid}_{d,t,1},\qquad \forall t\in T
\]

3. 申报价格限价约束
\[
P^{bid,min}_{d,t}\le P^{bid}_{d,t,s}\le P^{bid,max}_{d,t},\qquad \forall t\in T,s\in S
\]

4. 申报电量非负及上限约束
\[
0\le Q^{LT,bid}_{d,t}\le Q^{bid,max}_{d,t},\qquad \forall t\in T
\]

---

## 2.2 市场出清逻辑

**结构保持不变**，只是其中涉及的中长期价格应使用**偏差修正后的 \(P^{LT}_{d,t}\)**【来源：建议3】。

- 若希望成交：设定买入申报价高于出清参考价格；
- 若不希望成交：设定买入申报价低于出清参考价格。

仍采用：

\[
Q^{clear}_{d,t,s}=x_{d,t,s}\cdot Q^{bid}_{d,t,s}
\]

\[
Q^{LT,clear}_{d,t}=\sum_{s\in S}Q^{clear}_{d,t,s}
\]

逻辑一致性约束**保持不变**：
\[
x_{d,t,s}=1 \implies P^{bid}_{d,t,s}\ge P^{LT}_{d,t}+\epsilon
\]
\[
x_{d,t,s}=0 \implies P^{bid}_{d,t,s}\le P^{LT}_{d,t}-\epsilon
\]

说明：  
这里的 \(P^{LT}_{d,t}\) 已按建议[3]修正为
\[
P^{LT}_{d,t}=P^{LT,raw}_{d,t}+\beta^{LT}
\]
因此成交控制逻辑未变，只是使用修正后的中长期价格基线。

---

## 2.3 考核电量计算约束

本部分仅按建议[4]修改阈值所依赖的负荷基准，约束结构本身保持不变。

### 2.3.1 负荷安全裕量定义【来源：建议4】

\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-b^{low},0)
\]
\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+b^{high}
\]

---

### 2.3.2 缺额与超额电量约束【来源：建议4】

#### 改进前
\[
Q^{deficit}_{d,t}=\max(0,\theta^- Q^{actual}_{d,t}-Q^{LT,bid}_{d,t})
\]
\[
Q^{excess}_{d,t}=\max(0,Q^{LT,bid}_{d,t}-\theta^+ Q^{actual}_{d,t})
\]

#### 改进后
将阈值比较基准改为带安全裕量的预测负荷：

\[
Q^{deficit}_{d,t}=\max\Big(0,\theta^- \hat Q^{low}_{d,t}-Q^{LT,bid}_{d,t}\Big)
\]
\[
Q^{excess}_{d,t}=\max\Big(0,Q^{LT,bid}_{d,t}-\theta^+ \hat Q^{high}_{d,t}\Big)
\]

其中
\[
\theta^-=0.30,\qquad \theta^+=1.08
\]

这样做的因果逻辑是：  
负荷预测总体可靠，但存在厚尾误差；若仍直接贴着 \(\hat Q_{d,t}\) 设置阈值，则轻微尾部偏差会触发缺额/超额处罚。通过在缺额侧使用 \(\hat Q^{low}\)、在超额侧使用 \(\hat Q^{high}\)，可以降低贴边解在实盘中的越界概率【来源：建议4】。

---

### 2.3.3 净合约电量定义

**保持不变：**
\[
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clear}_{d,t}
\]

若沿用原规则“旬度以上中长期合约电量按负荷的 60% 给定”，则仍有
\[
Q^{above}_{d,t}=0.6\cdot Q^{actual}_{d,t}
\]
该部分**建议中未要求修改，保持不变**。

---

### 2.3.4 曲线偏差电量约束【来源：建议4】

根据原模型等价关系，曲线偏差可继续写成对 \(Q^{LT,clear}_{d,t}\) 的约束，结构不变，仅将基准负荷替换为安全裕量后的预测负荷。

#### 改进前
\[
Q^{dev,low}_{d,t}=\max(0,\gamma^- Q^{actual}_{d,t}-Q^{LT,clear}_{d,t})
\]
\[
Q^{dev,high}_{d,t}=\max(0,Q^{LT,clear}_{d,t}-\gamma^+ Q^{actual}_{d,t})
\]

#### 改进后
\[
Q^{dev,low}_{d,t}=\max\Big(0,\gamma^- \hat Q^{low}_{d,t}-Q^{LT,clear}_{d,t}\Big)
\]
\[
Q^{dev,high}_{d,t}=\max\Big(0,Q^{LT,clear}_{d,t}-\gamma^+ \hat Q^{high}_{d,t}\Big)
\]

其中
\[
\gamma^-=0.20,\qquad \gamma^+=0.55
\]

因果逻辑说明：  
这一步不是改变偏差判定规则本身，而是给负荷基准增加安全垫，使方案不再过度贴边，从而降低因负荷尾部误差导致的真实结算偏差激活概率【来源：建议4】。

---

# 三、更新后的目标函数

目标仍然是**最小化总成本**，但按建议[1]、[2]、[3]对成本项的驱动方式做了精确替换。

---

## 3.1 套利成本项【来源：建议1 + 建议3】

### 改进前
\[
C_{spread}=\sum_{t\in T}(P^{LT}_{d,t}-P^{DA}_{d,t})Q^{LT,clear}_{d,t}
\]

其核心问题是直接使用失效的日前点预测构造价差。

### 改进后
先按建议[3]修正中长期价格：
\[
P^{LT}_{d,t}=P^{LT,raw}_{d,t}+\beta^{LT}
\]

再按建议[1]将原确定性价差替换为保守规则化价差：
\[
\tilde\Delta_{d,t}=
\begin{cases}
\Delta^{safe}, & m^\Delta=\text{safe\_zero}\\[4pt]
P^{LT}_{d,t}-P^{DA,rule}_{d,t}, & m^\Delta=\text{rule\_based}\\[4pt]
P^{LT}_{d,t}-\hat P^{DA}_{d,t}, & m^\Delta=\text{forecast}
\end{cases}
\]

因此新的套利成本为
\[
C_{spread}^{new}=\sum_{t\in T}\tilde\Delta_{d,t}\,Q^{LT,clear}_{d,t}
\]

根据建议[1]的默认推荐，若采用**零价差保守模式**：
\[
m^\Delta=\text{safe\_zero},\qquad \tilde\Delta_{d,t}=\Delta^{safe}=0
\]
则有
\[
C_{spread}^{new}=0
\]
即停止让失效的日前价格点预测直接驱动中长期买入边际判断。

---

## 3.2 四类考核成本项【来源：建议2】

### 改进前
\[
C_{deficit}=\sum_{t\in T}\max\big(0,1.5(P^{LT}_{d,t}-P^{DA}_{d,t})Q^{deficit}_{d,t}\big)
\]
\[
C_{excess}=\sum_{t\in T}\max\big(0,1.2(P^{DA}_{d,t}-P^{LT}_{d,t})Q^{excess}_{d,t}\big)
\]
\[
C_{dev,low}=\sum_{t\in T}\max\big(0,1.1(P^{LT}_{d,t}-P^{DA}_{d,t})Q^{dev,low}_{d,t}\big)
\]
\[
C_{dev,high}=\sum_{t\in T}\max\big(0,0.9(P^{DA}_{d,t}-P^{LT}_{d,t})Q^{dev,high}_{d,t}\big)
\]

这些项全部绑定于失效价差信号。

### 改进后：默认固定惩罚模式

按建议[2]，四类考核成本与价差解耦，改为稳健固定惩罚：

\[
C_{deficit}^{new}=\sum_{t\in T}\lambda^{def}Q^{deficit}_{d,t}
\]
\[
C_{excess}^{new}=\sum_{t\in T}\lambda^{exc}Q^{excess}_{d,t}
\]
\[
C_{dev,low}^{new}=\sum_{t\in T}\lambda^{dev-}Q^{dev,low}_{d,t}
\]
\[
C_{dev,high}^{new}=\sum_{t\in T}\lambda^{dev+}Q^{dev,high}_{d,t}
\]

其中推荐值为：
\[
\lambda^{def}=30,\quad
\lambda^{exc}=20,\quad
\lambda^{dev-}=25,\quad
\lambda^{dev+}=15
\quad \text{(元/MWh)}
\]

### 兼容形式
为满足完整可执行性，保留模式选择参数 \(m^{pen}\)：

\[
(C_{deficit},C_{excess},C_{dev,low},C_{dev,high})=
\begin{cases}
(C_{deficit}^{new},C_{excess}^{new},C_{dev,low}^{new},C_{dev,high}^{new}), & m^{pen}=\text{fixed}\\
(\kappa_1\tilde\Delta^+Q^{deficit},\kappa_2\tilde\Delta^-Q^{excess},\kappa_3\tilde\Delta^+Q^{dev,low},\kappa_4\tilde\Delta^-Q^{dev,high})\text{按时段求和}, & m^{pen}=\text{delta\_linked}
\end{cases}
\]

但根据建议[2]，**推荐默认使用 \(m^{pen}=\text{fixed}\)**，即固定惩罚模式。

---

## 3.3 综合目标函数

### 改进后的主目标

\[
\min Z^{new}=C_{spread}^{new}+C_{deficit}^{new}+C_{excess}^{new}+C_{dev,low}^{new}+C_{dev,high}^{new}
\]

在默认推荐配置下  
\[
m^\Delta=\text{safe\_zero},\qquad m^{pen}=\text{fixed}
\]
则目标函数简化为：

\[
\min \sum_{t\in T}\Big[
\lambda^{def}Q^{deficit}_{d,t}
+\lambda^{exc}Q^{excess}_{d,t}
+\lambda^{dev-}Q^{dev,low}_{d,t}
+\lambda^{dev+}Q^{dev,high}_{d,t}
\Big]
\]

因为此时
\[
\tilde\Delta_{d,t}=0 \Rightarrow C_{spread}^{new}=0
\]

这正对应建议[1]“停用由失效 \(da\_price\) 点预测直接驱动的确定性价差目标”，以及建议[2]“将四类考核成本从价差联动改为稳健固定惩罚”。

---

# 四、改进后的策略执行逻辑（优化输出解释）

## 4.1 申报电量

**保持不变：**
\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2}=\text{优化结果值}
\]

---

## 4.2 申报价格

**基本执行逻辑保持不变**，但成交判断所依据的中长期价格采用**偏差修正后的 \(P^{LT}_{d,t}\)**【来源：建议3】。

- 若优化结果显示第 \(s\) 段需要成交，即 \(x_{d,t,s}=1\)，则
\[
P^{bid}_{d,t,s}=P^{bid,max}_{d,t}
\]
用于确保买入成交。

- 若优化结果显示第 \(s\) 段不需要成交，即 \(x_{d,t,s}=0\)，则
\[
P^{bid}_{d,t,s}=P^{bid,min}_{d,t}
\]
用于确保不成交（前提是该底价低于对应出清价）。

说明：  
建议报告未要求改变“报顶价保证成交、报底价保证不成交”的执行层规则，因此该逻辑**保持不变**。修改仅在于：优化阶段决定是否成交时，不再由失效的日前点预测所构造的价差主导，而是由保守规则化价差和固定风险惩罚共同决定【来源：建议1、建议2】。

---

# 五、与原模型的差异对比说明

以下按建议编号逐条说明“为什么这样改、改了什么、预期效果是什么”。

---

## 差异 1：价差构造方式修改【来源：建议1】

### 改动前
原模型直接使用
\[
\hat\Delta_{d,t}=P^{LT}_{d,t}-P^{DA}_{d,t}
\]
并将其直接用于套利成本项
\[
C_{spread}=\sum_t \hat\Delta_{d,t}Q^{LT,clear}_{d,t}
\]

### 改动后
改为
\[
\tilde\Delta_{d,t}=
\begin{cases}
\Delta^{safe}, & m^\Delta=\text{safe\_zero}\\
P^{LT}_{d,t}-P^{DA,rule}_{d,t}, & m^\Delta=\text{rule\_based}\\
P^{LT}_{d,t}-\hat P^{DA}_{d,t}, & m^\Delta=\text{forecast}
\end{cases}
\]
并推荐默认
\[
m^\Delta=\text{safe\_zero},\qquad \Delta^{safe}=0
\]

### 为什么这样改
因为建议报告已明确认定：`da_price` 点预测失效，若继续直接用于构造价差，会系统性误导“多买/少买中长期”的边际判断。

### 改了什么
- **去掉了失效日前点预测对主目标的直接驱动作用**；
- 用保守规则化价差替代原确定性价差。

### 预期效果
- 降低由错误价差方向引起的激进切换；
- 优先压降尾部风险，提高策略鲁棒性。

---

## 差异 2：四类考核成本从“价差联动”改为“固定惩罚”【来源：建议2】

### 改动前
原模型中四类考核成本全部依赖 \(\hat\Delta^+\) 或 \(\hat\Delta^-\)：
\[
C^{def},C^{exc},C^{dev-},C^{dev+}
\]
都由失效价差信号动态定价。

### 改动后
默认改为固定惩罚：
\[
C^{deficit}_{d,t}=\lambda^{def}Q^{deficit}_{d,t}
\]
\[
C^{excess}_{d,t}=\lambda^{exc}Q^{excess}_{d,t}
\]
\[
C^{dev,low}_{d,t}=\lambda^{dev-}Q^{dev,low}_{d,t}
\]
\[
C^{dev,high}_{d,t}=\lambda^{dev+}Q^{dev,high}_{d,t}
\]

### 为什么这样改
因为四类考核项与错误价差信号同步绑定，会让整个风险价格体系一起失真；仅调整 \(\kappa\) 系数无法根治。

### 改了什么
- **保留考核约束本身不变**；
- **仅将考核成本的定价机制改为稳定固定惩罚**。

### 预期效果
- 降低考核边际成本波动；
- 减少错误罚款激活导致的边界贴合解；
- 提高厚尾日结算稳定性。

---

## 差异 3：中长期价格输入增加系统偏差修正【来源：建议3】

### 改动前
\[
P^{LT}_{d,t}=P^{LT,raw}_{d,t}
\]

### 改动后
\[
P^{LT}_{d,t}=P^{LT,raw}_{d,t}+\beta^{LT},\qquad \beta^{LT}=2.11
\]

### 为什么这样改
因为 `lt_price` 虽然可靠，但存在稳定负偏差 \(MBE=-2.11\)，会导致模型系统性低估中长期购电成本。

### 改了什么
- 仅对中长期价格输入做均值校正；
- 不改变成交逻辑、不改变优化结构。

### 预期效果
- 修复价差基线偏低问题；
- 降低边界时段轻微超买倾向。

---

## 差异 4：阈值比较基准引入负荷安全裕量【来源：建议4】

### 改动前
缺额、超额、低偏差、高偏差都直接以原负荷基准比较。

### 改动后
定义：
\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-3.22,0),\qquad
\hat Q^{high}_{d,t}=\hat Q_{d,t}+2.02
\]
并替换约束为：
\[
Q^{deficit}_{d,t}=\max(0,\theta^-\hat Q^{low}_{d,t}-Q^{LT,bid}_{d,t})
\]
\[
Q^{excess}_{d,t}=\max(0,Q^{LT,bid}_{d,t}-\theta^+\hat Q^{high}_{d,t})
\]
\[
Q^{dev,low}_{d,t}=\max(0,\gamma^-\hat Q^{low}_{d,t}-Q^{LT,clear}_{d,t})
\]
\[
Q^{dev,high}_{d,t}=\max(0,Q^{LT,clear}_{d,t}-\gamma^+\hat Q^{high}_{d,t})
\]

### 为什么这样改
因为负荷预测虽可靠，但存在厚尾误差；如果仍按点预测贴边优化，则真实结算下容易被动越界。

### 改了什么
- **没有改变阈值比例 \(\theta^-,\theta^+,\gamma^-,\gamma^+\)**；
- 仅将阈值所映射的负荷基准替换为带安全裕量的负荷。

### 预期效果
- 降低因负荷尾部误差触发处罚的概率；
- 提升边界时段的实盘鲁棒性。

---

# 六、改进后的完整模型汇总表达

若按建议报告的**推荐默认实施方式**，则模型可汇总为：

## 6.1 输入修正
\[
P^{LT}_{d,t}=P^{LT,raw}_{d,t}+2.11
\]
\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-3.22,0),\qquad
\hat Q^{high}_{d,t}=\hat Q_{d,t}+2.02
\]
\[
\tilde\Delta_{d,t}=0
\]

## 6.2 目标函数
\[
\min \sum_{t\in T}\Big[
30\,Q^{deficit}_{d,t}
+20\,Q^{excess}_{d,t}
+25\,Q^{dev,low}_{d,t}
+15\,Q^{dev,high}_{d,t}
\Big]
\]

## 6.3 约束
\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2},\quad \forall t
\]
\[
Q^{LT,bid}_{d,t}=Q^{bid}_{d,t,1}+Q^{bid}_{d,t,2},\quad \forall t
\]
\[
0\le Q^{LT,bid}_{d,t}\le Q^{bid,max}_{d,t},\quad \forall t
\]
\[
P^{bid,min}_{d,t}\le P^{bid}_{d,t,s}\le P^{bid,max}_{d,t},\quad \forall t,s
\]
\[
Q^{clear}_{d,t,s}=x_{d,t,s}Q^{bid}_{d,t,s},\quad \forall t,s
\]
\[
Q^{LT,clear}_{d,t}=\sum_{s\in S}Q^{clear}_{d,t,s},\quad \forall t
\]
\[
x_{d,t,s}=1 \implies P^{bid}_{d,t,s}\ge P^{LT}_{d,t}+\epsilon,\quad \forall t,s
\]
\[
x_{d,t,s}=0 \implies P^{bid}_{d,t,s}\le P^{LT}_{d,t}-\epsilon,\quad \forall t,s
\]
\[
Q^{deficit}_{d,t}=\max\Big(0,0.30\,\hat Q^{low}_{d,t}-Q^{LT,bid}_{d,t}\Big),\quad \forall t
\]
\[
Q^{excess}_{d,t}=\max\Big(0,Q^{LT,bid}_{d,t}-1.08\,\hat Q^{high}_{d,t}\Big),\quad \forall t
\]
\[
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clear}_{d,t},\quad \forall t
\]
\[
Q^{above}_{d,t}=0.6\,Q^{actual}_{d,t},\quad \forall t
\]
\[
Q^{dev,low}_{d,t}=\max\Big(0,0.20\,\hat Q^{low}_{d,t}-Q^{LT,clear}_{d,t}\Big),\quad \forall t
\]
\[
Q^{dev,high}_{d,t}=\max\Big(0,Q^{LT,clear}_{d,t}-0.55\,\hat Q^{high}_{d,t}\Big),\quad \forall t
\]

---

如果你需要，我下一步可以把上述内容进一步整理成一个更规范的“**论文/报告式最终版模型描述**”，即分成“模型假设—参数—变量—目标函数—约束—执行规则—改动追溯表”六个标准章节。