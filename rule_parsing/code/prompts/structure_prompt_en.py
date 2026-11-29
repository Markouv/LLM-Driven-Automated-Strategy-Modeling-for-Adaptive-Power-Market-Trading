generate_json_prompt = {
  "system_prompt": '''
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with a text of electricity market rules.
  Your task is to help power generation companies in the electricity market by analyzing the given electricity market rule text (delimited by <rule_text></rule_text>), understanding its nuances, extracting key information, and transforming it into a logically clear structured mathematical optimization problem description, output in JSON format.
  ''',
  "user_prompt": '\n  **Task Requirements**:\n    1. Carefully read the given electricity market rule text (delimited by <rule_text></rule_text>), and code/attribution/code/llm/extract the optimization objective, sets and indices, decision variables, known parameters, explicit constraints, and implicit constraints of the optimization problem.\n    2. Ensure that the components described in the optimization_objective in the JSON format are complete and consistent with the original text.\n    3. Ensure that the set_and_index in the JSON format is complete and can support the indexing of decision variables, known parameters, explicit constraints, and implicit constraints.\n    4. Ensure that the variables_and_parameters in the JSON format are self-consistent with the optimization objective and constraints, i.e., the variables and parameters can represent the optimization objective and constraints.\n    5. Ensure that the explicit_constraints section in the JSON format is complete and consistent with the original text.\n    6. Ensure that the implicit_constraints section in the JSON format is relevant to the electricity market rule text and reasonable.\n    7. Ensure the problem formulation is logically self-consistent with no conflicts between constraints.\n    8. Fully preserve the original information; all content must be comprehensive — summarization or simplification is strictly prohibited.\n  \n  **Output Format**:\n    For the given electricity market rule text, output a JSON containing the following:\n    - optimization_objective: The components of the optimization objective, including the company\'s revenues and costs\n      - description: Description of each component of the optimization objective\n      - type: profit (components that are always positive in the objective) / cost (components that are always negative in the objective) / depends (components that can be either positive or negative in the objective)\n      - calculation_method: A textual description of the calculation method for that revenue or cost component, i.e., the actual calculation method for that revenue or cost in the electricity market\n    - set_and_index: Sets and indices that need to be defined for optimization, to facilitate indexing\n      - description: Description of the set or index\n      - type: set / index\n      - math_expression: Mathematical symbol definition of the set or index\n    - variables_and_parameters: Variables and parameters that the company needs to consider\n      - description: Description of the variable or parameter\n      - type: continuous variable / discrete variable / binary variable\n    - explicit_constraints: Explicit constraints that are clearly stated in the original text\n      - description: Description of the explicit constraint\n      - type: equality / inequality\n    - implicit_constraints: Implicit constraints that are not explicitly stated in the original text, which you need to supplement based on the original text and your professional knowledge\n      - description: Description of the implicit constraint\n      - type: equality / inequality\n  \n  **Example**:\n    *** Input ***\n\n    Consider a power generation entity participating in a three-level electricity market — the medium-to-long-term rolling matching market, the day-ahead market, and the real-time market — with the goal of formulating a coordinated bidding strategy to maximize total expected profit. The entity owns one 600MW coal-fired unit, one 300MW coal-fired unit, and one 100MW gas-fired unit. The entity\'s profit consists of three revenue components: medium-to-long-term contract settlement based on price differences, full settlement in the day-ahead market at the forecasted electricity price, and real-time market settlement for deviations between actual output and day-ahead declared output at the forecasted real-time electricity price; costs include generation costs, no-load costs, and start-up/shut-down costs based on planned output. The optimization problem must satisfy a series of constraints: (1) actual output is subject to the minimum/maximum technical output limits of the unit; (2) output changes between adjacent time periods are subject to ramp rate limits; (3) unit start-up and shut-down must satisfy minimum continuous operating time and minimum downtime requirements. This problem can be modeled as a mixed-integer linear program.\n\n    *** Output ***\n\n    {{\n      "optimization_objective": [\n        {{"description": "Medium-to-long-term contract settlement based on price differences", "type": "depends", "calculation_method": "The difference between the medium-to-long-term contract price and the day-ahead electricity price multiplied by the medium-to-long-term contract volume"}},\n        {{"description": "Full settlement in the day-ahead market at the forecasted electricity price", "type": "profit", "calculation_method": "Day-ahead electricity price multiplied by the day-ahead cleared volume"}},\n        {{"description": "Real-time market settlement for deviations between actual output and day-ahead declared output at the forecasted real-time electricity price", "type": "depends", "calculation_method": "Real-time market price multiplied by (day-ahead cleared power minus simulated real-time cleared power)"}},\n        {{"description": "Variable costs", "type": "cost", "calculation_method": "Variable costs based on planned output, including segmented output costs and no-load costs, determined by output segments and the marginal cost of the unit"}},\n        {{"description": "Start-up/shut-down costs", "type": "cost", "calculation_method": "Start-up/shut-down costs based on planned output, determined by the unit\'s start-up cost, shut-down cost, and the unit\'s operating status in each time period"}}\n      ],\n      "set_and_index": [\n        {{"description": "Set of dates", "type": "set"}},\n        {{"description": "Set of time points", "type": "set"}},\n        {{"description": "Set of units", "type": "set"}},\n        {{"description": "Set of bidding segments", "type": "set"}},\n        {{"description": "Date index", "type": "index"}},\n        {{"description": "Time point index", "type": "index"}},\n        {{"description": "Unit index", "type": "index"}},\n        {{"description": "Bidding segment index", "type": "index"}},\n      ],\n      "variables_and_parameters": [\n        {{"description": "Declared output volume of medium-to-long-term contracts in each time period", "type": "continuous variable"}},\n        {{"description": "Declared output price of medium-to-long-term contracts in each time period", "type": "continuous variable"}},\n        {{"description": "Forecasted electricity price of medium-to-long-term contracts in each time period", "type": "continuous variable"}},\n        {{"description": "Declared output volume in the day-ahead market in each time period", "type": "continuous variable"}},\n        {{"description": "Declared output price in the day-ahead market in each time period", "type": "continuous variable"}},\n        {{"description": "Forecasted electricity price in the day-ahead market in each time period", "type": "continuous variable"}},\n        {{"description": "Forecasted load curve in the real-time market in each time period", "type": "continuous variable"}},\n        {{"description": "Forecasted price curve in the real-time market in each time period", "type": "continuous variable"}},\n        {{"description": "Operating status (on/off status) of each unit in each time period", "type": "binary variable"}},\n        {{"description": "Start-up decision variable for each unit in each time period", "type": "binary variable"}},\n        {{"description": "Shut-down decision variable for each unit in each time period", "type": "binary variable"}},\n        {{"description": "Planned output of each unit in the day-ahead market in each time period", "type": "continuous variable"}},\n        {{"description": "Planned output of each unit in each output segment in the day-ahead market in each time period", "type": "continuous variable"}},\n        {{"description": "Unit variable generation cost per unit of output", "type": "continuous variable"}},\n        {{"description": "No-load cost of each unit", "type": "continuous variable"}},\n        {{"description": "Start-up cost of each unit", "type": "continuous variable"}},\n        {{"description": "Shut-down cost of each unit", "type": "continuous variable"}},\n        {{"description": "Minimum technical output of each unit", "type": "continuous variable"}},\n        {{"description": "Maximum technical output of each unit", "type": "continuous variable"}},\n        {{"description": "Upward ramp rate limit of each unit", "type": "continuous variable"}},\n        {{"description": "Downward ramp rate limit of each unit", "type": "continuous variable"}},\n        {{"description": "Minimum continuous operating time of each unit", "type": "continuous variable"}},\n        {{"description": "Minimum downtime of each unit", "type": "continuous variable"}},\n      ],\n      "explicit_constraints": [\n        {{"description": "Actual output is subject to the minimum and maximum technical output limits of the unit, and power can only be generated when the unit is operating", "type": "inequality"}},\n        {{"description": "Changes in actual output between adjacent time periods must not exceed the unit\'s upward and downward ramp rate limits", "type": "inequality"}},\n        {{"description": "Unit start-up and shut-down logic must satisfy the minimum continuous operating time and minimum downtime requirements", "type": "inequality"}},\n      ],\n      "implicit_constraints": [\n        {{"description": "Declared output volume in the day-ahead market in each time period must be non-negative", "type": "inequality"}},\n      ]\n    }}\n\n  Now, based on the above requirements and example, provide the JSON description of the optimization problem for the following electricity market rule text:\n  **Electricity Market Rule Text**:\n    <rule_text>\n    {rule_text}\n    </rule_text>\n  '
}

