from sympy import symbols, sympify, simplify, Eq

def normalize_model(model_dict):
    """
    输入: 模型字典
    {
      "vars": ["x","y"],
      "params": ["c1","c2","D"],
      "constraints": ["x + y <= D", "x >= 0"],
      "objective": "minimize: c1*x + c2*y"
    }
    输出: (变量符号, 参数符号, 目标函数 sympy expr, 约束列表 sympy expr)
    """
    # 定义符号
    var_names = model_dict.get("vars", [])
    param_names = model_dict.get("params", [])
    syms_var = symbols(" ".join(var_names)) if var_names else []
    syms_param = symbols(" ".join(param_names)) if param_names else []
    
    name2sym = {}
    if var_names:
        name2sym.update(dict(zip(var_names, syms_var if isinstance(syms_var, (list,tuple)) else [syms_var])))
    if param_names:
        name2sym.update(dict(zip(param_names, syms_param if isinstance(syms_param, (list,tuple)) else [syms_param])))
    
    # 目标函数
    obj = model_dict.get("objective", "").strip()
    is_min = True
    if obj.lower().startswith("minimize"):
        expr = obj.split(":",1)[1]
        is_min = True
    elif obj.lower().startswith("maximize"):
        expr = obj.split(":",1)[1]
        is_min = False
    else:
        expr = obj
    obj_expr = sympify(expr, locals=name2sym)
    if not is_min:   # 统一为最小化
        obj_expr = -obj_expr
    
    # 约束
    constraints = []
    for c in model_dict.get("constraints", []):
        if "<=" in c:
            left, right = c.split("<=")
            constraints.append(sympify(left, locals=name2sym) - sympify(right, locals=name2sym) <= 0)
        elif ">=" in c:
            left, right = c.split(">=")
            constraints.append(sympify(left, locals=name2sym) - sympify(right, locals=name2sym) >= 0)
        elif "=" in c:
            left, right = c.split("=")
            constraints.append(Eq(sympify(left, locals=name2sym) - sympify(right, locals=name2sym), 0))
    
    return syms_var, syms_param, obj_expr, constraints


def compare_models(modelA, modelB):
    varsA, paramsA, objA, consA = normalize_model(modelA)
    varsB, paramsB, objB, consB = normalize_model(modelB)
    
    # 1) 检查变量/参数集合
    if set(modelA.get("vars",[])) != set(modelB.get("vars",[])):
        return False, "决策变量集合不同"
    if set(modelA.get("params",[])) != set(modelB.get("params",[])):
        return False, "参数集合不同"
    
    # 2) 检查目标函数
    diff = simplify(objA - objB)
    if diff == 0:
        obj_equiv = True
    elif diff.is_Number:  # 只差常数
        obj_equiv = True
    else:
        obj_equiv = False
    
    # 3) 检查约束集合（符号化简对比）
    cons_equiv = True
    if len(consA) != len(consB):
        cons_equiv = False
    else:
        # 两个约束集合需要逐一匹配（无序）
        unmatched = consB[:]
        for ca in consA:
            found = False
            for cb in unmatched:
                if simplify(ca.lhs - cb.lhs) == 0 and str(ca.rel_op) == str(cb.rel_op):
                    found = True
                    unmatched.remove(cb)
                    break
            if not found:
                cons_equiv = False
                break
    
    # 4) 返回结果
    if obj_equiv and cons_equiv:
        return True, "模型等价"
    else:
        return False, f"目标等价: {obj_equiv}, 约束等价: {cons_equiv}"


modelA = {
    "vars": ["Q_bid_LT1", "Q_bid_LT2", "P_bid_LT1", "P_bid_LT2"],
    "params": ["Q_user", "P_DA", "P_LTclear", "Q_base_LT", "Q_max_req", "P_min_LT", "P_max_LT"],
    "constraints": ["P_min_LT <= P_bid_LT1 <= P_bid_LT2 <= P_max_LT", "Q_bid_LT1 = Q_bid_LT2", "Q_bid_LT1 >= 0", "Q_bid_LT2 >= 0"],
    "objective": "minimize: -(P_DA - P_LTclear) * Q_LTclear + 1.5 * (P_LTclear - P_DA) * (Q_min_req - Q_total_LT) + 1.2 * (P_DA - P_LTclear) * (Q_total_LT - Q_max_req) + 1.1 * (P_LTclear - P_DA) * (0.8Q_user - Q_total_LT) + 0.9 * (P_DA - P_LTclear) * (Q_total_LT - 1.15Q_user)"
}

modelB = {
    "vars": ["Q_bid_LT1", "Q_bid_LT2", "P_bid_LT1", "P_bid_LT2"],
    "params": ["Q_user", "P_DA", "P_LTclear", "Q_base_LT", "Q_max_req", "P_min_LT", "P_max_LT"],
    "constraints": ["P_min_LT <= P_bid_LT1 <= P_bid_LT2 <= P_max_LT", "Q_bid_LT1 = Q_bid_LT2", "Q_bid_LT1 >= 0", "Q_bid_LT2 >= 0"],
    "objective": "minimize: -(P_DA - P_LTclear) * Q_LTclear + 1.5 * (P_LTclear - P_DA) * (Q_min_req - (Q_bid_LT1 + Q_bid_LT2)) + 1.2 * (P_DA - P_LTclear) * ((Q_bid_LT1 + Q_bid_LT2) - Q_max_req) + 1.1 * (P_LTclear - P_DA) * (0.8Q_user - Q_total_LT) + 0.9 * (P_DA - P_LTclear) * (Q_total_LT - 1.15Q_user)"
}

flag = compare_models(modelA, modelB)