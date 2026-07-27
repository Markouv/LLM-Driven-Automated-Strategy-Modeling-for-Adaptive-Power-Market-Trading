以下给出**严格依据建议[1]—[4]**修订后的完整优化模型。  
说明遵循以下原则：

- **只改建议中要求改动的部分**
- **未被建议触及的逻辑明确标注“保持不变”**
- **每一处改动均标注来源建议编号**
- **保持原有输入形式基础不变**：原策略使用单点预测输入；改进后在此基础上，允许对价格引入“偏差校正后的单点输入 + 场景化价差输入”，负荷仍以点预测为基础并加入安全裕量

---

# 一、改进后的完整优化模型

---

## 1. 符号定义

## 1.1 集合与下标

- \(d \in D\)：日期集合（本模型针对特定日期 \(d\)）
- \(t \in T\)：时间点集合，\(T=\{1,2,\dots,96\}\)
- \(s \in S\)：申报分段集合，保持为两段，\(S=\{1,2\}\)  
- **\(\omega \in \Omega\)：价差场景集合**，用于刻画日前价格误差导致的价差不确定性  
  **[来源：建议1]**

---

## 1.2 已知参数（输入数据）

### 1.2.1 原有参数中保持不变的部分

以下参数定义**保持不变**：

- \(P^{bid,max}_{d,t}, P^{bid,min}_{d,t}\)：申报价格上下限，单位：元/MWh
- \(Q^{bid,max}_{d,t}\)：申报总电量上限，单位：MWh
- \(Q^{actual}_{d,t}\)：若用于“上帝视角”回测评估时，表示实际用电量，单位：MWh
- 原有两段申报结构、买入方向设定 **保持不变**

---

### 1.2.2 价格预测输入与偏差校正参数

令：

- \(\hat P^{LT}_{d,t}\)：中长期价格原始预测值，单位：元/MWh
- \(\hat P^{DA}_{d,t}\)：日前价格原始预测值，单位：元/MWh

新增偏差校正参数：

- \(b^{DA}=21.98\)：日前价格预测偏差校正值，单位：元/MWh
- \(b^{LT}=-2.80\)：中长期价格预测偏差校正值，单位：元/MWh

定义偏差校正后的价格：

\[
\tilde P^{DA}_{d,t}=\hat P^{DA}_{d,t}-b^{DA}
\]

\[
\tilde P^{LT}_{d,t}=\hat P^{LT}_{d,t}-b^{LT}
\]

因此：

\[
\tilde P^{LT}_{d,t}=\hat P^{LT}_{d,t}+2.80
\]

\[
\tilde \Delta^{base}_{d,t}=\tilde P^{LT}_{d,t}-\tilde P^{DA}_{d,t}
\]

**[来源：建议2]**

---

### 1.2.3 场景化价差参数

在偏差校正后的中心价格基础上，引入场景：

- \(P^{LT,\omega}_{d,t}\)：场景 \(\omega\) 下的中长期价格，单位：元/MWh  
- \(P^{DA,\omega}_{d,t}\)：场景 \(\omega\) 下的日前价格，单位：元/MWh  
- \(\pi_\omega\)：场景 \(\omega\) 的概率权重，满足
  \[
  \pi_\omega \ge 0,\quad \sum_{\omega\in\Omega}\pi_\omega=1
  \]

定义场景价差：

\[
\Delta^\omega_{d,t}=P^{LT,\omega}_{d,t}-P^{DA,\omega}_{d,t}
\]

并定义其正负部分：

\[
(\Delta^\omega_{d,t})^{+}=\max(\Delta^\omega_{d,t},0)
\]

\[
(\Delta^\omega_{d,t})^{-}=\max(-\Delta^\omega_{d,t},0)
\]

说明：场景可由历史误差分位数或残差重采样得到；若中长期价格不单独做场景扰动，则也可令 \(P^{LT,\omega}_{d,t}=\tilde P^{LT}_{d,t}\)，主要由 \(P^{DA,\omega}_{d,t}\) 吸收不确定性。  
**[来源：建议1]**