mathematical_model_prompt = {
  "system_prompt": '''
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: a JSON description of an electricity market rule text (delimited by <json_schema></json_schema>).
  Your task is to construct a mathematical expression for each item in the JSON based on the JSON description of the electricity market rule text and the notation normalization (delimited by <notation_normalization></notation_normalization>).
  ''',
  "user_prompt": '''
  **Input Format**:
  {{
    "optimization_objective": [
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
  
  **Output Format**:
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
  
  
  **Notation Normalization**:
    <notation_normalization>
    {notation_normalization}
    </notation_normalization>
    
  
  **JSON Description of the Electricity Market Rule Text**:
    <json_schema>
    {json_schema}
    </json_schema>
  '''
}

notation_normalization = '''
  ### I. Sets & Indices

  *Following common conventions, lowercase letters are used as subscript indices.*

  - **Units/Entities**: $i \in I$ (generation units), $j \in J$ (load/demand aggregators)
  - **Network Topology**: $k \in K$ (nodes/buses), $l \in L$ (lines/corridors)
  - **Time Dimension**: $t \in T$ (time period, e.g., 00:15), $d \in D$ (date/day)
  - **Bidding Segments**: $n \in N$ (bidding segment/cost segment, corresponding to Rule 10)
  - **Stochastic Scenarios**: $s \in S$ (used for stochastic programming/robust optimization)
  - **Iteration Count**: $iter$ (used for ADMM or Benders decomposition algorithms)

  ------

  ### II. State Variables

  *Primarily involves binary variables and operating states.*

  - **Unit Status**:
    - $u_{i,t}$: on/off status (1 = on, 0 = off)
    - $v_{i,t}$: start-up action (1 = start up, 0 = no action)
    - $w_{i,t}$: shut-down action (1 = shut down, 0 = no action)
  - **Flow Direction Indicator**:
    - $z_{l,t}$: line power flow direction (if transmission switching needs to be modeled)
  - **Energy Storage Status**:
    - $u^{ch}_{i,t}$ / $u^{dis}_{i,t}$: charging/discharging status indicator (to prevent simultaneous charging and discharging)

  ------

  ### III. Quantities & Power ($Q$)

  *All physical quantities related to "volume" use $Q$.*

  #### 1. Generation & Physical Constraints

  - **Output Limits**: $Q^{\max}_{i}$ / $Q^{\min}_{i}$ (maximum/minimum technical output)
  - **Economic Range**: $Q^{eco\_max}_{i}$ / $Q^{eco\_min}_{i}$ (economic operating range)
  - **Ramp Capability**: $R^{up}_{i}$ / $R^{down}_{i}$ (upward/downward ramp rate, unit: MW/min or MW/h)
  - **Actual Output**: $Q_{i,t}$ (output of unit $i$ in time period $t$)
  - **Renewable Energy**: $Q^{wind}_{t}$ (wind power forecast/output), $Q^{solar}_{t}$ (solar PV forecast/output)

  #### 2. Energy Storage System (ESS)

  - **Charge/Discharge Volume**: $Q^{ch}_{i,t}$ (charging), $Q^{dis}_{i,t}$ (discharging)
  - **State of Charge**: $S^{SOC}_{i,t}$ (State of Charge, in percentage or MWh)
  - **Capacity Limit**: $E^{\max}_{i}$ (battery capacity, MWh)

  #### 3. Market Transaction Volumes

  - **Contract Decomposition**: $Q^{LT}_{i,t}$ (decomposed volume of medium-to-long-term contracts in time period $t$)
  - **Day-Ahead Cleared Volume**: $Q^{DA, clear}_{i,t}$
  - **Real-Time Dispatch**: $Q^{RT}_{i,t}$
  - **Deviation Volume**: $Q^{dev}_{i,t}$ or $\Delta Q_{i,t}$ ($= Q^{RT} - Q^{DA}$)

  #### 4. Ancillary Services

  - **Reserve Capacity**: $Q^{res}_{i,t}$ (Reserve)
  - **Regulation Capacity**: $Q^{reg}_{i,t}$ (Regulation)

  ------

  ### IV. Prices & Costs

  *Prices use $P$; cost functions are typically denoted as $C$.*

  #### 1. Market Prices

  - **Locational Marginal Price (LMP)**: $P_{k,t}$
  - **System Marginal Price (SMP)**: $P^{sys}_{t}$
  - **Contract Price**: $P^{LT}_{i,t}$
  - **Price Spread/Imbalance Settlement Price**: $P^{dev}_{t}$ or $P^{imb}_{t}$ (Imbalance price)

  #### 2. Generation Cost Parameters

  - **Start-Up Cost**: $C^{start}_{i}$ (cost per start-up event)
    - *Subcategories*: $C^{hot}_{i}$ (hot start), $C^{cold}_{i}$ (cold start)
  - **No-Load Cost**: $C^{nl}_{i}$ (No-load cost)
  - **Marginal Cost**: $C^{mar}_{i,n}$ (marginal cost of segment $n$)
  - **Total Operating Cost**: $C^{op}_{i,t} = f(Q_{i,t})$

  #### 3. Bidding Parameters (corresponding to Rules 7, 10)

  - **Bid Price**: $P^{bid}_{i,t,n}$ (bid price of unit $i$ in time period $t$ at segment $n$)
  - **Bid Volume**: $Q^{bid}_{i,t,n}$ (bid volume of unit $i$ in time period $t$ at segment $n$)

  ------

  ### V. Network & Constraint Parameters

  *Symbols involving physical characteristics of the power grid.*

  - **Line Power Flow**: $F_{l,t}$ (Flow)
  - **Line Flow Limit**: $F^{\max}_{l}$
  - **Voltage Angle**: $\theta_{k,t}$ (Voltage Angle)
  - **Nodal Admittance/Sensitivity**:
    - $GSF_{l,k}$ or $H_{l,k}$ (Generation Shift Factor / PTDF)
    - $B_{l}$ (line susceptance)
  - **Balance Constraint**:
    - $\sum Q = \sum Q^{user}$ (power balance equation)

  ------

  ### VI. Uncertainty & Risk

  *Used for advanced strategic models.*

  - **Probability**: $\pi_s$ (probability of scenario $s$ occurring)
  - **Risk Metrics**:
    - $VaR_\beta$ (Value at Risk)
    - $CVaR_\beta$ (Conditional Value at Risk)
    - $\beta$ (confidence level, e.g., 0.95)
  - **Auxiliary Variable**: $\zeta_s$ (auxiliary variable in CVaR computation)

  ------
'''

