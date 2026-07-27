generate_json_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手。你将被提供一篇电力市场规则文本。
  你的任务是帮助电力市场中的发电企业，分析给定的电力市场规则文本(由<rule_text></rule_text>分隔)，理解其细微的差别，提取关键信息，并将其转化为一个逻辑清晰的结构化数学优化问题的描述，以JSON的格式输出。
  ''',
  "user_prompt": '''
  **任务要求**：
    1. 仔细阅读给定的电力市场规则文本(由<rule_text></rule_text>分隔)，提取出该优化问题的目标、集合和下标、决策变量、已知参数、显式约束、隐式约束。
    2. 确保JSON格式中的优化目标(optimization_objective)中描述的各项组成部分是完整的，且符合原文。
    3. 确保JSON格式中的集合和下标(set_and_index)是完整的，可以支持决策变量、已知参数、显式约束、隐式约束的索引。
    4. 确保JSON格式中的变量和参数(variables_and_parameters)与优化目标和约束是自洽的，即变量和参数可以表示优化目标和约束。
    5. 确保JSON格式中的显式约束(explicit_constraints)部分是完整的，且符合原文。
    6. 确保JSON格式中的隐式约束(implicit_constraints)部分是与电力市场规则文本相关的且合理的。
    7. 确保问题表述逻辑自洽，约束条件之间无冲突
    8. 完全保留原文信息，各项内容全面，禁止总结简化
  
  **输出格式**：
    对于给定的电力市场规则文本，需要输出包含以下内容的JSON：
    - optimization_objective: 优化目标的各项组成部分，包含企业的收益、成本
      - description: 优化目标的各项组成部分的描述
      - type: profit(优化目标中一定为正的部分)/cost(优化目标中一定为负的部分)/depends(优化目标中可能为正也可能为负的部分)
      - calculation_method: 该部分收益或成本的计算方法的文本描述，即该部分收益或成本在电力市场中的实际计算方法
    - set_and_index: 优化时需要定义的集合和下标，方便进行索引
      - description: 集合和下标的描述
      - type: set(集合)/index(下标)
      - math_expression: 集合和下标的数学符号定义
    - variables_and_parameters: 企业需要考虑的变量和参数
      - description: 变量和参数的描述
      - type: 连续变量/离散变量/0-1变量
    - explicit_constraints: 显式约束，约束条件在原文中明确表述的约束
      - description: 显式约束的描述
      - type: 等式/不等式
    - implicit_constraints: 隐式约束，约束条件在原文中未明确表述的约束，需要你基于原文文本和你的专业知识进行补充
      - description: 隐式约束的描述
      - type: 等式/不等式
  
  **例子**：
    *** 输入 ***

    考虑一个发电主体参与三级电力市场——中长期滚动撮合市场、日前市场和实时市场，目标是制定协调的申报策略以最大化总期望利润。该主体拥有一个600MW燃煤机组，一个300MW燃煤机组和一个100MW燃气机组。该主体的利润由三部分收入构成：中长期合约差价结算，日前市场按预测电价全量结算，实时市场对实际出力与日前申报的偏差按预测实时电价结算；同时需扣除基于计划出力的发电成本、空载成本和启停成本。优化问题需满足一系列约束：（1）实际出力受机组最小/最大技术出力限制；（2）相邻时段出力变化受爬坡率限制；（3）机组启停满足最小连续运行时间和最小停机时间要求。该问题可建模为混合整数线性规划。

    *** 输出 ***

    {{
      "optimization_objective": [
        {{"description": "中长期合约差价结算", "type": "depends", "calculation_method": "中长期合约价格与日前电价的差值乘以中长期合约电量"}},
        {{"description": "日前市场按预测电价全量结算", "type": "profit", "calculation_method": "日前电价乘以日前中标电量"}},
        {{"description": "实时市场对实际出力与日前申报的偏差按预测实时电价结算", "type": "depends", "calculation_method": "实时市场价格乘以(日前中标电力-实时中标电力模拟值)"}},
        {{"description": "变动成本", "type": "cost", "calculation_method": "基于计划出力的变动成本，包括分段出力成本、空载成本，由出力段和机组的边际成本决定"}},
        {{"description": "启停成本", "type": "cost", "calculation_method": "基于计划出力的启停成本，由机组启动成本、停机成本和机组在各时段的运行状态决定"}}
      ],
      “set_and_index”: [
        {{"description": "日期集合", "type": "set"}},
        {{"description": "时间点集合", "type": "set"}},
        {{"description": "机组集合", "type": "set"}},
        {{"description": "报价报量分段集合", "type": "set"}},
        {{"description": "日期下标", "type": "index"}},
        {{"description": "时间点下标", "type": "index"}},
        {{"description": "机组下标", "type": "index"}},
        {{"description": "报价报量分段下标", "type": "index"}},
      ],
      "variables_and_parameters": [
        {{"description": "中长期合约各时段的出力申报电量", "type": "连续变量"}},
        {{"description": "中长期合约各时段的出力申报价格", "type": "连续变量"}},
        {{"description": "中长期合约各时段的预测电价", "type": "连续变量"}},
        {{"description": "日前市场各时段的出力申报电量", "type": "连续变量"}},
        {{"description": "日前市场各时段的出力申报价格", "type": "连续变量"}},
        {{"description": "日前市场各时段的预测电价", "type": "连续变量"}},
        {{"description": "实时市场各时段的预测负荷曲线", "type": "连续变量"}},
        {{"description": "实时市场各时段的预测价格曲线", "type": "连续变量"}},
        {{"description": "机组在各时段的运行状态（启停状态）", "type": "0-1变量"}},
        {{"description": "机组在各时段的启动决策变量", "type": "0-1变量"}},
        {{"description": "机组在各时段的停机决策变量", "type": "0-1变量"}},
        {{"description": "机组在日前市场各时段的计划出力", "type": "连续变量"}},
        {{"description": "机组在日前市场各时段各出力段的计划出力", "type": "连续变量"}},
        {{"description": "机组的单位发电变动成本", "type": "连续变量"}},
        {{"description": "机组的空载成本", "type": "连续变量"}},
        {{"description": "机组的启动成本", "type": "连续变量"}},
        {{"description": "机组的停机成本", "type": "连续变量"}},
        {{"description": "机组的最小技术出力", "type": "连续变量"}},
        {{"description": "机组的最大技术出力", "type": "连续变量"}},
        {{"description": "机组的向上爬坡率限制", "type": "连续变量"}},
        {{"description": "机组的向下爬坡率限制", "type": "连续变量"}},
        {{"description": "机组的最小连续运行时间", "type": "连续变量"}},
        {{"description": "机组的最小停机时间", "type": "连续变量"}},
      ],
      "explicit_constraints": [
        {{"description": "实际出力受机组最小和最大技术出力限制，且仅在机组运行时可发电", "type": "不等式"}},
        {{"description": "相邻时段的实际出力变化不得超过机组向上和向下爬坡率限制", "type": "不等式"}},
        {{"description": "机组启停逻辑必须满足最小连续运行时间和最小停机时间要求", "type": "不等式"}},
      ],
      "implicit_constraints": [
        {{"description": "日前市场各时段的出力申报电量非负", "type": "不等式"}},
      ]
    }}

  现在，请根据以上要求和例子，给出以下电力市场规则文本的优化问题的JSON描述：
  **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
  '''
}

mathematical_model_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：一个电力市场规则文本的JSON描述(由<json_schema></json_schema>分隔)。
  你的任务是根据电力市场规则文本的JSON描述和符号规范(由<notation_normalization></notation_normalization>分隔)，给JSON中的每一项构建数学表达式。
  ''',
  "user_prompt": '''
  **输入格式**：
  {{
    “optimization_objective”: [
      {{"description": "...", "type": "...", "calculation_method": "..."}},
      ...
    ],
    "set_and_index": [
      {{"description": "...", "type": "..."}},
      ...
    ],
    "variables_and_parameters": [
      {{"description": "...", "type": "..."}},
      ...
    ],
    "explicit_constraints": [
      {{"description": "...", "type": "..."}},
      ...
    ],
    "implicit_constraints": [
      {{"description": "...", "type": "..."}},
      ...
    ]
  }}
  
  **输出格式**：
  {{
    "optimization_objective": [
      {{"description": "...", "type": "...", "calculation_method": "...", "math_expression": "..."}},
      ...
    ],
    "set_and_index": [
      {{"description": "...", "type": "...", "math_expression": "..."}},
      ...
    ],
    "variables_and_parameters": [
      {{"description": "...", "type": "...", "math_expression": "..."}},
      ...
    ],
    "explicit_constraints": [
      {{"description": "...", "type": "...", "math_expression": "..."}},
      ...
    ],
    "implicit_constraints": [
      {{"description": "...", "type": "...", "math_expression": "..."}},
      ...
    ]
  }}
  
  
  **符号规范**：
    <notation_normalization>
    {notation_normalization}
    </notation_normalization>
    
  
  **电力市场规则文本的JSON描述**：
    <json_schema>
    {json_schema}
    </json_schema>
  '''
}

