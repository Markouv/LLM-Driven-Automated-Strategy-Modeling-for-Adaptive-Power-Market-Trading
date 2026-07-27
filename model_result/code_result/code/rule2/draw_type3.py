import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def plot_type3(results, boundary_conditions=None):
    """
    根据 results_type3.json 数据格式绘制图表（Cournot模型）
    绘制四张独立的图表：
    1. 各机组运行状态
    2. 各机组发电出力
    3. 各机组分段出力详情
    4. 各节点预测日前出清价格
    
    Args:
        results: 包含以下键的字典：
            - 'total_profit': 总利润值
            - 'unit_schedules': 字典，key为机组ID，value为包含以下字段的字典：
                - 'status': 运行状态序列 (u_g,t)，0或1
                - 'power_output': 机组计划发电出力序列 (q_g,t)
                - 'segment_power_output': 机组各成本分段的出力详情 (q_g,t,k)，二维列表
            - 'market_outcomes': 字典，key为节点ID，value为包含以下字段的字典：
                - 'clearing_price': 预测日前出清价格序列 (P_n,t)
        boundary_conditions: 可选，边界条件（未使用）
    """
    # 提取数据
    total_profit = results.get('total_profit', 0)
    unit_schedules = results.get('unit_schedules', {})
    market_outcomes = results.get('market_outcomes', {})
    
    if not unit_schedules:
        print("警告: 没有找到机组数据")
        return None
    
    # 获取机组列表和时间序列
    unit_ids = list(unit_schedules.keys())
    first_unit = unit_ids[0]
    num_periods = len(unit_schedules[first_unit]['status'])
    
    # 生成时间索引（15分钟间隔）
    start_time = datetime(2024, 1, 1, 0, 0)
    time_index = [start_time + timedelta(minutes=15*i) for i in range(num_periods)]
    
    # 创建四个独立的图形
    fig1, ax1 = plt.subplots(figsize=(15, 6))
    fig2, ax2 = plt.subplots(figsize=(15, 6))
    fig3, ax3 = plt.subplots(figsize=(15, 8))
    fig4, ax4 = plt.subplots(figsize=(15, 6))
    
    # ========== 图1: 各机组运行状态 ==========
    ax1.set_title(f'Unit Commitment Status (Total Profit: {total_profit:,.2f})', fontsize=14, fontweight='bold')
    
    # 为每个机组绘制状态条形图
    unit_y_positions = {}
    for idx, unit_id in enumerate(unit_ids):
        status_values = unit_schedules[unit_id]['status']
        y_pos = idx
        unit_y_positions[unit_id] = y_pos
        
        # 使用 fill_between 绘制状态（1为开启，0为关闭）
        ax1.fill_between(time_index, y_pos - 0.4, y_pos + 0.4, 
                         where=[s > 0.5 for s in status_values],
                         label=f'Unit {unit_id} ON', alpha=0.7, color=f'C{idx}')
    
    ax1.set_yticks(range(len(unit_ids)))
    ax1.set_yticklabels(unit_ids)
    ax1.set_ylabel('Unit ID', fontsize=12)
    ax1.set_xlabel('Time of Day', fontsize=12)
    ax1.set_ylim(-0.5, len(unit_ids) - 0.5)
    ax1.legend(loc='upper right')
    ax1.grid(True, linestyle='--', alpha=0.3, axis='x')
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    ax1.xaxis.set_major_locator(mdates.HourLocator(interval=4))
    plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
    fig1.tight_layout()
    
    # ========== 图2: 各机组发电出力 ==========
    ax2.set_title('Unit Power Output (Power Dispatch)', fontsize=14, fontweight='bold')
    
    for idx, unit_id in enumerate(unit_ids):
        power_output = unit_schedules[unit_id]['power_output']
        ax2.plot(time_index, power_output, label=f'Unit {unit_id}', 
                linewidth=2, marker='o', markersize=3, alpha=0.8, color=f'C{idx}')
    
    ax2.set_ylabel('Power Output (MW)', fontsize=12)
    ax2.set_xlabel('Time of Day', fontsize=12)
    ax2.legend(loc='upper right')
    ax2.grid(True, linestyle='--', alpha=0.3)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    ax2.xaxis.set_major_locator(mdates.HourLocator(interval=4))
    plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
    fig2.tight_layout()
    
    # ========== 图3: 各机组分段出力详情 ==========
    num_units = len(unit_ids)
    fig3.suptitle('Unit Segment Power Output Details', fontsize=16, fontweight='bold')
    
    # 确定分段数量
    first_segment_data = unit_schedules[first_unit]['segment_power_output']
    num_segments = len(first_segment_data[0]) if first_segment_data else 0
    
    # 为每个机组创建子图
    for idx, unit_id in enumerate(unit_ids):
        ax = fig3.add_subplot(num_units, 1, idx + 1)
        
        segment_data = unit_schedules[unit_id]['segment_power_output']
        
        # 转换为数组便于堆叠绘图
        segment_array = np.array(segment_data)  # shape: (num_periods, num_segments)
        
        # 使用堆叠面积图显示各分段出力
        colors = plt.cm.tab10(np.linspace(0, 1, num_segments))
        ax.stackplot(time_index, *segment_array.T, 
                    labels=[f'Segment {i+1}' for i in range(num_segments)],
                    alpha=0.7, colors=colors)
        
        # 同时绘制总出力线（用于验证）
        total_power = unit_schedules[unit_id]['power_output']
        ax.plot(time_index, total_power, 'k--', linewidth=1.5, 
               label='Total Power', alpha=0.5)
        
        ax.set_ylabel(f'{unit_id}\nPower (MW)', fontsize=10)
        ax.set_title(f'Unit {unit_id} Segment Power Output', fontsize=12)
        ax.legend(loc='upper right', ncol=min(6, num_segments + 1), fontsize=8)
        ax.grid(True, linestyle='--', alpha=0.3)
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        ax.xaxis.set_major_locator(mdates.HourLocator(interval=4))
        
        if idx == num_units - 1:  # 最后一个子图显示x轴标签
            ax.set_xlabel('Time of Day', fontsize=12)
            plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
        else:
            ax.set_xticklabels([])
    
    fig3.tight_layout()
    
    # ========== 图4: 各节点预测日前出清价格 ==========
    if market_outcomes:
        ax4.set_title('Market Clearing Price by Node', fontsize=14, fontweight='bold')
        
        node_ids = list(market_outcomes.keys())
        for idx, node_id in enumerate(node_ids):
            clearing_price = market_outcomes[node_id]['clearing_price']
            ax4.plot(time_index, clearing_price, label=f'Node {node_id}', 
                    linewidth=2, marker='o', markersize=3, alpha=0.8, color=f'C{idx}')
        
        ax4.set_ylabel('Clearing Price', fontsize=12)
        ax4.set_xlabel('Time of Day', fontsize=12)
        ax4.legend(loc='upper right')
        ax4.grid(True, linestyle='--', alpha=0.3)
        ax4.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        ax4.xaxis.set_major_locator(mdates.HourLocator(interval=4))
        plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45, ha='right')
        fig4.tight_layout()
    else:
        ax4.text(0.5, 0.5, 'No market outcome data available', 
                ha='center', va='center', transform=ax4.transAxes, fontsize=12)
        ax4.set_title('Market Clearing Price by Node', fontsize=14, fontweight='bold')
        fig4.tight_layout()
    
    return [fig1, fig2, fig3, fig4]


if __name__ == "__main__":
    import os
    
    base_path = "/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code"
    results_path = os.path.join(base_path, "results_type3.json")
    
    # 加载结果数据
    with open(results_path, "r", encoding='utf-8') as f:
        results = json.load(f)
    
    # 绘制图表
    figures = plot_type3(results)
    
    if figures:
        # 显示所有图形
        for fig in figures:
            plt.figure(fig.number)
            plt.show()
    else:
        print("绘图失败")