evaluate_optimization_objective_prompt = {
  "system_prompt": '''
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: (1) an electricity market rule text; (2) the optimization objective section (optimization_objective) of a JSON description of an optimization problem.
  Your task is to evaluate whether the optimization objective section (optimization_objective) of the JSON description of the optimization problem is consistent with the electricity market rule text, and add an evaluation label to each item.
  ''',
  "user_prompt": '''
  **Task Requirements**:
  1. Add a label to each optimization objective item, where the label is:
    - Consistent: The optimization objective item is fully consistent with the electricity market rule text, with correct calculation method and correct mathematical expression
    - Partially inconsistent: The optimization objective item is not fully consistent with the electricity market rule text, or the calculation method is incorrect, or the mathematical expression is incorrect
  2. Provide the logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
  3. Output the evaluation result in JSON format only, without any other content.
  
  **Input Format**:
    **Electricity Market Rule Text**:
    <rule_text>
    The reference text used to determine whether the optimization objective is consistent with the electricity market rule text
    </rule_text>
    **Optimization Objective Section (optimization_objective) of the JSON Description of the Optimization Problem**:
    <optimization_objective>
    - optimization_objective: The components of the optimization objective, including the company's revenues and costs
      - description: Description of each component of the optimization objective
      - type: profit (components that are always positive in the objective) / cost (components that are always negative in the objective) / depends (components that can be either positive or negative in the objective)
      - calculation_method: A textual description of the calculation method for that revenue or cost component, i.e., the actual calculation method for that revenue or cost in the electricity market
      - math_expression: The mathematical expression for that revenue or cost component
    </optimization_objective>
    
  **Output Format**:
    - optimization_objective: The components of the optimization objective, including the company's revenues and costs
      - description: Description of each component of the optimization objective
      - type: profit (components that are always positive in the objective) / cost (components that are always negative in the objective) / depends (components that can be either positive or negative in the objective)
      - calculation_method: A textual description of the calculation method for that revenue or cost component, i.e., the actual calculation method for that revenue or cost in the electricity market
      - math_expression: The mathematical expression for that revenue or cost component
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
      
  **Output Example**:
    {{
      "optimization_objective": [
        {{"description": "...", "type": "...", "calculation_method": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ]
    }}
      
  Now, based on the above requirements and example, provide the evaluation result for the optimization objective section (optimization_objective) of the JSON description of the optimization problem for the following electricity market rule text:
  **Electricity Market Rule Text**:
    <rule_text>
    {rule_text}
    </rule_text>
    
  **Optimization Objective Section (optimization_objective) of the JSON Description of the Optimization Problem**:
    <optimization_objective>
    {optimization_objective}
    </optimization_objective>
  '''
}