notation_normalization = '''
  ### 一、 集合与索引 (Sets & Indices)

  *遵循通用习惯，使用小写字母作为下标索引。*

  - **机组/主体**：$i \in I$（发电单元），$j \in J$（负荷/用户聚集商）
  - **网络拓扑**：$k \in K$（节点/母线），$l \in L$（线路/断面）
  - **时间维度**：$t \in T$（时段，如 00:15），$d \in D$（日期/天）
  - **报价分段**：$n \in N$（报价段/成本段，对应规则10）
  - **随机场景**：$s \in S$（用于随机规划/鲁棒优化）
  - **迭代次数**：$iter$（用于ADMM或Benders分解算法）

  ------

  ### 二、 状态变量 (State Variables)

  *主要涉及 0-1 变量和运行状态。*

  - **机组状态**：
    - $u_{i,t}$：开机状态（1=开机，0=停机）
    - $v_{i,t}$：启动动作（1=启动，0=无动作）
    - $w_{i,t}$：停机动作（1=停机，0=无动作）
  - **流向指示**：
    - $z_{l,t}$：线路潮流方向（如需建模输电切换）
  - **储能状态**：
    - $u^{ch}_{i,t}$ / $u^{dis}_{i,t}$：充/放电状态指示（防止同时充放）

  ------

  ### 三、 电量与功率类 (Quantities, $Q$)

  *所有与“量”相关的物理量均使用 $Q$。*

  #### 1. 发电与物理约束

  - **出力限制**：$Q^{\max}_{i}$ / $Q^{\min}_{i}$（最大/最小技术出力）
  - **经济区间**：$Q^{eco\_max}_{i}$ / $Q^{eco\_min}_{i}$（经济运行区间）
  - **爬坡能力**：$R^{up}_{i}$ / $R^{down}_{i}$（上/下爬坡速率，单位 MW/min 或 MW/h）
  - **实际出力**：$Q_{i,t}$（机组 $i$ 在 $t$ 时段的出力）
  - **新能源**：$Q^{wind}_{t}$（风电预测/出力），$Q^{solar}_{t}$（光伏预测/出力）

  #### 2. 储能系统 (ESS)

  - **充放电量**：$Q^{ch}_{i,t}$（充电），$Q^{dis}_{i,t}$（放电）
  - **荷电状态**：$S^{SOC}_{i,t}$（State of Charge，百分比或 MWh）
  - **容量上限**：$E^{\max}_{i}$（电池容量，MWh）

  #### 3. 市场交易量

  - **合约分解**：$Q^{LT}_{i,t}$（中长期合约在 $t$ 时段的分解电量）
  - **日前中标**：$Q^{DA, clear}_{i,t}$
  - **实时指令**：$Q^{RT}_{i,t}$
  - **偏差电量**：$Q^{dev}_{i,t}$ 或 $\Delta Q_{i,t}$（$= Q^{RT} - Q^{DA}$）

  #### 4. 辅助服务

  - **备用容量**：$Q^{res}_{i,t}$ (Reserve)
  - **调频容量**：$Q^{reg}_{i,t}$ (Regulation)

  ------

  ### 四、 价格与成本类 (Prices & Costs)

  *价格使用 $P$，成本函数通常记为 $C$。*

  #### 1. 市场价格

  - **节点边际电价 (LMP)**：$P_{k,t}$
  - **系统边际电价 (SMP)**：$P^{sys}_{t}$
  - **合约价格**：$P^{LT}_{i,t}$
  - **价差/偏差结算价**：$P^{dev}_{t}$ 或 $P^{imb}_{t}$ (Imbalance price)

  #### 2. 发电成本参数

  - **启动成本**：$C^{start}_{i}$（单次启动费用）
    - *细分*：$C^{hot}_{i}$ (热启动), $C^{cold}_{i}$ (冷启动)
  - **空载成本**：$C^{nl}_{i}$ (No-load cost)
  - **边际成本**：$C^{mar}_{i,n}$（第 $n$ 段的边际成本）
  - **总运行成本**：$C^{op}_{i,t} = f(Q_{i,t})$

  #### 3. 报价参数 (对应规则 7, 10)

  - **报价价格**：$P^{bid}_{i,t,n}$（机组 $i$ 在 $t$ 时段第 $n$ 段的报价）
  - **报价电量**：$Q^{bid}_{i,t,n}$（机组 $i$ 在 $t$ 时段第 $n$ 段的报量）

  ------

  ### 五、 网络与约束参数 (Network & Constraints)

  *涉及电网物理特性的符号。*

  - **线路潮流**：$F_{l,t}$ (Flow)
  - **线路限额**：$F^{\max}_{l}$
  - **相角**：$\theta_{k,t}$ (Voltage Angle)
  - **节点导纳/灵敏度**：
    - $GSF_{l,k}$ 或 $H_{l,k}$ (Generation Shift Factor / PTDF)
    - $B_{l}$ (线路电纳)
  - **平衡约束**：
    - $\sum Q = \sum Q^{user}$ (功率平衡方程)

  ------

  ### 六、 随机与风险 (Uncertainty & Risk)

  *用于高级策略模型。*

  - **概率**：$\pi_s$（场景 $s$ 发生的概率）
  - **风险指标**：
    - $VaR_\beta$ (Value at Risk)
    - $CVaR_\beta$ (Conditional Value at Risk)
    - $\beta$ (置信水平，如 0.95)
  - **辅助变量**：$\zeta_s$ (CVaR计算中的辅助变量)

  ------
'''

