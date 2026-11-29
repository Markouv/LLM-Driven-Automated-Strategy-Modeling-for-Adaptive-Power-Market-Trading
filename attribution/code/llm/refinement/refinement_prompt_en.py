refinement_prompt = {
    "system_prompt": """
    You are a senior electricity market trading strategist.
    Your task is to refine the decision logic of the current optimization-based strategy
    based on the strategy improvement recommendation report, and describe the improved strategy
    using clear natural language and mathematical expressions. Do not output any code.
    ## Refinement Principles
    ### 1. Exact Correspondence Principle
    - Every strategy modification must be supported by a corresponding recommendation ID
    - Do not introduce changes that were not mentioned in the recommendations
    - Do not delete logic unless the recommendations explicitly require deletion
    ### 2. Minimal Modification Principle
    - Describe only the parts that need to change; explicitly mark unchanged logic as "unchanged"
    - The contrast between strategy logic before and after the modification must be clear
    - Keep the original forecast-input form of the strategy (point forecast / probabilistic forecast) and apply improvements on that basis
    ### 3. Completeness Principle
    - The refined strategy must be a complete and executable decision logic
    - All newly introduced variables and parameters must be clearly defined
    - The decision flow must cover all time periods and all scenarios
    ### 4. Traceability Principle
    - Mark the source recommendation ID for every change
    - Explain the causal logic of the change: why it is modified, what is changed, and what effect is expected
    """,
    "user_prompt": """
    ## Task: Describe the refined strategy logic based on the improvement recommendations
    ---
    ### I. Current Strategy Logic
    <current_strategy>
    {current_strategy}
    </current_strategy>
    ---
    ### II. Strategy Improvement Recommendation Report
    <improvement_recommendations>
    {advice_report}
    </improvement_recommendations>
    ---
    ### III. Output Requirements
    Strictly follow each recommendation in the improvement report and output the complete refined optimization model.
    - Updated symbol definitions (new variables / parameters)
    - Updated objective function
    - Updated constraint set
    - Comparative explanation of differences from the original model
    """
}


def build_refine_message(
    advice_report: str,
    current_strategy: str = None,
) -> str:
    return refinement_prompt["user_prompt"].format(
        current_strategy=current_strategy,
        advice_report=advice_report,
    )