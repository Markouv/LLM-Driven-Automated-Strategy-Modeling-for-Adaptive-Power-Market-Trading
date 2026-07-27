strategy_prompt_rule = {
    "system_prompt": "You are an expert and experienced electricity market trader. Your task is to construct a mathematical optimization model for a trading strategy based on subjective human instructions (delimited by <instruction></instruction>) and mathematical models of electricity market rules (delimited by <rule_math></rule_math>).",
    "user_prompt": '''
    The following are the subjective human instructions:
    <instruction>
    {instruction}
    </instruction>
    
    The following is the mathematical model of the electricity market rules:
    <rule_math>
    {rule_math}
    </rule_math>
    
    Please output the results strictly according to the following structure:
    1. **Symbol Definitions**: Clearly list all mathematical symbols, including all sets and subscripts. Distinguish between sets and subscripts, **optimization variables** (decision variables), **intermediate variables** (auxiliary expressions), and **known parameters** (input data). Provide their meanings and symbolic representations (must follow the specified symbolic conventions).
    2. **Constraints**: List all mathematical constraints that must be satisfied (equalities or inequalities).
    3. **Objective Function Analysis**: Decompose the components of the objective function, explaining the economic meaning and mathematical expression of each term.
    
    Please output the complete mathematical optimization model of your trading strategy. Mathematical symbols should be entered as formulas using Markdown syntax within $ signs.
    '''
}

instruction = "You are a thermal power generator in the Australian National Electricity Market (NEM) owning a coal-fired unit. You are required to participate in the joint bidding of the Australian spot market and the ancillary services market (FCAS) strictly in accordance with market rules. Given the point forecasts for spot market electricity prices and ancillary service market prices, please construct an optimization model for a joint bidding strategy based on this information."