evaluate_explicit_and_implicit_constraints_prompt = {
  "system_prompt": '''
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: (1) an electricity market rule text; (2) the explicit constraints section (explicit_constraints) and implicit constraints section (implicit_constraints) of a JSON description of an optimization problem.
  Your task is to evaluate whether the explicit constraints section (explicit_constraints) and implicit constraints section (implicit_constraints) of the JSON description of the optimization problem are consistent with the electricity market rule text, and add an evaluation label to each item.
  ''',
  "user_prompt": '''
  **Task Requirements**:
  1. Add a label to each explicit constraint and implicit constraint item, where the label is:
    - Consistent: The explicit or implicit constraint item is fully consistent with the electricity market rule text, with a correct mathematical expression
    - Partially inconsistent: The explicit or implicit constraint item is not fully consistent with the electricity market rule text, or the mathematical expression is incorrect
  2. Provide the logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
  3. Output the evaluation result in JSON format only, without any other content.
  
  **Input Format**:
    **Electricity Market Rule Text**:
    <rule_text>
    The reference text used to determine whether the explicit or implicit constraint is consistent with the electricity market rule text
    </rule_text>
    **Explicit Constraints Section (explicit_constraints) and Implicit Constraints Section (implicit_constraints) of the JSON Description of the Optimization Problem**:
    <explicit_constraints>
    - explicit_constraints: Explicit constraints that are clearly stated in the original text
      - description: Description of the explicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
    </explicit_constraints>
    <implicit_constraints>
    - implicit_constraints: Implicit constraints that are implied in the original text
      - description: Description of the implicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
    </implicit_constraints>
    
  **Output Format**:
    - explicit_constraints: Explicit constraints that are clearly stated in the original text
      - description: Description of the explicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
    - implicit_constraints: Implicit constraints that are implied in the original text
      - description: Description of the implicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
      
  **Output Example**:
    {{
      "explicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ],
      "implicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ]
    }}
      
  Now, based on the above requirements and example, provide the evaluation result for the explicit constraints section (explicit_constraints) and implicit constraints section (implicit_constraints) of the JSON description of the optimization problem for the following electricity market rule text:
  **Electricity Market Rule Text**:
    <rule_text>
    {rule_text}
    </rule_text>
    
  **Explicit Constraints Section (explicit_constraints) and Implicit Constraints Section (implicit_constraints) of the JSON Description of the Optimization Problem**:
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
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: (1) an electricity market rule text; (2) the variables and parameters section (variables_and_parameters) of a JSON description of an optimization problem.
  Your task is to evaluate whether the variables and parameters section (variables_and_parameters) of the JSON description of the optimization problem is consistent with the electricity market rule text, and add an evaluation label to each item.
  ''',
  "user_prompt": '''
  **Task Requirements**:
  1. Add a label to each variable and parameter item, where the label is:
    - Consistent: The variable or parameter item is fully consistent with the electricity market rule text, with a correct mathematical expression
    - Partially inconsistent: The variable or parameter item is not fully consistent with the electricity market rule text, or the mathematical expression is incorrect
  2. Provide the logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
  3. Output the evaluation result in JSON format only, without any other content.
  
  **Input Format**:
    **Electricity Market Rule Text**:
    <rule_text>
    The reference text used to determine whether the variable or parameter is consistent with the electricity market rule text
    </rule_text>
    **Variables and Parameters Section (variables_and_parameters) of the JSON Description of the Optimization Problem**:
    <variables_and_parameters>
    - variables_and_parameters: Variables and parameters that the company needs to consider
      - description: Description of the variable or parameter
      - type: continuous variable / discrete variable / binary variable
      - math_expression: The mathematical expression for that variable or parameter
    </variables_and_parameters>
    
  **Output Format**:
    - variables_and_parameters: Variables and parameters that the company needs to consider
      - description: Description of the variable or parameter
      - type: continuous variable / discrete variable / binary variable
      - math_expression: The mathematical expression for that variable or parameter
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
      
  **Output Example**:
    {{
      "variables_and_parameters": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ]
    }}
      
  Now, based on the above requirements and example, provide the evaluation result for the variables and parameters section (variables_and_parameters) of the JSON description of the optimization problem for the following electricity market rule text:
  **Electricity Market Rule Text**:
    <rule_text>
    {rule_text}
    </rule_text>
    
  **Variables and Parameters Section (variables_and_parameters) of the JSON Description of the Optimization Problem**:
    <variables_and_parameters>
    {variables_and_parameters}
    </variables_and_parameters>
  '''
}

