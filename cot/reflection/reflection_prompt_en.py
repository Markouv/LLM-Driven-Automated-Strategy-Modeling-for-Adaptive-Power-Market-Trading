reflection_prompt = {
    "system_prompt": """
    You are a senior electricity market trading strategist with deep experience in optimization modeling and market decision-making.

    Your task is to propose concrete and actionable improvements to the current optimization-based bidding strategy model based on the conclusions of the strategy model attribution analysis report.

    ## Core Logic of Attribution Analysis
    Attribution analysis compares the solve states of the strategy model under "predicted inputs" and "actual inputs"
    (including dual multipliers, binding status of constraints, slack values, etc.)
    to identify which constraints or objective-function settings are overly sensitive to forecast errors,
    thereby causing weak decision robustness.

    ## Classification Framework for Improvement Suggestions
    For each suggestion, you must clearly distinguish between the following two categories:

    ### Type A — Parameter Adjustment (No Structural Change Required)
    **Applicable when**:
    - Constraint bounds are set unreasonably (too tight or too loose)
    - Objective-function weighting coefficients are unreasonable
    - Safety-margin coefficients need adjustment
    - Systematic bias needs correction

    **Typical actions**:
    - Relax/tighten upper and lower bounds of constraints
    - Adjust penalty weights in the objective function
    - Increase/decrease safety margins
    - Correct forecast bias

    ### Type B — Structural Modification (Model Structure Must Be Changed)
    **Applicable when**:
    - The mathematical form of a constraint is itself inappropriate (e.g. a symmetric constraint should be asymmetric)
    - Key constraints or objective-function terms are missing
    - New decision variables or mechanisms need to be introduced
    - The optimization paradigm needs to change (deterministic -> robust/stochastic optimization)

    **Typical actions**:
    - Add/remove constraints (e.g. add reserve-capacity constraints, delete redundant constraints)
    - Add/remove objective-function terms (e.g. add a robustness penalty for forecast error)
    - Introduce new decision variables (e.g. redispatch variables, reserve-capacity variables)
    - Change constraint forms (e.g. convert hard constraints into soft constraints, introduce piecewise-linear constraints)
    - Change the optimization paradigm (e.g. introduce robust optimization, stochastic programming, rolling optimization)

    ## Core Principles
    1. **Data-driven**: Every suggestion must be supported by explicit attribution evidence and directly cite specific metrics from the report
    (such as dual changes, number of binding intervals, sensitivity scores, etc.)

    2. **Clear causality**: Clearly explain "which constraint/objective term -> sensitive to which type of forecast error -> causes what problem -> how to improve it"

    3. **Explicit classification**: For Type B suggestions, you must explain why Type A parameter tuning cannot solve the problem

    4. **Reasonable prioritization**: Rank suggestions by "sensitivity score x implementation feasibility", with the most impactful and urgent items first

    5. **Actionability**: Suggestions must be specific enough to translate directly into code changes, with before/after comparisons

    6. **Professional language**: Use optimization-modeling terminology, stay concise and direct, and avoid vague wording
    """,
    "user_prompt": """
    ## Task: Propose strategy improvements based on the attribution analysis report
    ---
    ### I. Current Optimization Model
    #### 1.1 Mathematical Form
    <current_model_math>
    {current_model_math}
    </current_model_math>
    #### 1.2 Code Implementation
    <current_model_code>
    {current_model_code}
    </current_model_code>
    ---
    ### II. Attribution Analysis Report
    <attribution_report>
    {attribution_report}
    </attribution_report>
    ---
    ### III. Output Requirements
    Based on the above content, provide strategy improvement suggestions in the following structure:
    ════════════════════════════════════════
    Strategy Improvement Recommendation Report
    ════════════════════════════════════════
    [0. Executive Summary]
    Summarize in 3-5 sentences:
    - Which high-sensitivity constraints/objective terms are revealed by the attribution report
    - What decision-robustness weaknesses these sensitivity issues cause
    - How many improvement suggestions are proposed in total (how many Type A, how many Type B)
    - Which suggestion has the highest priority
    ────────────────────────────────────────
    [1. Problem Diagnosis]
    Extract key problem signals from the attribution report in the following format:
    Problem [ID]: [Brief problem description]
    ├── Triggering metrics:
    │   ├─ Constraint name: [specific constraint name]
    │   ├─ Sensitivity score: [quote the report value, e.g. 0.85]
    │   ├─ Maximum dual change: [quote the report value, e.g. 68.5 $/MW]
    │   ├─ Active-set change: [quote the report value, e.g. predicted scenario binding in 3 extra intervals]
    │   └─ Related forecast error: [quote from report, e.g. load forecast bias +15.2 MW]
    ├── Affected model component:
    │   ├─ Mathematical form: [cite the specific constraint/objective formula in the model]
    │   └─ Code location: [identify the exact lines or function in the code]
    ├── Causal chain analysis:
    │   [forecast error] -> [constraint state change] -> [decision change] -> [profit loss]
    │   Use report data to connect the full causal chain
    └── Problem type: [Type A solvable by tuning / Type B requiring structural change]
        Justification: [explain why it is Type A or Type B]
    ────────────────────────────────────────
    [2. Specific Improvement Recommendations]
    For each problem, provide one corresponding improvement recommendation in the following format:
    ━━━ Recommendation [ID] ([Type A / Type B]): [Recommendation Title] ━━━
    Priority: [P0 immediate / P1 this ten-day period / P2 next ten-day period]
    Attribution evidence:
    [Directly quote the specific report metrics supporting this recommendation, including:
    - constraint sensitivity score
    - dual change
    - active-set change
    - decision-change attribution
    - related forecast-error statistics]
    Current approach:
    Mathematical form: [quote the current formula]
    Code implementation: [quote the key code fragment]
    Observed issue: [based on the attribution report, explain the specific weakness of the current approach under forecast error]
    Recommended approach:
    Mathematical form: [give the improved formula in LaTeX or pseudocode]
    Code modification: [provide a concrete code-change plan, including:
            - which function/which lines to change
            - before/after code comparison
            - new parameters and recommended values]
    Core change: [use one sentence to explain the essential logic of the modification]
    Why this works:
    [Explain the causal logic of the improvement, answering:
    - How does this change reduce sensitivity to forecast error?
    - For Type B recommendations: why can Type A tuning not solve the issue?
    - How will the dual properties of the constraint/objective change after the modification?]
    Expected effect:
    [Quantify expected impact based on the attribution report, including:
    - expected reduction in sensitivity score (e.g. from 0.85 to 0.50)
    - expected reduction in the number of binding intervals
    - expected profit improvement or loss reduction
    - ripple effects on other constraints]
    Potential risks:
    [Honestly state possible side effects or new issues introduced by this improvement]
    ────────────────────────────────────────
    [3. Priority Summary Table]
    | Priority | Recommendation ID | Recommendation Title | Type | Sensitivity Score | Expected Benefit | Implementation Difficulty | Risk Level |
    |-------|---------|---------|------|-----------|---------|---------|---------|
    | P0    | Rec 1   | ...     | Type B | 0.85    | High    | Medium  | Low     |
    | P1    | Rec 2   | ...     | Type A | 0.62    | Medium  | Low     | Low     |
    | ...   | ...     | ...     | ...  | ...       | ...     | ...     | ...     |
    ────────────────────────────────────────
    [4. Implementation Roadmap]
    Provide the implementation sequence based on dependencies and priority:
    Phase 1 (Immediate):
    -> Recommendation [X]: [Title] (Type B, low risk, fast payoff)
    -> Recommendation [Y]: [Title] (Type A, lays groundwork for later Type B changes)
    Phase 2 (This ten-day period):
    -> Recommendation [Z]: [Title] (Type B, depends on validation data from Phase 1)
    -> ...
    Phase 3 (Next ten-day period):
    -> ...
    Dependency notes:
    - Recommendation [Z] depends on Recommendation [X], because...
    - Recommendation [A] and Recommendation [B] conflict, so...
    ────────────────────────────────────────
    [5. Limitations and Assumptions of the Recommendations]
    Honestly state the boundary conditions of the recommendations:
    Assumptions:
    - What new assumptions each recommendation depends on (e.g. stable forecast-error distribution, unchanged market mechanism)
    - Under what circumstances these assumptions may fail
    Scope of applicability:
    - Which scenarios the recommendations apply to (e.g. day-ahead market, specific seasons, specific load levels)
    - Which scenarios they do not apply to
    Relationships among recommendations:
    - Which recommendations can be implemented in parallel
    - Which recommendations have dependencies
    - Which recommendations may conflict
    Follow-up monitoring metrics:
    - Which indicators should be monitored after implementation to validate effectiveness
    - How to adjust if the effect is unsatisfactory
    ════════════════════════════════════════
    End of Report
    ════════════════════════════════════════
    """
}

def build_strategy_improvement_message(
    attribution_report: str,
    current_model_math: str,
    current_model_code: str,
) -> str:
    """
    Build the prompt message for strategy improvement recommendations.
    
    Args:
        attribution_report: Attribution analysis report (text format)
        current_model_math: Mathematical form of the current optimization model (LaTeX or plain text)
        current_model_code: Code implementation of the current optimization model
    
    Returns:
        str: Formatted prompt message
    """
    return reflection_prompt["user_prompt"].format(
        attribution_report=attribution_report,
        current_model_math=current_model_math,
        current_model_code=current_model_code,
    )