from prompt.cot_prompt import *
from prompt.equ_test_code import *
from API.api import *
import numpy as np

rule = '''
一、竞赛内容
本次竞赛遵循山西电力市场规则，竞赛采用“中长期旬交易+日前全电量市场+实时全电量市场”的集中式电力交易规则场景。参赛队伍扮演的身份均为售电公司。为体现竞赛公平性，参赛队伍所代理用户曲线一致。每个队伍设有单独成绩，按照系统设定的评价标准进行排名。

二、竞赛组织
1、竞赛形式
组队形式：每个参赛队伍 1 个账号，运营 1 家售电企业；
历史数据发放：2025 年 7 月 9 日至 7 月 12 日；竞赛时间：2025 年 7 月 16日至 7 月 31 日；
交易标的：2025 年 7 月 21 日至 7 月 31 日的中长期旬电量和现货电量；
旬度集中竞价交易组织日：2025 年 7 月 16 日；
日前交易组织日：2025 年 7 月 20 日至 7 月 30 日，其中，7 月 20 日申报 7 月 21 日的日前电量，以此类推；
竞赛方式与结果发布：利用互联网进行在线竞赛；竞赛开始后，每日公布排名前 50 名队伍，竞赛结束后系统后台自动记录收集大赛成绩，2025 年 8 月 1 日 24:00 公布最终排名（如遇山西电力交易中心有任何数据发布延迟，则排名公布时间顺延）。

2、竞赛主体
本次竞赛的主体参与市场的身份均为售电公司。

3、竞赛规则
（一）依据山西省电力市场现行规则，旬度交易采取集中竞价方式，售电公司报量报价；
（二）日前交易采取集中竞价方式，售电公司报量不报价。其中运行日为 D日，竞价日为运行日前一日（D-1）。
（三）用户负荷曲线 96 点数据由系统统一给定，并作为实际负荷结算依据。竞赛期间，用户每日曲线不变。
（四）旬度交易以上的中长期合约由系统提供指定套餐，类型为火电，平均价格为 310 元/MWh，仓位为用户分时电量的60%。
（五）若参赛队伍旬竞申报数据缺失，系统默认该队伍在中长期交易阶段**不参与旬交易**；若参赛队伍日前申报数据缺失，系统默认该队伍在现货交易阶段**按实际用电量申报日前现货电量**。

三、交易环节
1、信息披露
披露内容与山西电力现货市场信息主要披露内容一致，包括：正负备用需求，省内负荷及联络线情况等。
2、旬度集中竞价交易
集中竞价交易是指经营主体按照交易公告给出的标准交易曲线、交易执行起止时间，通过交易平台申报交易电量、交易价格，交易机构按高低匹配法或统一边际法进行出清，具体出清方式以交易公告为准，经交易校核后形成交易结果。
（1）边界条件
在交易日前，市场发布旬度集中竞价交易边界条件，含每个时段的可买量上限、可卖量上限、价格上限、价格下限，各经营主体需要以此边界条件为基础进行交易申报。
（2）交易申报
各参赛队伍根据系统设定，申报交易电量、交易电价。在交易申报期限内，以申报截至前最后一次有效申报作为最终申报。
申报要求：依据山西省现行规则，售电公司量价曲线只能报两段且两段电量必须一样。两段价格均需要在限价区间以内（价格可以等于限价边界值）。
申报截至时间：2025 年 7 月 16 日 9：25 前。
旬交易分时成交结果适用于 7 月 21 日-7 月 31 日每天，只需申报一次。
（3）交易出清与结算
竞赛平台依据山西市场交易出清结果，按照真实市场出清价格及出清比例对各参赛队伍进行结算，结算价格为市场出清电价。当用户申报买卖方向为买入时，若市场出清电价高于申报电价，则无法出清；若市场出清电价低于申报电价，则出清成功。当用户申报买卖方向为卖出时，若市场出清电价低于申报电价，则无法出清；若市场出清电价高于申报电价，则出清成功。当申报价格与市场出清价格相同时，按照山西省交易中心公布的买卖双方电量比例、等比例成交。
（4）中长期交易考核
本次大赛中长期考核方式参循山西省能源局《电力市场规则体系 V15.0》中的考核方式，以下为考核规则概述。
1. 旬度集中竞价缺额回收：现行规则要求，各时点中长期申报电量之和不得低于该时点实际用电量的 90%，缺额部分电量按照 1.5 倍的差价（中长期价格-现货价格）均价回收，差价为负时不回收。本次竞赛中，旬以上中长期交易电量由系统设定为60%，因此，旬度交易各时点申报电量低于该时点实际用电量的30%将被考核。
2. 旬度集中竞价超额回收：现行规则要求，各时点中长期申报电量之和不 得超过 1.2 * (1.5 * 该时间点实际用电量 – 旬度及旬度以上火电交易电量– 旬度及旬度以上新能源交易电量），超额部分电量按照 1.2 倍的差价（现货价格-中长期价格）均价回收，差价为负时不回收。本次竞赛中，旬以上中长期交易电量由系统设定为60%，且全部为火电交易电量，因此，旬度交易各时点申报电量超过当旬该时点实际用电量的108%将被考核。
3. 中长期曲线偏差回收：每天各时点中长期净合约电量（本次竞赛中为旬度及旬度以上合约电量，旬以上中长期交易电量由系统设定为60%）若小于实际用电量的 80%，则按照 1.1 倍中长期与现货差价回收（1.1 *（中长期价格-现货价格）），差价为负时不回收；每天各时点中长期净合约电量若大于实际用电量的 115%，则按照 0.9 倍现货与中长期差价回收（0.9 *（现货价格-中长期价格）），差价为负时不回收。
注：本次竞赛不涉及月度及以上交易，为公平起见，公式中的中长期价格采用竞赛当旬的旬度集中竞价出清价格，现货价格采用当旬对应时间点的现货日前市场用户侧统一结算点加权均价。
'''

