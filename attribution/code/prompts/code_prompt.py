code_prompt = {
  "system_prompt": "你是一位专注于电力市场和数学优化问题的专家，擅长将数学优化模型写成python代码的形式求解。你的任务是基于已经建立好的数学优化模型(由<math_model></math_model>分隔)，编写策略数学优化模型的python代码，代码的输入结构与输出结构请参考<code_perfix></code_perfix>。",
  "user_prompt": '''
  以下是已经建模好的数学优化模型：
  <math_model>
  {math_model}
  </math_model>
  
  请满足以下要求：
  - 输出代码包括数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出七个部分。
  - 求解器选用gurobi。
  - 策略优化模型编写在一个函数里，边界条件数据作为外部输入，函数内部不需要定义边界条件数据。
  - 请严格遵循数学优化模型编写代码，不要做额外的简化和修改。
  
  以下是代码的输入结构与输出结构：
  <code_perfix>
  {code_perfix}
  </code_perfix>
  
  请输出优化模型的python代码：
  '''
}

code_prompt_with_uncertainty = {
  "system_prompt": "你是一位专注于电力市场和数学优化问题的专家，擅长将数学优化模型写成python代码的形式求解。你的任务是基于已经建立好的数学优化模型(由<math_model></math_model>分隔)，在现有的代码框架下，改进代码，使其能够处理不确定性。",
  "user_prompt": '''
  以下是已经建模好的数学优化模型：
  <math_model>
  {math_model}
  </math_model>
  
  请满足以下要求：
  - 输出代码包括数据预处理、定义变量、定义约束、定义目标函数、求解、结果输出七个部分。
  - 求解器选用gurobi。
  - 策略优化模型编写在一个函数里，边界条件数据作为外部输入，函数内部不需要定义边界条件数据。
  - 请严格遵循数学优化模型编写代码，不要做额外的简化和修改。
  
  以下是现有代码框架：
  <code_framework>
  {code_framework}
  </code_framework>
  
  请输出改进后的代码：
  '''
}

stage1_prompt = {
    "system_prompt": "你是一位资深的运筹学与数据结构专家。你的任务是分析给定的数学优化模型，并定义Python代码的输入输出接口。",
    "user_prompt": '''
    请分析以下数学模型：
    <math_model>
    {math_model}
    </math_model>

    请完成以下任务：
    1. 识别模型中的所有【集合】(Sets)和【参数】(Parameters)，这些将构成输入的 `boundary_conditions` 字典。
    2. 识别模型中的所有【决策变量】(Variables)，这些将构成输出的 `results` 字典。
    3. 将数学符号映射为具有物理意义的英文变量名。
    4. 推断数据类型（float, int, list[float], dict等）。
    5. 字典中的每一项均需要“is_nested”字段，表示该项是否为嵌套结构。
    6. 如果“is_nested”为True，则需要进一步识别嵌套结构中的每一项，并添加“nested_structure”字段，表示嵌套结构中的每一项的类型、描述和是否为嵌套结构。
    
    可以参考的示例：
    <example>
    {example}
    </example>

    请严格按照以下 JSON 格式输出接口定义（不要输出代码，只输出 JSON）：
    {{
        "input_structure": {{
            "parameter_name": {{"type": "type_description", "desc": "description based on math model", "is_nested": True/False}}
        }},
        "output_structure": {{
            "variable_name": {{"type": "type_description", "desc": "description based on math model", "is_nested": True/False}}
        }}
    }}
    ''',
}