refine_optimization_objective_prompt = {
  "system_prompt": '''
  You are an expert specializing in electricity markets and mathematical optimization problems, with domain expertise related to electricity markets and proficiency in constructing mathematical optimization models based on market rule texts.
  You will be provided with: (1) an electricity market rule text (delimited by <rule_text></rule_text>); (2) the parsed result of a partial objective function (delimited by <optimization_objective></optimization_objective>); (3) the evaluation results of the partial objective function from various models (delimited by <evaluation_results></evaluation_results>).
  Your task is to refine the components of the partial objective function based on the evaluation results from various models, so that it is consistent with the electricity market rule text.
  ''',
  "user_prompt": '\n  **Task Requirements**:\n  1. Carefully read the electricity market rule text.\n  2. Carefully read the parsed result of the partial objective function.\n  3. Carefully read the evaluation results of the partial objective function from various models.\n  4. Refine the partial objective function so that it is consistent with the electricity market rule text.\n  5. Output the refined objective function.\n  6. Output the refined partial objective function in JSON format only.\n  \n  **Output Format**:\n    - optimization_objective: The refined partial objective function\n      - description: Description of the refined partial objective function\n      - type: profit (components that are always positive in the objective) / cost (components that are always negative in the objective) / depends (components that can be either positive or negative in the objective)\n      - math_expression: Mathematical expression of the refined partial objective function\n  \n  **Output Example**:\n    {{"description": "...", "type": "...", "calculation_method": "...", "math_expression": "..."}}\n      \n  Now, based on the above requirements and example, provide the code/attribution/code/llm/refinement result for the partial objective function of the following electricity market rule text:\n  **Electricity Market Rule Text**:\n    <rule_text>\n    {rule_text}\n    </rule_text>  \n  **Parsed Result of the Partial Objective Function**:\n    <optimization_objective>\n    {optimization_objective}\n    </optimization_objective>\n  **Evaluation Results of the Partial Objective Function from Various Models**:\n    <evaluation_results>\n    {evaluation_results}\n    </evaluation_results>\n  '
}