---

### 1.2.4 负荷预测与安全裕量参数

- \(\hat Q_{d,t}\)：负荷点预测值，单位：MWh
- \(m^{up}=5.04\)：负荷上安全裕量，单位：MWh
- \(m^{down}=2.17\)：负荷下安全裕量，单位：MWh

定义保守负荷边界：

\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+m^{up}
\]

\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-m^{down},0)
\]

**[来源：建议3]**

---

### 1.2.5 原有考核比例参数

原模型中的申报与偏差考核比例参数保留，只是作用对象由原点预测负荷替换为带安全裕量的负荷边界：

- \(\theta^- = 0.30\)：缺额触发比例
- \(\theta^+ = 1.08\)：超额触发比例
- \(\gamma^- = 0.80\)：低偏差触发比例
- \(\gamma^+ = 1.15\)：高偏差触发比例

说明：原文代码中的 \(0.20,0.55\) 实际对应的是相对“中长期已覆盖比例”后的表达；为与当前策略正文一致，此处仍采用原正文中的业务规则：
- 低偏差阈值：\(80\%\) 实际用电量
- 高偏差阈值：\(115\%\) 实际用电量

**阈值结构保持不变，仅将基准负荷替换为加入安全裕量后的负荷量。**  
**[来源：建议3]**

---

### 1.2.6 风险参数

新增 CVaR 风险控制参数：

- \(\alpha \in (0,1)\)：CVaR 置信水平，推荐 \(\alpha=0.95\)
- \(\lambda \ge 0\)：CVaR 风险权重，推荐初值 \(\lambda=0.20\)

**[来源：建议1]**

---

## 1.3 决策变量

### 1.3.1 原有决策变量

- \(Q^{bid}_{d,t,s}\)：第 \(s\) 段申报电量，单位：MWh
- \(P^{bid}_{d,t,s}\)：第 \(s\) 段申报价格，单位：元/MWh
- \(x_{d,t,s}\in\{0,1\}\)：第 \(s\) 段是否成交

### 1.3.2 保持不变的中间决策量/派生量

- \(Q^{LT,bid}_{d,t}\)：总申报电量
- \(Q^{clear}_{d,t,s}\)：第 \(s\) 段成交电量
- \(Q^{LT,clear}_{d,t}\)：总成交电量
- \(Q^{net}_{d,t}\)：净合约电量
- \(Q^{deficit}_{d,t}\)：缺额电量
- \(Q^{excess}_{d,t}\)：超额电量
- \(Q^{dev,low}_{d,t}\)：低偏差电量
- \(Q^{dev,high}_{d,t}\)：高偏差电量

上述变量定义框架**保持不变**。

---

### 1.3.3 新增 CVaR 线性化变量

- \(\eta\)：VaR 辅助变量
- \(\xi_\omega \ge 0\)：场景 \(\omega\) 的超损失变量

满足：

\[
\xi_\omega \ge Z^\omega - \eta,\quad \forall \omega\in\Omega
\]

**[来源：建议1]**

---

## 1.4 中间变量定义

### 1.4.1 总申报与成交电量

\[
Q^{LT,bid}_{d,t}=\sum_{s\in S}Q^{bid}_{d,t,s}
\]

\[
Q^{clear}_{d,t,s}=x_{d,t,s}\cdot Q^{bid}_{d,t,s}
\]

\[
Q^{LT,clear}_{d,t}=\sum_{s\in S}Q^{clear}_{d,t,s}
\]

上述定义与原模型一致，**保持不变**。

---

### 1.4.2 旬度以上中长期合约电量

原模型中：

\[
Q^{above}_{d,t}=0.6\cdot Q^{actual}_{d,t}
\]

该逻辑在本改进中**保持不变**。  
因此：

\[
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clear}_{d,t}
\]

---

# 二、更新后的目标函数

---

## 2.1 单场景成本函数 \(Z^\omega\)

对每个场景 \(\omega\)，定义该场景下的总成本：