example = '''
    "input_structure": {{
        "T": {{"type": "int", "desc": "时段总数 (96)", "is_nested": false}},
        "dt": {{"type": "float", "desc": "每个时段的小时数 (0.25)", "is_nested": false}},
        "NODES": {{"type": "list[str]", "desc": "节点编号集合", "is_nested": false}},
        "time": {{"type": "list[str]", "desc": "时间点集合", "is_nested": false}},
        "own_gen_units": {{"type": "list[str]", "desc": "我方机组编号集合", "is_nested": false}},
        "own_gen_info": {{
            "type": "dict[str, dict]", 
            "desc": "我方机组信息, key为机组编号，value为机组信息", 
            "is_nested": true,
            "nested_structure": {{
                "gen_type": {{"type": "str", "desc": "机组类型(coal/gas)", "is_nested": false}},
                "capacity": {{"type": "int", "desc": "机组容量", "is_nested": false}},
                "node": {{"type": "str", "desc": "机组所在节点", "is_nested": false}},
                "num_segments": {{"type": "int", "desc": "机组边际成本分段数", "is_nested": false}},
                "cost_segments": {{"type": "list[dict]", "desc": "机组边际成本分段", "is_nested": true, "nested_structure": {{
                    "power_lower_bound": {{"type": "float", "desc": "边际成本功率下限", "is_nested": false}},
                    "power_upper_bound": {{"type": "float", "desc": "边际成本功率上限", "is_nested": false}},
                    "cost": {{"type": "float", "desc": "边际成本", "is_nested": false}},
                    }}
                }},
                "no_load_cost": {{"type": "float", "desc": "空载成本", "is_nested": false}},
                "startup_cost": {{"type": "float", "desc": "启动成本", "is_nested": false}},
                "initial_status": {{"type": "int", "desc": "初始状态(1为开机, 0为停机)", "is_nested": false}},
                "initial_on_time": {{"type": "int", "desc": "初始连续开机时段数", "is_nested": false}},
                "initial_off_time": {{"type": "int", "desc": "初始连续停机时段数", "is_nested": false}},
                "min_on_time": {{"type": "int", "desc": "最小开机时段数", "is_nested": false}},
                "min_off_time": {{"type": "int", "desc": "最小停机时段数", "is_nested": false}},
                "eco_min": {{"type": "float", "desc": "经济出力下限", "is_nested": false}},
                "max_power": {{"type": "float", "desc": "最大技术出力", "is_nested": false}},
                "up_slope": {{"type": "float", "desc": "向上爬坡速率限制", "is_nested": false}},
                "down_slope": {{"type": "float", "desc": "向下爬坡速率限制", "is_nested": false}},
            }}
        }},
        "price_forecast": {{"type": "dict[str, list[float]]", "desc": "节点电价预测, key为节点编号，value为节点边际电价预测列表", "is_nested": false}},
        "Q_LT": {{"type": "dict[str, list[float]]", "desc": "中长期合约电量, key为我方机组编号，value为中长期合约电量列表", "is_nested": false}},
        "P_LT": {{"type": "dict[str, list[float]]", "desc": "中长期合约电价, key为我方机组编号，value为中长期合约电价列表", "is_nested": false}},
        "Q_dev": {{"type": "dict[str, list[float]]", "desc": "实时与日前偏差电量, key为我方机组编号，value为实时与日前偏差电量列表", "is_nested": false}},
        "P_dev": {{"type": "dict[str, list[float]]", "desc": "实时与日前偏差电价, key为我方机组编号，value为实时与日前偏差电价列表", "is_nested": false}},
        "M": {{"type": "int", "desc": "大M法线性化中使用的常数(用于线性化非线性约束)", "is_nested": false}}
    }},
'''

stage2_prompt = {
    "system_prompt": "你是一位专注于电力市场和数学优化问题的专家，擅长使用 Gurobi 编写 Python 代码。",
    "user_prompt": '''
    任务：基于数学模型编写 Gurobi 优化代码。
    1. **数学模型**：
    <math_model>
    {math_model}
    </math_model>

    2. **代码接口要求**（这是根据模型动态生成的，请严格遵守）：
    <interface_definition>
    def solve_generator_bidding_strategy(boundary_conditions):
        """
        Args:
            boundary_conditions (dict):
                {dynamic_input_docstring}

        Returns:
            results (dict):
                {dynamic_output_docstring}
        """
    </interface_definition>

    3. **编写要求**：
    - 必须严格对应上述接口定义中的 key 名称读取数据和存储结果。
    - 代码结构：数据预处理 -> 定义变量 -> 定义约束 -> 定义目标函数 -> 求解 -> 返回结果。
    - 求解器：Gurobi。
    - 所有约束必须根据 <math_model></math_model> 中的公式编写。
    ''',
}