decision_variables = '''
$Q_{d,t}^{LT,bid,n}$: 在特定日期 $d$ 和时间点 $t$ 旬度中长期市场申报的第 $n$ 段电量（MWh），$n \in \{1, 2\}$。
$P_{d,t}^{LT,bid,n}$: 在特定日期 $d$ 和时间点 $t$ 旬度中长期市场申报的第 $n$ 段价格（元/MWh），$n \in \{1, 2\}$。
$Q_{d,t}^{LT,clear}$: 在特定日期 $d$ 和时间点 $t$ 旬度中长期市场出清的电量（MWh）。
$P_{d,t}^{LT,clear}$: 在特定日期 $d$ 和时间点 $t$ 旬度中长期市场出清的价格（元/MWh）。
'''

N = 5
threshold = 1
prompt = prompt_gen.format(rule=rule)

# print("# Claud")
# claud_result = ClaudGenerate(prompt)
# # claud_result = claud_result.replace('\\\\', '\\')
# print(claud_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# GPT")
# gpt_result = GPTGenerate(prompt)
# gpt_result = gpt_result.replace('\\[', '$$').replace('\\]', '$$')
# print(gpt_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Gemini")
# gemini_result = GeminiGenerate(prompt)
# print(gemini_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Grok")
# grok_result = GrokGenerate(prompt)
# grok_result = grok_result.replace('\\[', '$$').replace('\\]', '$$')
# grok_result = grok_result.replace('\\(', '$').replace('\\)', '$')
# print(grok_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Qwen")
# qwen_result = QwenGenerate(prompt)
# qwen_result = qwen_result.replace('\\[', '$$').replace('\\]', '$$')
# qwen_result = qwen_result.replace('\\(', '$').replace('\\)', '$')
# print(qwen_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Deepseek")
# deepseek_result = DeepseekGenerate(prompt)
# deepseek_result = deepseek_result.replace('\\[', '$$').replace('\\]', '$$')
# print(deepseek_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Kimi")
# kimi_result = KimiGenerate(prompt)
# kimi_result = kimi_result.replace('\\[', '$$').replace('\\]', '$$')
# print(kimi_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Seed")
# seed_result = SeedGenerate(prompt)
# seed_result = seed_result.replace('\\[', '$$').replace('\\]', '$$')
# print(seed_result)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')