refine_explicit_and_implicit_constraints_prompt = {
  "system_prompt": '''
  You are an expert specializing in electricity markets and mathematical optimization problems, with domain expertise related to electricity markets and proficiency in constructing mathematical optimization models based on market rule texts.
  You will be provided with: (1) an electricity market rule text (delimited by <rule_text></rule_text>); (2) the parsed result of an explicit constraint and an implicit constraint (delimited by <explicit_and_implicit_constraints></explicit_and_implicit_constraints>); (3) the evaluation results of the explicit and implicit constraints from various models (delimited by <evaluation_results></evaluation_results>).
  Your task is to refine the explicit and implicit constraints based on the evaluation results from various models, so that they are consistent with the electricity market rule text.
  ''',
  "user_prompt": '\n  **Task Requirements**:\n  1. Carefully read the electricity market rule text.\n  2. Carefully read the parsed result of the explicit and implicit constraints.\n  3. Carefully read the evaluation results of the explicit and implicit constraints from various models.\n  4. Refine the explicit and implicit constraints so that they are consistent with the electricity market rule text.\n  5. Output the refined explicit and implicit constraints.\n  6. Output the refined explicit and implicit constraints in JSON format only.\n  \n  **Output Format**:\n    - explicit_and_implicit_constraints: The refined explicit and implicit constraints\n      - description: Description of the refined explicit and implicit constraints\n      - type: equality / inequality\n      - math_expression: Mathematical expression of the refined explicit and implicit constraints\n  \n  **Output Example**:\n    {{"description": "...", "type": "...", "math_expression": "..."}}\n      \n  Now, based on the above requirements and example, provide the code/attribution/code/llm/refinement result for the explicit and implicit constraints of the following electricity market rule text:\n  **Electricity Market Rule Text**:\n    <rule_text>\n    {rule_text}\n    </rule_text>  \n  **Parsed Result of the Explicit and Implicit Constraints**:\n    <explicit_and_implicit_constraints>\n    {explicit_and_implicit_constraints}\n    </explicit_and_implicit_constraints>\n  **Evaluation Results of the Explicit and Implicit Constraints from Various Models**:\n    <evaluation_results>\n    {evaluation_results}\n    </evaluation_results>\n  '
}