\[
Z^\omega
=
C^{\omega}_{spread}
+
C^{\omega}_{deficit}
+
C^{\omega}_{excess}
+
C^{\omega}_{dev,low}
+
C^{\omega}_{dev,high}
\]

其中：

### 2.1.1 套利成本

\[
C^{\omega}_{spread}
=
\sum_{t\in T}
\Delta^\omega_{d,t}\cdot Q^{LT,clear}_{d,t}
\]

### 2.1.2 缺额回收成本

\[
C^{\omega}_{deficit}
=
\sum_{t\in T}
1.5\cdot (\Delta^\omega_{d,t})^{+}\cdot Q^{deficit}_{d,t}
\]

### 2.1.3 超额回收成本

\[
C^{\omega}_{excess}
=
\sum_{t\in T}
1.2\cdot (\Delta^\omega_{d,t})^{-}\cdot Q^{excess}_{d,t}
\]

### 2.1.4 中长期曲线低偏差回收成本

\[
C^{\omega}_{dev,low}
=
\sum_{t\in T}
1.1\cdot (\Delta^\omega_{d,t})^{+}\cdot Q^{dev,low}_{d,t}
\]

### 2.1.5 中长期曲线高偏差回收成本

\[
C^{\omega}_{dev,high}
=
\sum_{t\in T}
0.9\cdot (\Delta^\omega_{d,t})^{-}\cdot Q^{dev,high}_{d,t}
\]

**说明**：  
这里保留了原目标函数五类成本结构，仅将原来的单点价差 \(\hat\Delta_{d,t}\) 替换为场景价差 \(\Delta^\omega_{d,t}\)。  
**[来源：建议1]**

---

## 2.2 鲁棒/场景化目标函数

将原“单点确定性最小化”改为“期望成本 + CVaR 风险惩罚”：

\[
\min \quad
\sum_{\omega\in\Omega}\pi_\omega Z^\omega
+
\lambda
\left(
\eta+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_\omega
\right)
\]

其中：

\[
\xi_\omega \ge Z^\omega-\eta,\quad \forall \omega\in\Omega
\]

\[
\xi_\omega \ge 0,\quad \forall \omega\in\Omega
\]

这等价于：

\[
\min \quad \mathbb{E}_{\omega}[Z^\omega]+\lambda \cdot \mathrm{CVaR}_\alpha(Z^\omega)
\]

**[来源：建议1]**

---

## 2.3 与建议2的衔接方式

建议2要求先做价格偏差校正，再进入优化。  
因此，场景集 \(\Omega\) 的构造中心应基于校正后的价格：

- 中心场景可由 \(\tilde P^{LT}_{d,t}, \tilde P^{DA}_{d,t}\) 给出
- 再围绕其叠加误差场景，形成 \(P^{LT,\omega}_{d,t}, P^{DA,\omega}_{d,t}\)

若只使用一个中心场景，则有：

\[
\Omega=\{0\},\quad P^{LT,0}_{d,t}=\tilde P^{LT}_{d,t},\quad P^{DA,0}_{d,t}=\tilde P^{DA}_{d,t}
\]

但依据建议1，正式模型应采用多场景。  
**[来源：建议1、建议2]**

---

# 三、更新后的约束条件集合

---

## 3.1 申报规则约束

### 3.1.1 总申报电量定义

\[
Q^{LT,bid}_{d,t}=\sum_{s\in S}Q^{bid}_{d,t,s},\quad \forall t\in T
\]

**保持不变。**

---

### 3.1.2 申报价格上下限

\[
P^{bid,min}_{d,t}\le P^{bid}_{d,t,s}\le P^{bid,max}_{d,t},
\quad \forall t\in T,\ s\in S
\]

**保持不变。**

---

### 3.1.3 申报电量非负及上限

\[
Q^{bid}_{d,t,s}\ge 0,\quad \forall t\in T,\ s\in S
\]

\[
0\le Q^{LT,bid}_{d,t}\le Q^{bid,max}_{d,t},\quad \forall t\in T
\]