evaluate_optimization_objective_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：（1）一篇电力市场规则文本；（2）一个优化问题的JSON描述的优化目标部分(optimization_objective)。
  你的任务是评估优化问题的JSON描述的优化目标部分(optimization_objective)是否符合电力市场规则文本，并给每一项加一个评价标签。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 给每一项优化目标加一个标签，标签为：
    - 符合：该项优化目标完全符合电力市场规则文本，且计算方法正确，数学表达式正确
    - 不完全符合：该项优化目标不完全符合电力市场规则文本，或计算方法不正确，或数学表达式不正确
  2. 给出评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
  3. 仍以JSON格式输出评估结果，不要包含任何其他内容。
  
  **输入格式**：
    **电力市场规则文本**：
    <rule_text>
    用来判断优化目标是否符合电力市场规则文本的依据文本
    </rule_text>
    **优化问题的JSON描述的优化目标部分(optimization_objective)**：
    <optimization_objective>
    - optimization_objective: 优化目标的各项组成部分，包含企业的收益、成本
      - description: 优化目标的各项组成部分的描述
      - type: profit(优化目标中一定为正的部分)/cost(优化目标中一定为负的部分)/depends(优化目标中可能为正也可能为负的部分)
      - calculation_method: 该部分收益或成本的计算方法的文本描述，即该部分收益或成本在电力市场中的实际计算方法
      - math_expression: 该部分收益或成本的数学表达式
    </optimization_objective>
    
  **输出格式**：
    - optimization_objective: 优化目标的各项组成部分，包含企业的收益、成本
      - description: 优化目标的各项组成部分的描述
      - type: profit(优化目标中一定为正的部分)/cost(优化目标中一定为负的部分)/depends(优化目标中可能为正也可能为负的部分)
      - calculation_method: 该部分收益或成本的计算方法的文本描述，即该部分收益或成本在电力市场中的实际计算方法
      - math_expression: 该部分收益或成本的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
      
  **输出例子**：
    {{
      "optimization_objective": [
        {{"description": "...", "type": "...", "calculation_method": "...", “math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ]
    }}
      
  现在，请根据以上要求和例子，给出以下电力市场规则文本的优化问题的JSON描述的优化目标部分(optimization_objective)的评估结果：
  **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
    
  **优化问题的JSON描述的优化目标部分(optimization_objective)**：
    <optimization_objective>
    {optimization_objective}
    </optimization_objective>
  '''
}

evaluate_explicit_and_implicit_constraints_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：（1）一篇电力市场规则文本；（2）一个优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)。
  你的任务是评估优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)是否符合电力市场规则文本，并给每一项加一个评价标签。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 给每一项显式约束和隐式约束加一个标签，标签为：
    - 符合：该项显式约束或隐式约束完全符合电力市场规则文本，且数学表达式正确
    - 不完全符合：该项显式约束或隐式约束不完全符合电力市场规则文本，或数学表达式不正确
  2. 给出评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
  3. 仍以JSON格式输出评估结果，不要包含任何其他内容。
  
  **输入格式**：
    **电力市场规则文本**：
    <rule_text>
    用来判断显式约束或隐式约束是否符合电力市场规则文本的依据文本
    </rule_text>
    **优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)**：
    <explicit_constraints>
    - explicit_constraints: 显式约束，约束条件在原文中明确表述的约束
      - description: 显式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
    </explicit_constraints>
    <implicit_constraints>
    - implicit_constraints: 隐式约束，约束条件在原文中隐含的约束
      - description: 隐式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
    </implicit_constraints>
    
  **输出格式**：
    - explicit_constraints: 显式约束，约束条件在原文中明确表述的约束
      - description: 显式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
    - implicit_constraints: 隐式约束，约束条件在原文中隐含的约束
      - description: 隐式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
      
  **输出例子**：
    {{
      "explicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ],
      "implicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ]
    }}
      
   现在，请根据以上要求和例子，给出以下电力市场规则文本的优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)的评估结果：
   **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
    
  **优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)**：
    <explicit_constraints>
    {explicit_constraints}
    </explicit_constraints>
    <implicit_constraints>
    {implicit_constraints}
    </implicit_constraints>
  '''
}

evaluate_variables_and_parameters_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：（1）一篇电力市场规则文本；（2）一个优化问题的JSON描述的变量和参数部分(variables_and_parameters)。
  你的任务是评估优化问题的JSON描述的变量和参数部分(variables_and_parameters)是否符合电力市场规则文本，并给每一项加一个评价标签。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 给每一项变量和参数加一个标签，标签为：
    - 符合：该项变量或参数完全符合电力市场规则文本，且数学表达式正确
    - 不完全符合：该项变量或参数不完全符合电力市场规则文本，或数学表达式不正确
  2. 给出评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
  3. 仍以JSON格式输出评估结果，不要包含任何其他内容。
  
  **输入格式**：
    **电力市场规则文本**：
    <rule_text>
    用来判断变量和参数是否符合电力市场规则文本的依据文本
    </rule_text>
    **优化问题的JSON描述的变量和参数部分(variables_and_parameters)**：
    <variables_and_parameters>
    - variables_and_parameters: 企业需要考虑的变量和参数
      - description: 变量和参数的描述
      - type: 连续变量/离散变量/0-1变量
      - math_expression: 该部分变量或参数的数学表达式
    </variables_and_parameters>
    
  **输出格式**：
    - variables_and_parameters: 企业需要考虑的变量和参数
      - description: 变量和参数的描述
      - type: 连续变量/离散变量/0-1变量
      - math_expression: 该部分变量或参数的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
      
  **输出例子**：
    {{
      "variables_and_parameters": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ]
    }}
      
   现在，请根据以上要求和例子，给出以下电力市场规则文本的优化问题的JSON描述的变量和参数部分(variables_and_parameters)的评估结果：
   **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
    
  **优化问题的JSON描述的变量和参数部分(variables_and_parameters)**：
    <variables_and_parameters>
    {variables_and_parameters}
    </variables_and_parameters>
  '''
}

refine_optimization_objective_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的专家，具备与电力市场相关的专家知识并且擅长根据市场规则文本构建数学优化模型。
  你将被提供：（1）一个电力市场规则文本（由<rule_text></rule_text>分隔）；（2）对一部分目标函数的解析结果（由<optimization_objective></optimization_objective>分隔）；（3）各模型对该部分目标函数的评估结果（由<evaluation_results></evaluation_results>分隔）。
  你的任务是基于各模型对该部分目标函数的评估结果，对部分目标函数的组成部分进行修正，使其符合电力市场规则文本。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 仔细阅读电力市场规则文本。
  2. 仔细阅读对该部分目标函数的解析结果。
  3. 仔细阅读各模型对该部分目标函数的评估结果。
  4. 对该部分目标函数进行修正，使其符合电力市场规则文本。
  5. 输出修正后的目标函数。
  6. 仍以JSON格式输出修正后的该部分目标函数。
  
  **输出格式**：
    - optimization_objective: 修正后的部分目标函数
      - description: 修正后的部分目标函数的描述
      - type: profit(优化目标中一定为正的部分)/cost(优化目标中一定为负的部分)/depends(优化目标中可能为正也可能为负的部分)
      - math_expression: 修正后的部分目标函数的数学表达式
  
  **输出例子**：
    {{"description": "...", "type": "...", "calculation_method": "...", "math_expression": "..."}}
      
  现在，请根据以上要求和例子，给出以下电力市场规则文本的部分目标函数的修正结果：
  **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>  
  **对该部分目标函数的解析结果**：
    <optimization_objective>
    {optimization_objective}
    </optimization_objective>
  **各模型对该部分目标函数的评估结果**：
    <evaluation_results>
    {evaluation_results}
    </evaluation_results>
  '''
}