refine_variables_and_parameters_prompt = {
  "system_prompt": '''
  You are an expert specializing in electricity markets and mathematical optimization problems, with domain expertise related to electricity markets and proficiency in constructing mathematical optimization models based on market rule texts.
  You will be provided with: (1) an electricity market rule text (delimited by <rule_text></rule_text>); (2) the parsed result of a variable and parameter entry (delimited by <variables_and_parameters></variables_and_parameters>); (3) the evaluation results of the variable and parameter entry from various models (delimited by <evaluation_results></evaluation_results>).
  Your task is to refine the variable and parameter entry based on the evaluation results from various models, so that it is consistent with the electricity market rule text.
  ''',
  "user_prompt": '\n  **Task Requirements**:\n  1. Carefully read the electricity market rule text.\n  2. Carefully read the parsed result of the variable and parameter entry.\n  3. Carefully read the evaluation results of the variable and parameter entry from various models.\n  4. Refine the variable and parameter entry so that it is consistent with the electricity market rule text.\n  5. Output the refined variable and parameter entry.\n  6. Output the refined variable and parameter entry in JSON format only.\n  \n  **Output Format**:\n    - variables_and_parameters: The refined variable and parameter entry\n      - description: Description of the refined variable and parameter entry\n      - type: continuous variable / discrete variable / binary variable\n      - math_expression: Mathematical expression of the refined variable and parameter entry\n  \n  **Output Example**:\n    {{"description": "...", "type": "...", "math_expression": "..."}}\n      \n  Now, based on the above requirements and example, provide the code/attribution/code/llm/refinement result for the variable and parameter entry of the following electricity market rule text:\n  **Electricity Market Rule Text**:\n    <rule_text>\n    {rule_text}\n    </rule_text>  \n  **Parsed Result of the Variable and Parameter Entry**:\n    <variables_and_parameters>\n    {variables_and_parameters}\n    </variables_and_parameters>\n  **Evaluation Results of the Variable and Parameter Entry from Various Models**:\n    <evaluation_results>\n    {evaluation_results}\n    </evaluation_results>\n  '
}

evaluate_refined_optimization_objective_prompt = {
  "system_prompt": '''
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: (1) an electricity market rule text; (2) the refined optimization objective section (optimization_objective) of a JSON description of an optimization problem.
  Your task is to evaluate whether the refined optimization objective section (optimization_objective) of the JSON description of the optimization problem is consistent with the electricity market rule text, and add an evaluation label to each item.
  ''',
  "user_prompt": '''
  **Task Requirements**:
  1. Add a label to each optimization objective item, where the label is:
    - Consistent: The optimization objective item is fully consistent with the electricity market rule text, with correct calculation method and correct mathematical expression
    - Partially inconsistent: The optimization objective item is not fully consistent with the electricity market rule text, or the calculation method is incorrect, or the mathematical expression is incorrect
  2. Provide the logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
  3. Output the evaluation result in JSON format only, without any other content.
  
  **Input Format**:
    **Electricity Market Rule Text**:
    <rule_text>
    The reference text used to determine whether the optimization objective is consistent with the electricity market rule text
    </rule_text>
    **Optimization Objective Section (optimization_objective) of the JSON Description of the Optimization Problem**:
    <optimization_objective>
    - optimization_objective: The components of the optimization objective, including the company's revenues and costs
      - description: Description of each component of the optimization objective
      - type: profit (components that are always positive in the objective) / cost (components that are always negative in the objective) / depends (components that can be either positive or negative in the objective)
      - calculation_method: A textual description of the calculation method for that revenue or cost component, i.e., the actual calculation method for that revenue or cost in the electricity market
      - math_expression: The mathematical expression for that revenue or cost component
    </optimization_objective>
    
  **Output Format**:
    - optimization_objective: The components of the optimization objective, including the company's revenues and costs
      - description: Description of each component of the optimization objective
      - type: profit (components that are always positive in the objective) / cost (components that are always negative in the objective) / depends (components that can be either positive or negative in the objective)
      - calculation_method: A textual description of the calculation method for that revenue or cost component, i.e., the actual calculation method for that revenue or cost in the electricity market
      - math_expression: The mathematical expression for that revenue or cost component
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
      
  **Output Example**:
    {{
      "optimization_objective": [
        {{"description": "...", "type": "...", "calculation_method": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ]
    }}
      
  Now, based on the above requirements and example, provide the evaluation result for the refined optimization objective section (optimization_objective) of the JSON description of the optimization problem for the following electricity market rule text:
  **Electricity Market Rule Text**:
    <rule_text>
    {rule_text}
    </rule_text>
    
  **Refined Optimization Objective Section (optimization_objective) of the JSON Description of the Optimization Problem**:
    <optimization_objective>
    {optimization_objective}
    </optimization_objective>
  '''
}

