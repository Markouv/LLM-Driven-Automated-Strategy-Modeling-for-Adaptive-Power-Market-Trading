import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import json
import pandas as pd
from datetime import datetime

def plot_type4(results):
    """
    根据 results_type1.json 数据格式绘制图表
    
    Args:
        results: 包含以下键的字典：
            - 'time': 时间字符串列表
            - 'own_gen_units': 机组编号列表
            - 'gen_output': 字典，key为机组编号，value为出力列表
            - 'gen_status': 字典，key为机组编号，value为状态列表
            - 'price_forecast': 字典，key为节点编号（字符串），value为价格列表
            - 'load_forecast': 字典，key为节点编号（字符串），value为负荷需求列表
    """
    fig, axes = plt.subplots(4, 1, figsize=(15, 14), sharex=False)
    fig.suptitle('Optimal Generation Schedule and Market Prices', fontsize=16)
    
    # 构建时间索引：将时间字符串转换为时间索引
    time_strs = results['time']
    # 将 "0:00" 格式转换为 datetime
    time_index = []
    for t_str in time_strs:
        hour, minute = map(int, t_str.split(':'))
        # 使用一个基准日期（2024-01-01）
        time_index.append(datetime(2024, 1, 1, hour, minute))
    
    # 构建 DataFrame
    df_data = {}
    for g in results['own_gen_units']:
        df_data[f'Power_{g}'] = results['gen_output'][g]
        df_data[f'Status_{g}'] = results['gen_status'][g]
    df_data['Load_4'] = results['load_forecast']['4']
    df_data['Load_5'] = results['load_forecast']['5']
    
    df = pd.DataFrame(df_data, index=time_index)
    
    # --- 图1: 各机组出力 ---
    ax1 = axes[0]
    for g in results['own_gen_units']:
        ax1.plot(df.index, df[f'Power_{g}'], label=f'Power Output {g}', linewidth=2)
    # ax1.plot(df.index, df['Load_4'], label='Load 4', linewidth=2)
    # ax1.plot(df.index, df['Load_5'], label='Load 5', linewidth=2)
    ax1.set_ylabel('Power Output (MW)', fontsize=12)
    ax1.set_title('Unit Power Dispatch', fontsize=14)
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.6)

    # --- 图2: 各机组启停状态 ---
    ax2 = axes[1]
    for i, g in enumerate(results['own_gen_units']):
        # 使用填充图来表示开机状态
        status_values = df[f'Status_{g}'].values
        ax2.fill_between(df.index, i - 0.4, i + 0.4, where=status_values > 0.5, 
                            label=f'Unit {g} ON', alpha=0.7)
    ax2.set_yticks(range(len(results['own_gen_units'])))
    ax2.set_yticklabels(results['own_gen_units'])
    ax2.set_ylabel('Unit Status', fontsize=12)
    ax2.set_title('Unit Commitment Status', fontsize=14)
    ax2.set_ylim(-0.5, len(results['own_gen_units']) - 0.5)
    ax2.legend()

    # --- 图3: 节点电价预测 ---
    ax3 = axes[2]
    # 从 price_forecast 字典中获取所有节点
    unique_nodes = sorted(results['price_forecast'].keys(), key=lambda x: int(x))
    for node in unique_nodes:
        price_list = results['price_forecast'][node]
        ax3.plot(df.index, price_list, label=f'Predicted Price Node {node}', linewidth=2)
    # ax3.set_xlabel('Time of Day', fontsize=12)
    ax3.set_ylabel('Price (Yuan/MWh)', fontsize=12)
    ax3.set_title('Day-Ahead Nodal Price Forecast', fontsize=14)
    ax3.legend()
    ax3.grid(True, linestyle='--', alpha=0.6)
    
    # 格式化 x 轴时间显示
    ax3.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    ax3.xaxis.set_major_locator(mdates.HourLocator(interval=2))
    plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    # --- 图4: 利润与成本 ---
    ax4 = axes[3]
    units = results['own_gen_units']
    x = range(len(units))
    width = 0.25
    revenue = [results['gen_revenue'][g] for g in units]
    cost = [results['gen_cost'][g] for g in units]
    profit = [results['gen_profit'][g] for g in units]

    bars_revenue = ax4.bar([xi - width for xi in x], revenue, width=width, label='Revenue', color='tab:green')
    bars_cost = ax4.bar(x, cost, width=width, label='Cost', color='tab:orange')
    bars_profit = ax4.bar([xi + width for xi in x], profit, width=width, label='Profit', color='tab:blue')

    ax4.set_xticks(x)
    ax4.set_xticklabels(units)
    ax4.set_ylabel('Amount (CNY)', fontsize=12)
    ax4.set_title('Unit Revenue / Cost / Profit', fontsize=14)
    ax4.legend()
    ax4.grid(True, linestyle='--', alpha=0.6)

    # 在每个柱状图上标上数值
    def autolabel(bars):
        for bar in bars:
            height = bar.get_height()
            ax4.annotate(f'{height:.0f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=10)

    autolabel(bars_revenue)
    autolabel(bars_cost)
    autolabel(bars_profit)

    plt.tight_layout(rect=[0, 0, 1, 0.96])

    return fig
    
if __name__ == "__main__":
    with open("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/results_type4.json", "r") as f:
        results = json.load(f)
    
    fig = plot_type4(results)
    plt.show()