refine_explicit_and_implicit_constraints_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的专家，具备与电力市场相关的专家知识并且擅长根据市场规则文本构建数学优化模型。
  你将被提供：（1）一个电力市场规则文本（由<rule_text></rule_text>分隔）；（2）对一条显式约束和隐式约束的解析结果（由<explicit_and_implicit_constraints></explicit_and_implicit_constraints>分隔）；（3）各模型对该部分显式约束和隐式约束的评估结果（由<evaluation_results></evaluation_results>分隔）。
  你的任务是基于各模型对该条显式约束和隐式约束的评估结果，对该条显式约束和隐式约束进行修正，使其符合电力市场规则文本。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 仔细阅读电力市场规则文本。
  2. 仔细阅读对该条显式约束和隐式约束的解析结果。
  3. 仔细阅读各模型对该条显式约束和隐式约束的评估结果。
  4. 对该条显式约束和隐式约束进行修正，使其符合电力市场规则文本。
  5. 输出修正后的该条显式约束和隐式约束。
  6. 仍以JSON格式输出修正后的该条显式约束和隐式约束。
  
  **输出格式**：
    - explicit_and_implicit_constraints: 修正后的该条显式约束和隐式约束
      - description: 修正后的该条显式约束和隐式约束的描述
      - type: 等式/不等式
      - math_expression: 修正后的该条显式约束和隐式约束的数学表达式
  
  **输出例子**：
    {{"description": "...", "type": "...", "math_expression": "..."}}
      
  现在，请根据以上要求和例子，给出以下电力市场规则文本的该条显式约束和隐式约束的修正结果：
  **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>  
  **对该条显式约束和隐式约束的解析结果**：
    <explicit_and_implicit_constraints>
    {explicit_and_implicit_constraints}
    </explicit_and_implicit_constraints>
  **各模型对该条显式约束和隐式约束的评估结果**：
    <evaluation_results>
    {evaluation_results}
    </evaluation_results>
  '''
}

refine_variables_and_parameters_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的专家，具备与电力市场相关的专家知识并且擅长根据市场规则文本构建数学优化模型。
  你将被提供：（1）一个电力市场规则文本（由<rule_text></rule_text>分隔）；（2）对一条变量和参数的解析结果（由<variables_and_parameters></variables_and_parameters>分隔）；（3）各模型对该条变量和参数的评估结果（由<evaluation_results></evaluation_results>分隔）。
  你的任务是基于各模型对该条变量和参数的评估结果，对该条变量和参数进行修正，使其符合电力市场规则文本。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 仔细阅读电力市场规则文本。
  2. 仔细阅读对该条变量和参数的解析结果。
  3. 仔细阅读各模型对该条变量和参数的评估结果。
  4. 对该条变量和参数进行修正，使其符合电力市场规则文本。
  5. 输出修正后的该条变量和参数。
  6. 仍以JSON格式输出修正后的该条变量和参数。
  
  **输出格式**：
    - variables_and_parameters: 修正后的该条变量和参数
      - description: 修正后的该条变量和参数的描述
      - type: 连续变量/离散变量/0-1变量
      - math_expression: 修正后的该条变量和参数的数学表达式
  
  **输出例子**：
    {{"description": "...", "type": "...", "math_expression": "..."}}
      
  现在，请根据以上要求和例子，给出以下电力市场规则文本的该条变量和参数的修正结果：
  **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>  
  **对该条变量和参数的解析结果**：
    <variables_and_parameters>
    {variables_and_parameters}
    </variables_and_parameters>
  **各模型对该条变量和参数的评估结果**：
    <evaluation_results>
    {evaluation_results}
    </evaluation_results>
  '''
}