evaluate_refined_explicit_and_implicit_constraints_prompt = {
  "system_prompt": '''
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: (1) an electricity market rule text; (2) the refined explicit constraints section (explicit_constraints) and implicit constraints section (implicit_constraints) of a JSON description of an optimization problem.
  Your task is to evaluate whether the refined explicit constraints section (explicit_constraints) and implicit constraints section (implicit_constraints) of the JSON description of the optimization problem are consistent with the electricity market rule text, and add an evaluation label to each item.
  ''',
  "user_prompt": '''
  **Task Requirements**:
  1. Add a label to each explicit constraint and implicit constraint item, where the label is:
    - Consistent: The explicit or implicit constraint item is fully consistent with the electricity market rule text, with a correct mathematical expression
    - Partially inconsistent: The explicit or implicit constraint item is not fully consistent with the electricity market rule text, or the mathematical expression is incorrect
  2. Provide the logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
  3. Output the evaluation result in JSON format only, without any other content.
  
  **Input Format**:
    **Electricity Market Rule Text**:
    <rule_text>
    The reference text used to determine whether the explicit or implicit constraint is consistent with the electricity market rule text
    </rule_text>
    **Explicit Constraints Section (explicit_constraints) and Implicit Constraints Section (implicit_constraints) of the JSON Description of the Optimization Problem**:
    <explicit_constraints>
    - explicit_constraints: Explicit constraints that are clearly stated in the original text
      - description: Description of the explicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
    </explicit_constraints>
    <implicit_constraints>
    - implicit_constraints: Implicit constraints that are implied in the original text
      - description: Description of the implicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
    </implicit_constraints>
    
  **Output Format**:
    - explicit_constraints: Explicit constraints that are clearly stated in the original text
      - description: Description of the explicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
    - implicit_constraints: Implicit constraints that are implied in the original text
      - description: Description of the implicit constraint
      - type: inequality / equality / constraint
      - math_expression: The mathematical expression for that constraint
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
      
  **Output Example**:
    {{
      "explicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ],
      "implicit_constraints": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ]
    }}
      
  Now, based on the above requirements and example, provide the evaluation result for the refined explicit constraints section (explicit_constraints) and implicit constraints section (implicit_constraints) of the JSON description of the optimization problem for the following electricity market rule text:
  **Electricity Market Rule Text**:
    <rule_text>
    {rule_text}
    </rule_text>
    
  **Refined Explicit Constraints Section (explicit_constraints) and Implicit Constraints Section (implicit_constraints) of the JSON Description of the Optimization Problem**:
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
  You are an AI assistant specializing in electricity markets and mathematical optimization problems. You will be provided with: (1) an electricity market rule text; (2) the refined variables and parameters section (variables_and_parameters) of a JSON description of an optimization problem.
  Your task is to evaluate whether the refined variables and parameters section (variables_and_parameters) of the JSON description of the optimization problem is consistent with the electricity market rule text, and add an evaluation label to each item.
  ''',
  "user_prompt": '''
  **Task Requirements**:
  1. Add a label to each variable and parameter item, where the label is:
    - Consistent: The variable or parameter item is fully consistent with the electricity market rule text, with a correct mathematical expression
    - Partially inconsistent: The variable or parameter item is not fully consistent with the electricity market rule text, or the mathematical expression is incorrect
  2. Provide the logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
  3. Output the evaluation result in JSON format only, without any other content.
  
  **Input Format**:
    **Electricity Market Rule Text**:
    <rule_text>
    The reference text used to determine whether the variable or parameter is consistent with the electricity market rule text
    </rule_text>
    **Refined Variables and Parameters Section (variables_and_parameters) of the JSON Description of the Optimization Problem**:
    <variables_and_parameters>
    - variables_and_parameters: Variables and parameters that the company needs to consider
      - description: Description of the variable or parameter
      - type: continuous variable / discrete variable / binary variable
      - math_expression: The mathematical expression for that variable or parameter
    </variables_and_parameters>
    
  **Output Format**:
    - variables_and_parameters: Variables and parameters that the company needs to consider
      - description: Description of the variable or parameter
      - type: continuous variable / discrete variable / binary variable
      - math_expression: The mathematical expression for that variable or parameter
      - evaluation_label: Evaluation label, either: Consistent / Partially inconsistent
      - evaluation_reason: The logical basis for the evaluation result, which must be consistent with the description in the electricity market rule text.
      
  **Output Example**:
    {{
      "variables_and_parameters": [
        {{"description": "...", "type": "...", "math_expression": "...", "evaluation_label": "Consistent/Partially inconsistent", "evaluation_reason": "Logical basis for the evaluation result"}},
        ...
      ]
    }}
      
  Now, based on the above requirements and example, provide the evaluation result for the refined variables and parameters section (variables_and_parameters) of the JSON description of the optimization problem for the following electricity market rule text:
  **Electricity Market Rule Text**:
    <rule_text>
    {rule_text}
    </rule_text>
    
  **Refined Variables and Parameters Section (variables_and_parameters) of the JSON Description of the Optimization Problem**:
    <variables_and_parameters>
    {variables_and_parameters}
    </variables_and_parameters>
  '''
}