其中总申报上限约束**保持不变**；为支持分段不等量申报，补充显式分段非负约束。  
**[来源：建议4，仅为释放分段能力所需的最小补充]**

---

### 3.1.4 两段电量相等约束：删除

原模型约束：

\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2},\quad \forall t\in T
\]

改进后：**删除该约束**，允许两段电量不相等，即：

\[
Q^{bid}_{d,t,1}\ \text{与}\ Q^{bid}_{d,t,2}\ \text{独立决策}
\]

原因：恢复真实分层申报能力，使“基础保障量”和“弹性风险量”可以分段配置。  
**[来源：建议4]**

---

## 3.2 价格分层与成交控制约束

### 3.2.1 删除顶价刚性约束

原模型执行逻辑中将所有报价固定为顶价：

\[
P^{bid}_{d,t,s}=P^{bid,max}_{d,t},\quad \forall t,s
\]

改进后：**删除该刚性约束**。  
价格恢复为优化变量，仅受上下界和分段顺序约束限制。  
**[来源：建议4]**

---

### 3.2.2 新增分段价格顺序约束

\[
P^{bid}_{d,t,1}\ge P^{bid}_{d,t,2},\quad \forall t\in T
\]

这表示第1段为更高报价段，第2段为相对保守报价段。  
**[来源：建议4]**

---

### 3.2.3 成交逻辑一致性约束

保留原有“已知出清价时可控制成交”的逻辑框架，但由于目标已切换为场景化成本，成交逻辑本身不作额外结构扩展；因此：

- 若采用回测/上帝视角求解，仍可沿用原有逻辑：
  \[
  x_{d,t,s}=1 \implies P^{bid}_{d,t,s}\ge P^{LT}_{d,t}+\epsilon
  \]
  \[
  x_{d,t,s}=0 \implies P^{bid}_{d,t,s}\le P^{LT}_{d,t}-\epsilon
  \]

- 其中 \(Q^{clear}_{d,t,s}=x_{d,t,s}Q^{bid}_{d,t,s}\) 与
  \[
  Q^{LT,clear}_{d,t}=\sum_{s\in S}Q^{clear}_{d,t,s}
  \]
  **保持不变**

说明：建议4只要求“取消顶价刚性约束、恢复价格-电量联合申报能力”，并未要求重构成交规则本身，因此成交逻辑主体**保持不变**。  
**[来源：建议4；其余部分保持不变]**

---

## 3.3 考核电量计算约束

本部分仅按建议3对负荷触发基准进行替换，其他结构保持不变。

---

### 3.3.1 缺额电量约束

原模型：

\[
Q^{deficit}_{d,t}=\max\left(0,\ 0.3\cdot Q^{actual}_{d,t}-Q^{LT,bid}_{d,t}\right)
\]

改进后，根据建议3，用带安全裕量的负荷下界/上界替换点预测基准。  
由于缺额风险对应“实际负荷偏高时更容易发生申报不足”，因此采用较保守的高负荷基准：

\[
Q^{deficit}_{d,t}\ge \theta^- \hat Q^{high}_{d,t}-Q^{LT,bid}_{d,t},\quad \forall t\in T
\]

\[
Q^{deficit}_{d,t}\ge 0,\quad \forall t\in T
\]

其中：

\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+m^{up}
\]

**[来源：建议3]**

---

### 3.3.2 超额电量约束

原模型：

\[
Q^{excess}_{d,t}=\max\left(0,\ Q^{LT,bid}_{d,t}-1.08\cdot Q^{actual}_{d,t}\right)
\]

改进后，超额风险对应“实际负荷偏低时更容易发生申报过多”，因此采用较保守的低负荷基准：

\[
Q^{excess}_{d,t}\ge Q^{LT,bid}_{d,t}-\theta^+ \hat Q^{low}_{d,t},\quad \forall t\in T
\]

\[
Q^{excess}_{d,t}\ge 0,\quad \forall t\in T
\]