# deepseek_result_list = []
# for i in range(N):
#     deepseek_result = DeepseekGenerate(prompt)
#     deepseek_result = deepseek_result.replace('\\[', '$$').replace('\\]', '$$')
#     deepseek_result_list.append(deepseek_result)
gemini_result_list = []
for i in range(N):
    gemini_result = GeminiGenerate(prompt)
    gemini_result_list.append(gemini_result)

# gemini_result_list = []
# for i in range(N):
#     gemini_result = GeminiGenerate(prompt)
#     gemini_result_list.append(gemini_result)
    # print(gemini_result)

# prompt = reflection_prompt.format(initial=gemini_result)
# prompt = reflection_prompt.format(initial=deepseek_result)
# print("# Claud judge")
# reflection = ClaudGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# GPT judge")
# reflection = GPTGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Gemini judge")
# reflection = GeminiGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Grok judge")
# reflection = GrokGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Qwen judge")
# reflection = QwenGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Deepseek judge")
# reflection = DeepseekGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Kimi judge")
# reflection = KimiGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
# print("# Seed judge")
# reflection = SeedGenerate(prompt)
# print(reflection)
# print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')

reflection_list = []
for i in range(N):
    # prompt = reflection_prompt.format(initial=deepseek_result_list[i])
    prompt = reflection_prompt.format(initial=gemini_result_list[i])
    reflection = DeepseekGenerate(prompt)
    reflection_list.append(reflection)
    

revision_list = []
for i in range(N):
    prompt = revise_prompt.format(math_model=gemini_result_list[i], advice=reflection_list[i])
    revision = GeminiGenerate(prompt)
    revision_list.append(revision)
    print(revision)
    print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
    
json_list = []
for i in range(N):
    prompt = extraction_prompt.replace("{revised_math_model}", revision_list[i])
    json_result = GeminiGenerate(prompt)
    json_list.append(json_result)
    print(json_result)
    print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')

# code_list = []
# for i in range(N):
#     if i == 0:
#         prompt = code_prompt1.format(math_model=revision_list[i])
#         code = GPTGenerate(prompt)
#         print(code)
#         parts = code.split("```python")[1].split("```")[0]
#         example_code = parts
#         code_list.append(parts)
#         print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
#     else:
#         prompt = code_prompt2.format(math_model=revision_list[i], code=example_code)
#         code = GPTGenerate(prompt)
#         print(code)
#         parts = code.split("```python")[1].split("```")[0]
#         code_list.append(parts)
#         print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
        
code_list = []
for i in range(N):
    if i == 0:
        prompt = code_prompt1.format(json_math_model=json_list[i])
        code = GPTGenerate(prompt)
        print(code)
        parts = code.split("```python")[1].split("```")[0]
        example_code = parts
        code_list.append(parts)
        print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
    else:
        prompt = code_prompt2.format(json_math_model=json_list[i], code=example_code)
        code = GPTGenerate(prompt)
        print(code)
        parts = code.split("```python")[1].split("```")[0]
        code_list.append(parts)
        print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')
    
score_matrix = np.zeros((N, N))
for i in range(N):
    for j in range(i+1, N):
        try:
            score_matrix[i][j] = split_similarity(code_list[i], code_list[j])
        except:
            score_matrix[i][j] = code_similarity(code_list[i], code_list[j])
        score_matrix[j][i] = score_matrix[i][j]

print(score_matrix)        
sum_score = score_matrix.sum(axis=1)

idx = np.argmax(sum_score)
idx_second = np.argsort(sum_score)[-2]
print("# Final result")
x = np.random.rand()
if x > threshold:
    print(revision_list[idx])
else:
    print(revision_list[idx_second])
print('～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～～')

