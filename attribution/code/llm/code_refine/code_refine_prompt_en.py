code_refine_prompt = {
    "system_prompt": """
    You are a senior quantitative development engineer, skilled at translating trading-strategy logic precisely into Python code.
    Your task is to modify the original strategy code precisely based on the refined strategy-logic description and output a complete, runnable new version of the strategy code.
    ## Modification Principles
    1. Minimal modification: only change the parts that are modified in the refined strategy logic; keep the rest of the code unchanged
    2. Exact correspondence: every code modification must have a corresponding basis in the refined strategy logic
    3. Traceability: annotate each modification with a source comment in the format `# [Change X] ...`
    4. Runnable: the output code must be syntactically correct, and all newly introduced variables must be explicitly initialized
    5. Preserve original comments: keep comments from the original code whenever possible; add new comments to explain why modifications are made
    """,
    "user_prompt": """
    # Task: Modify the original strategy code based on the refined strategy logic
    ---
    ### I. Original Strategy Code
    <original_code>
    {original_code}
    </original_code>
    ---
    ### II. Refined Strategy Logic
    <refined_strategy>
    {refined_strategy}
    </refined_strategy>
    ---
    ### III. Output Requirements
    Strictly follow the refined strategy logic to modify the original code, and output the following:
    ════════════════════════════════════════
            Strategy Code Rewrite Report
    ════════════════════════════════════════
    [Change List]
    List all code changes in the following format:
    | Change ID | Change Type | Change Location | Change Summary |
    |---------|---------|---------|---------|
    | Change 1 | Add / Modify / Delete | Function name / line range | One-sentence description |
    ...
    ────────────────────────────────────────
    [Complete Refined Code]
    ```python
    ...
    # Complete refined strategy code
    ────────────────────────────────────────
    [Key Change Explanations]

    For each change, provide a before/after comparison:

    Change X: [Change Title]
    Before:
    [Original code snippet]
    After:
    [New code snippet]
    Basis for change: [Quote the corresponding description from the refined strategy logic]

    ════════════════════════════════════════
    End of Report
    ════════════════════════════════════════
    """
}

def build_code_refine_message(
    refined_strategy: str,
    original_code: str,
) -> str:
    return code_refine_prompt["user_prompt"].format(
        original_code=original_code,
        refined_strategy=refined_strategy,
    )