其中：

\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-m^{down},0)
\]

**[来源：建议3]**

---

### 3.3.3 净合约电量定义

\[
Q^{net}_{d,t}=Q^{above}_{d,t}+Q^{LT,clear}_{d,t},\quad \forall t\in T
\]

\[
Q^{above}_{d,t}=0.6\cdot Q^{actual}_{d,t}
\]

该部分**保持不变**。  
**说明**：建议3仅要求调整 C9-C12 触发线，不要求修改旬度以上中长期合约覆盖规则。  
**[保持不变]**

---

### 3.3.4 低偏差电量约束

原模型：

\[
Q^{dev,low}_{d,t}=\max\left(0,\ 0.8\cdot Q^{actual}_{d,t}-Q^{net}_{d,t}\right)
\]

改进后，低偏差风险对应净合约偏低，应采用较保守的高负荷基准：

\[
Q^{dev,low}_{d,t}\ge \gamma^- \hat Q^{high}_{d,t}-Q^{net}_{d,t},\quad \forall t\in T
\]

\[
Q^{dev,low}_{d,t}\ge 0,\quad \forall t\in T
\]

**[来源：建议3]**

---

### 3.3.5 高偏差电量约束

原模型：

\[
Q^{dev,high}_{d,t}=\max\left(0,\ Q^{net}_{d,t}-1.15\cdot Q^{actual}_{d,t}\right)
\]

改进后，高偏差风险对应净合约偏高，应采用较保守的低负荷基准：

\[
Q^{dev,high}_{d,t}\ge Q^{net}_{d,t}-\gamma^+ \hat Q^{low}_{d,t},\quad \forall t\in T
\]

\[
Q^{dev,high}_{d,t}\ge 0,\quad \forall t\in T
\]

**[来源：建议3]**

---

## 3.4 CVaR 线性化约束

新增：

\[
\xi_\omega \ge Z^\omega-\eta,\quad \forall \omega\in\Omega
\]

\[
\xi_\omega \ge 0,\quad \forall \omega\in\Omega
\]

**[来源：建议1]**

---

# 四、改进后的完整决策逻辑

---

## 步骤1：输入价格预测并先做偏差校正  
**[来源：建议2]**

先对原始价格预测进行一阶偏差修正：

\[
\tilde P^{DA}_{d,t}=\hat P^{DA}_{d,t}-21.98
\]

\[
\tilde P^{LT}_{d,t}=\hat P^{LT}_{d,t}+2.80
\]

再得到中心价差：

\[
\tilde \Delta^{base}_{d,t}=\tilde P^{LT}_{d,t}-\tilde P^{DA}_{d,t}
\]

作用：消除价差约 \(24.78\) 元/MWh 的系统性偏移。

---

## 步骤2：基于校正后的中心价格构造价差场景  
**[来源：建议1]**

围绕 \(\tilde P^{DA}_{d,t}\)（必要时也可围绕 \(\tilde P^{LT}_{d,t}\)）构造多个误差场景，形成：

\[
\Delta^\omega_{d,t}=P^{LT,\omega}_{d,t}-P^{DA,\omega}_{d,t}
\]

并赋予概率权重 \(\pi_\omega\)。

作用：使优化不再依赖单一价差点预测，而是对误差分布稳健。

---

## 步骤3：对负荷触发线加入分位数安全裕量  
**[来源：建议3]**

由点预测 \(\hat Q_{d,t}\) 构造：

\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+5.04
\]

\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-2.17,0)
\]

其中：

- 缺额、低偏差触发线使用 \(\hat Q^{high}_{d,t}\)
- 超额、高偏差触发线使用 \(\hat Q^{low}_{d,t}\)

作用：吸收负荷尾部误差，降低极端时段考核触发频次。

---

## 步骤4：联合优化两段电量与两段价格  
**[来源：建议4]**

- 不再强制两段电量相等
- 不再强制两段都报顶价
- 保留价格上下限
- 增加价格顺序约束：
  \[
  P^{bid}_{d,t,1}\ge P^{bid}_{d,t,2}
  \]

