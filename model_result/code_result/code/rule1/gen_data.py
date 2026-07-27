import numpy as np
import matplotlib.pyplot as plt
import json

def generate_retailer_lt_test_case():
    """
    生成山西电力市场售电公司旬度中长期交易测试数据
    对应规则文件：rule1.txt
    日期：2025年7月21日 (T=96)
    """
    T = 96
    time_steps = [f"{h:02d}:{m:02d}" for h in range(24) for m in (0, 15, 30, 45)]
    
    # 1. 模拟用户实际负荷曲线 (D_t)
    # 模拟夏季典型负荷：中午低谷(光伏影响)，晚高峰突出
    x = np.linspace(0, 24, T)
    base_load = 100  # MW
    # 叠加正弦波模拟早晚高峰
    load_curve = base_load + \
                 40 * np.sin(np.pi * (x - 6) / 12) + \
                 30 * np.exp(-((x - 20)**2) / 4) # 晚高峰
    # 添加少量随机波动
    load_curve += np.random.normal(0, 2, T)
    actual_load = np.maximum(load_curve, 50).tolist()

    # 2. 系统下发的存量中长期合约 (Q_Base)
    # 规则：系统提供指定套餐，仓位为用户分时电量的60% 
    base_contract_ratio = 0.60
    base_contract_price = 310.0 # 元/MWh
    
    q_base = [load * base_contract_ratio for load in actual_load]
    p_base = [base_contract_price] * T

    # 3. 价格预测 (关键决策变量)
    # 规则涉及现货价格(P_Spot)和旬度成交价(P_TenDay)的差价考核
    
    # 模拟现货价格 P_Spot (波动大，午间低，晚间高)
    p_spot = 300 + 100 * np.sin(np.pi * (x - 18) / 12) 
    # 午间洼地
    p_spot[40:60] = p_spot[40:60] * 0.4
    # 晚高峰尖峰
    p_spot[72:84] = p_spot[72:84] * 1.5
    p_spot_forecast = np.maximum(p_spot, 0).tolist()

    # 模拟旬度交易预期出清价 P_TenDay (相对平稳，略高于现货均价以模拟风险溢价)
    # 假设市场预期旬度价格在 320-380 之间波动
    p_tenday_forecast = (350 + 20 * np.cos(np.pi * (x - 10) / 12)).tolist()

    # 4. 考核参数设定 (从规则中提取)
    # 来源：[cite: 1, 2]
    constraints_params = {
        # 缺额回收阈值：90%
        'shortage_threshold_ratio': 0.90, 
        # 超额回收阈值：108% (1.2 * (1.5 - 0.6))
        'excess_threshold_ratio': 1.08,   
        # 偏差考核下限：80%
        'deviation_min_ratio': 0.80,
        # 偏差考核上限：115%
        'deviation_max_ratio': 1.15,
        
        # 考核系数
        'shortage_penalty_coef': 1.5,  # 1.5倍差价
        'excess_penalty_coef': 1.2,    # 1.2倍差价
        'deviation_min_coef': 1.1,     # 1.1倍差价
        'deviation_max_coef': 0.9,     # 0.9倍差价
    }

    # 构建边界条件字典
    boundary_conditions = {
        'T': T,
        'dt': 0.25, # 15分钟 = 0.25小时
        'time': time_steps,
        
        # 核心数据：实际负荷
        'actual_load': actual_load,
        
        # 存量合约信息
        'Q_base': q_base,
        'P_base': p_base,
        
        # 价格预测信息
        'P_spot_forecast': p_spot_forecast,   # 用于计算差价考核
        'P_tenday_forecast': p_tenday_forecast, # 决策时的预期成交价
        
        # 规则参数
        'rule_params': constraints_params,
        
        # 竞赛特定限制
        # "售电公司量价曲线只能报两段且两段电量必须一样" 
        # 这意味着我们在优化模型中，对于每个时刻t，实际上是决策一个总买入量 Q_buy_t
        'bidding_segments': 2,
        
        # 大M
        'M': 10000
    }

    return boundary_conditions

# 生成数据
test_data = generate_retailer_lt_test_case()

# 打印部分数据验证
print(f"Time Step 0 (00:00): Load={test_data['actual_load'][0]:.2f}, Base_Q={test_data['Q_base'][0]:.2f}")
print(f"Time Step 48 (12:00): Load={test_data['actual_load'][48]:.2f}, Spot_Price={test_data['P_spot_forecast'][48]:.2f}")
print("Rule Parameters Loaded:", test_data['rule_params'])

with open("../model_result/code_result/code/rule1/rule1_test_data.json", "w") as f:
    json.dump(test_data, f, indent=4, ensure_ascii=False)