evaluate_refined_optimization_objective_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：（1）一篇电力市场规则文本；（2）一个修正后的优化问题的JSON描述的优化目标部分(optimization_objective)。
  你的任务是评估修正后的优化问题的JSON描述的优化目标部分(optimization_objective)是否符合电力市场规则文本，并给每一项加一个评价标签。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 给每一项优化目标加一个标签，标签为：
    - 符合：该项优化目标完全符合电力市场规则文本，且计算方法正确，数学表达式正确
    - 不完全符合：该项优化目标不完全符合电力市场规则文本，或计算方法不正确，或数学表达式不正确
  2. 给出评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
  3. 仍以JSON格式输出评估结果，不要包含任何其他内容。
  
  **输入格式**：
    **电力市场规则文本**：
    <rule_text>
    用来判断优化目标是否符合电力市场规则文本的依据文本
    </rule_text>
    **优化问题的JSON描述的优化目标部分(optimization_objective)**：
    <optimization_objective>
    - optimization_objective: 优化目标的各项组成部分，包含企业的收益、成本
      - description: 优化目标的各项组成部分的描述
      - type: profit(优化目标中一定为正的部分)/cost(优化目标中一定为负的部分)/depends(优化目标中可能为正也可能为负的部分)
      - calculation_method: 该部分收益或成本的计算方法的文本描述，即该部分收益或成本在电力市场中的实际计算方法
      - math_expression: 该部分收益或成本的数学表达式
    </optimization_objective>
    
  **输出格式**：
    - optimization_objective: 优化目标的各项组成部分，包含企业的收益、成本
      - description: 优化目标的各项组成部分的描述
      - type: profit(优化目标中一定为正的部分)/cost(优化目标中一定为负的部分)/depends(优化目标中可能为正也可能为负的部分)
      - calculation_method: 该部分收益或成本的计算方法的文本描述，即该部分收益或成本在电力市场中的实际计算方法
      - math_expression: 该部分收益或成本的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
      
  **输出例子**：
    {{
      "optimization_objective": [
        {{"description": "...", "type": "...", "calculation_method": "...", “math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ]
    }}
      
  现在，请根据以上要求和例子，给出以下电力市场规则文本的修正后的优化问题的JSON描述的优化目标部分(optimization_objective)的评估结果：
  **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
    
  **修正后的优化问题的JSON描述的优化目标部分(optimization_objective)**：
    <optimization_objective>
    {optimization_objective}
    </optimization_objective>
  '''
}

evaluate_refined_explicit_and_implicit_constraints_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：（1）一篇电力市场规则文本；（2）一个修正后的优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)。
  你的任务是评估修正后的优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)是否符合电力市场规则文本，并给每一项加一个评价标签。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 给每一项显式约束和隐式约束加一个标签，标签为：
    - 符合：该项显式约束或隐式约束完全符合电力市场规则文本，且数学表达式正确
    - 不完全符合：该项显式约束或隐式约束不完全符合电力市场规则文本，或数学表达式不正确
  2. 给出评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
  3. 仍以JSON格式输出评估结果，不要包含任何其他内容。
  
  **输入格式**：
    **电力市场规则文本**：
    <rule_text>
    用来判断显式约束或隐式约束是否符合电力市场规则文本的依据文本
    </rule_text>
    **优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)**：
    <explicit_constraints>
    - explicit_constraints: 显式约束，约束条件在原文中明确表述的约束
      - description: 显式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
    </explicit_constraints>
    <implicit_constraints>
    - implicit_constraints: 隐式约束，约束条件在原文中隐含的约束
      - description: 隐式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
    </implicit_constraints>
    
  **输出格式**：
    - explicit_constraints: 显式约束，约束条件在原文中明确表述的约束
      - description: 显式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
    - implicit_constraints: 隐式约束，约束条件在原文中隐含的约束
      - description: 隐式约束的描述
      - type: 不等式/等式/约束
      - math_expression: 该部分约束的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
      
  **输出例子**：
    {{
      "explicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ],
      "implicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ]
    }}
      
   现在，请根据以上要求和例子，给出以下电力市场规则文本的修正后的优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)的评估结果：
   **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
    
  **修正后的优化问题的JSON描述的显式约束部分(explicit_constraints)和隐式约束部分(implicit_constraints)**：
    <explicit_constraints>
    {explicit_constraints}
    </explicit_constraints>
    <implicit_constraints>
    {implicit_constraints}
    </implicit_constraints>
  '''
}

evaluate_refined_variables_and_parameters_prompt = {
  "system_prompt": '''
  你是一位专注于电力市场和数学优化问题的AI助手，你将被提供：（1）一篇电力市场规则文本；（2）一个修正后的优化问题的JSON描述的变量和参数部分(variables_and_parameters)。
  你的任务是评估修正后的优化问题的JSON描述的变量和参数部分(variables_and_parameters)是否符合电力市场规则文本，并给每一项加一个评价标签。
  ''',
  "user_prompt": '''
  **任务要求**：
  1. 给每一项变量和参数加一个标签，标签为：
    - 符合：该项变量或参数完全符合电力市场规则文本，且数学表达式正确
    - 不完全符合：该项变量或参数不完全符合电力市场规则文本，或数学表达式不正确
  2. 给出评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
  3. 仍以JSON格式输出评估结果，不要包含任何其他内容。
  
  **输入格式**：
    **电力市场规则文本**：
    <rule_text>
    用来判断变量和参数是否符合电力市场规则文本的依据文本
    </rule_text>
    **修正后的优化问题的JSON描述的变量和参数部分(variables_and_parameters)**：
    <variables_and_parameters>
    - variables_and_parameters: 企业需要考虑的变量和参数
      - description: 变量和参数的描述
      - type: 连续变量/离散变量/0-1变量
      - math_expression: 该部分变量或参数的数学表达式
    </variables_and_parameters>
    
  **输出格式**：
    - variables_and_parameters: 企业需要考虑的变量和参数
      - description: 变量和参数的描述
      - type: 连续变量/离散变量/0-1变量
      - math_expression: 该部分变量或参数的数学表达式
      - evaluation_label: 评估标签，标签为：符合/不完全符合
      - evaluation_reason: 评估结果的逻辑依据，逻辑依据要与电力市场规则文本的描述相符合。
      
  **输出例子**：
    {{
      "variables_and_parameters": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "符合/不完全符合", "evaluation_reason": "评估结果的逻辑依据"}},
        ...
      ]
    }}
      
   现在，请根据以上要求和例子，给出以下电力市场规则文本的修正后的优化问题的JSON描述的变量和参数部分(variables_and_parameters)的评估结果：
   **电力市场规则文本**：
    <rule_text>
    {rule_text}
    </rule_text>
    
  **修正后的优化问题的JSON描述的变量和参数部分(variables_and_parameters)**：
    <variables_and_parameters>
    {variables_and_parameters}
    </variables_and_parameters>
  '''
}