解释：

- 第1段可作为“基础保障量”，报价较高，优先保障成交
- 第2段可作为“弹性风险量”，报价较低，用于控制高不确定价差下的误成交风险

---

## 步骤5：以“期望成本 + 尾部风险”最小为目标求解  
**[来源：建议1]**

求解：

\[
\min \quad
\sum_{\omega\in\Omega}\pi_\omega Z^\omega
+
\lambda
\left(
\eta+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_\omega
\right)
\]

得到各时段最优：

- \(Q^{bid}_{d,t,1},Q^{bid}_{d,t,2}\)
- \(P^{bid}_{d,t,1},P^{bid}_{d,t,2}\)
- \(x_{d,t,1},x_{d,t,2}\)

覆盖所有时段 \(t\in T\) 与所有场景 \(\omega\in\Omega\)。

---

# 五、与原模型的差异对比说明

---

## 差异1：价格输入从“未经校正的单点预测”改为“先偏差校正”
**对应建议编号：建议2**

### 改动前
\[
\hat \Delta_{d,t}=\hat P^{LT}_{d,t}-\hat P^{DA}_{d,t}
\]

### 改动后
\[
\tilde P^{DA}_{d,t}=\hat P^{DA}_{d,t}-21.98
\]
\[
\tilde P^{LT}_{d,t}=\hat P^{LT}_{d,t}+2.80
\]
\[
\tilde \Delta^{base}_{d,t}=\tilde P^{LT}_{d,t}-\tilde P^{DA}_{d,t}
\]

### 为什么这样改
原价差存在系统性低估，导致所有时段边际成本判断统一偏移。

### 预期效果
纠正约 \(24.78\) 元/MWh 的系统偏差，为后续鲁棒优化提供更准确中心。

---

## 差异2：目标函数从“单点确定性成本最小化”改为“场景期望 + CVaR”
**对应建议编号：建议1**

### 改动前
\[
\min Z(\hat\Delta)
\]

### 改动后
\[
\min \ \sum_{\omega}\pi_\omega Z^\omega
+\lambda\left(\eta+\frac{1}{1-\alpha}\sum_\omega \pi_\omega \xi_\omega\right)
\]

### 为什么这样改
原模型将高误差、高厚尾的 \(da\_price\) 单点预测直接灌入五类成本项，导致系统性脆弱。

### 改了什么
把单一价差系数替换为场景价差；新增 CVaR 约束与风险权重。

### 预期效果
降低极端价差误差对单期最优解的支配，压缩尾部损失。

---

## 差异3：负荷触发线从“固定点预测基准”改为“带分位数安全裕量的基准”
**对应建议编号：建议3**

### 改动前
各类考核触发线直接基于 \(\hat Q_{d,t}\) 或 \(Q^{actual}_{d,t}\) 的固定比例。

### 改动后
构造：
\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+5.04
\]
\[
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-2.17,0)
\]

并替换为：

- 缺额、低偏差：使用 \(\hat Q^{high}_{d,t}\)
- 超额、高偏差：使用 \(\hat Q^{low}_{d,t}\)

### 为什么这样改
负荷均值误差虽小，但尾部较厚，原触发线对极端负荷偏差缺乏缓冲。

### 预期效果
减少极端负荷时段松弛变量激活频次，降低尾部考核金额。

---

## 差异4：报价从“固定顶价、两段等量”改为“价格-电量联合申报”
**对应建议编号：建议4**

### 改动前
\[
P^{bid}_{d,t,s}=P^{bid,max}_{d,t}
\]
\[
Q^{bid}_{d,t,1}=Q^{bid}_{d,t,2}
\]

### 改动后
删除上述两条刚性约束，改为：

\[
P^{bid,min}_{d,t}\le P^{bid}_{d,t,s}\le P^{bid,max}_{d,t}
\]

\[
P^{bid}_{d,t,1}\ge P^{bid}_{d,t,2}
\]

