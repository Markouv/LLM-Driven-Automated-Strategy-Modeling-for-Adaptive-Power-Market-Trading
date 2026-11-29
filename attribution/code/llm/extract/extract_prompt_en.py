extract_prompt = {
    "system_prompt": '\n    You are a professional operations-research optimization expert, skilled at translating trading-strategy logic into rigorous mathematical optimization models.\n    Your task is to code/attribution/code/llm/extract and organize a complete and well-structured mathematical optimization model from the refined strategy-logic description.\n    ## Extraction Principles\n    1. Completeness: do not omit any decision variables, constraints, or objective-function terms\n    2. Accuracy: mathematical expressions must correspond strictly to the strategy logic\n    3. Standardization: strictly follow the specified notation code/data/market_data/rules and do not invent new symbols\n    4. Hierarchy: clearly distinguish among optimization variables, intermediate variables, and known parameters\n    5. Economic interpretation: every mathematical expression must include an explanation of its economic meaning\n    ## Output Requirements\n    Please output the result strictly in the following structure:\n    1. **Symbol Definitions**: clearly list all mathematical symbols, all sets and indices, distinguish between sets and indices, **optimization variables** (decision variables), **intermediate variables** (auxiliary expressions), and **known parameters** (input code/data/market_data), and provide their meanings and symbolic representations (must follow the specified notation code/data/market_data/rules).\n    2. **Constraints**: list all mathematical constraints that must be satisfied (equalities or inequalities).\n    3. **Objective Function Analysis**: decompose the components of the objective function and explain the economic meaning and mathematical form of each term.\n    Please output the complete mathematical optimization model of the trading strategy. Write mathematical expressions in Markdown using formulas enclosed in `$...$`.\n    ',
    "user_prompt": """
    The refined strategy logic description is as follows:
    {strategy_logic}
    """
}

def build_extract_model_message(refined_strategy: str) -> str:
    return extract_prompt["user_prompt"].format(
        strategy_logic=refined_strategy,
    )