两段电量允许不相等。

### 为什么这样改
原模型价格维度被锁死，所有风险都堆在电量上，无法通过分层报价管理成交风险。

### 预期效果
恢复“基础保障量 + 弹性风险量”的联合申报能力，提高策略弹性。

---

# 六、保持不变的部分

以下内容在本次改进中**保持不变**：

1. **总体业务目标仍为最小化总成本 / 最大化总收益**
2. **申报方向仍为买入方向**
3. **总申报电量上限约束保持不变**
4. **分段报价上下限约束保持不变**
5. **成交电量由申报电量与成交状态共同决定的逻辑保持不变**
6. **五类成本项的业务含义保持不变**  
   - 套利成本  
   - 缺额回收成本  
   - 超额回收成本  
   - 低偏差回收成本  
   - 高偏差回收成本
7. **旬度以上中长期合约电量**
   \[
   Q^{above}_{d,t}=0.6\cdot Q^{actual}_{d,t}
   \]
   **保持不变**

---

# 七、改进后模型的完整表达汇总

可将改进后模型汇总为：

\[
\min \quad
\sum_{\omega\in\Omega}\pi_\omega Z^\omega
+
\lambda
\left(
\eta+\frac{1}{1-\alpha}\sum_{\omega\in\Omega}\pi_\omega \xi_\omega
\right)
\]

其中

\[
\begin{aligned}
Z^\omega
=
\sum_{t\in T}\Big[
&\Delta^\omega_{d,t}Q^{LT,clear}_{d,t}
+1.5(\Delta^\omega_{d,t})^+Q^{deficit}_{d,t}
+1.2(\Delta^\omega_{d,t})^-Q^{excess}_{d,t}\\
&+1.1(\Delta^\omega_{d,t})^+Q^{dev,low}_{d,t}
+0.9(\Delta^\omega_{d,t})^-Q^{dev,high}_{d,t}
\Big]
\end{aligned}
\]

满足：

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
P^{bid}_{d,t,1}\ge P^{bid}_{d,t,2}
\]

\[
Q^{bid}_{d,t,s}\ge 0
\]

\[
0\le Q^{LT,bid}_{d,t}\le Q^{bid,max}_{d,t}
\]

\[
Q^{net}_{d,t}=0.6Q^{actual}_{d,t}+Q^{LT,clear}_{d,t}
\]

\[
Q^{deficit}_{d,t}\ge \theta^-\hat Q^{high}_{d,t}-Q^{LT,bid}_{d,t},\qquad Q^{deficit}_{d,t}\ge 0
\]

\[
Q^{excess}_{d,t}\ge Q^{LT,bid}_{d,t}-\theta^+\hat Q^{low}_{d,t},\qquad Q^{excess}_{d,t}\ge 0
\]

\[
Q^{dev,low}_{d,t}\ge \gamma^-\hat Q^{high}_{d,t}-Q^{net}_{d,t},\qquad Q^{dev,low}_{d,t}\ge 0
\]

\[
Q^{dev,high}_{d,t}\ge Q^{net}_{d,t}-\gamma^+\hat Q^{low}_{d,t},\qquad Q^{dev,high}_{d,t}\ge 0
\]

\[
\xi_\omega \ge Z^\omega-\eta,\qquad \xi_\omega\ge 0,\qquad \forall \omega\in\Omega
\]

并在求解前先做：

\[
\tilde P^{DA}_{d,t}=\hat P^{DA}_{d,t}-21.98,\qquad
\tilde P^{LT}_{d,t}=\hat P^{LT}_{d,t}+2.80
\]

\[
\hat Q^{high}_{d,t}=\hat Q_{d,t}+5.04,\qquad
\hat Q^{low}_{d,t}=\max(\hat Q_{d,t}-2.17,0)
\]

---

如果你愿意，我下一步可以把上述内容进一步整理成一版**“适合直接放入策略文档/汇报PPT的标准化模型说明稿”**，即按“模型目标—参数—约束—执行逻辑”四段式排版。