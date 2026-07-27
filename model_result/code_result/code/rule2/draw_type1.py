import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def plot_type1(results):
    """
    根据 results_type1.json 数据格式绘制图表
    
    Args:
        results: 包含以下键的字典：
            - 'total_profit': 总利润值
            - 'unit_schedules': 字典，key为机组编号，value为包含以下字段的字典：
                - 'status': 运行状态序列 (u_g,t)，0或1
                - 'power_output': 机组计划中标出力序列 (q_g,t)
                - 'segment_power_output': 机组各成本分段的出力详情 (q_g,t,n)，二维列表
    """
    # 提取数据
    total_profit = results.get('total_profit', 0)
    unit_schedules = results.get('unit_schedules', {})
    
    if not unit_schedules:
        print("警告: 没有找到机组数据")
        return None
    
    # 获取机组列表和时间序列
    unit_ids = list(unit_schedules.keys())
    first_unit = unit_ids[0]
    num_periods = len(unit_schedules[first_unit]['status'])
    
    # 生成时间索引（15分钟间隔，96个时段）
    start_time = datetime(2024, 1, 1, 0, 0)
    time_index = [start_time + timedelta(minutes=15*i) for i in range(num_periods)]
    
    # 创建三个独立的图形
    fig1, ax1 = plt.subplots(figsize=(15, 6))
    fig2, ax2 = plt.subplots(figsize=(15, 6))
    fig3 = plt.figure(figsize=(15, 8))  # 图3使用 add_subplot，所以只创建 figure
    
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
    
    # ========== 图2: 各机组中标出力 ==========
    ax2.set_title('Unit Power Dispatch (Awarded Quantity)', fontsize=14, fontweight='bold')
    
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
    
    # ========== 图3: 各机组各成本段出力详情 ==========
    # 为每个机组创建子图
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
    
    return [fig1, fig2, fig3]


def plot_unit_segments_and_lmp(boundary_conditions):
    """
    绘制机组分段成本和 LMP 预测价格
    
    Args:
        boundary_conditions: 包含 unit_params 和 da_lmp_forecast 的字典
    """
    unit_params = boundary_conditions.get('unit_params', {})
    da_lmp_forecast = boundary_conditions.get('da_lmp_forecast', {})
    
    if not unit_params:
        print("警告: 没有找到机组参数数据")
        return None
    
    # 创建图形
    fig4, ax4 = plt.subplots(figsize=(14, 8))
    
    unit_ids = list(unit_params.keys())
    colors = plt.cm.tab10(np.linspace(0, 1, len(unit_ids)))
    
    # 为每个机组绘制分段成本曲线
    for idx, unit_id in enumerate(unit_ids):
        unit_info = unit_params[unit_id]
        segments = unit_info.get('segments', [])
        node = unit_info.get('node', '')
        
        if not segments:
            continue
        
        # 构建分段成本曲线（阶梯函数）
        # x: 累积容量, y: 成本
        x_points = []
        y_points = []
        
        cumulative_capacity = 0
        for seg in segments:
            capacity = seg.get('capacity', 0)
            cost = seg.get('cost', 0)
            # 添加阶梯点
            x_points.append(cumulative_capacity)
            y_points.append(cost)
            cumulative_capacity += capacity
            x_points.append(cumulative_capacity)
            y_points.append(cost)
        
        # 绘制分段成本曲线（阶梯函数）
        ax4.step(x_points, y_points, where='post', 
                label=f'{unit_id} Segment Cost', 
                linewidth=2.5, color=colors[idx], alpha=0.8)
    
    # 绘制 LMP 预测价格（显示统计信息）
    lmp_stats = {}
    for node_id, lmp_values in da_lmp_forecast.items():
        if lmp_values:
            lmp_array = np.array(lmp_values)
            lmp_stats[node_id] = {
                'min': np.min(lmp_array),
                'max': np.max(lmp_array),
                'mean': np.mean(lmp_array),
                'median': np.median(lmp_array)
            }
    
    # 获取 x 轴范围
    x_max = max([sum([seg.get('capacity', 0) for seg in unit_params[u].get('segments', [])]) 
                 for u in unit_ids]) if unit_ids else 1000
    
    # 绘制 LMP 统计线
    lmp_colors = {'4': 'red', '5': 'orange'}
    for node_id, stats in lmp_stats.items():
        # 平均 LMP
        ax4.axhline(y=stats['mean'], color=lmp_colors.get(node_id, 'gray'), 
                   linestyle='--', linewidth=2, 
                   label=f'Node {node_id} LMP Mean ({stats["mean"]:.2f})', alpha=0.7)
        # LMP 范围（阴影区域）
        ax4.axhspan(stats['min'], stats['max'], 
                   color=lmp_colors.get(node_id, 'gray'), alpha=0.1)
        # 最小和最大 LMP 线
        ax4.axhline(y=stats['min'], color=lmp_colors.get(node_id, 'gray'), 
                   linestyle=':', linewidth=1.5, alpha=0.5)
        ax4.axhline(y=stats['max'], color=lmp_colors.get(node_id, 'gray'), 
                   linestyle=':', linewidth=1.5, alpha=0.5)
    
    ax4.set_xlabel('Cumulative Capacity (MW)', fontsize=12)
    ax4.set_ylabel('Cost / Price (元/MWh)', fontsize=12)
    ax4.set_title('Unit Segment Cost Curves and LMP Forecast Prices', 
                  fontsize=14, fontweight='bold')
    ax4.legend(loc='upper left', fontsize=10)
    ax4.grid(True, linestyle='--', alpha=0.3)
    ax4.set_xlim(0, x_max * 1.1)
    
    fig4.tight_layout()
    
    return fig4


def plot_unit_segments_and_lmp_detailed(boundary_conditions):
    """
    绘制机组分段成本和 LMP 预测价格的详细图表
    上横轴：容量（用于分段成本曲线）
    下横轴：时间（96点，用于LMP价格）
    纵轴：价格
    
    Args:
        boundary_conditions: 包含 unit_params 和 da_lmp_forecast 的字典
    """
    unit_params = boundary_conditions.get('unit_params', {})
    da_lmp_forecast = boundary_conditions.get('da_lmp_forecast', {})
    T = boundary_conditions.get('T', 96)
    
    if not unit_params:
        print("警告: 没有找到机组参数数据")
        return None
    
    # 创建图形和主坐标轴（用于LMP价格，下横轴）
    fig, ax1 = plt.subplots(figsize=(16, 8))
    
    unit_ids = list(unit_params.keys())
    colors = plt.cm.tab10(np.linspace(0, 1, len(unit_ids)))
    
    # ========== 下横轴：绘制 LMP 价格（时间序列）==========
    time_index = list(range(T))  # 0到95，共96个时段
    lmp_colors = {'4': 'red', '5': 'orange'}
    
    for node_id, lmp_values in da_lmp_forecast.items():
        if lmp_values and len(lmp_values) == T:
            ax1.plot(time_index, lmp_values, 
                    label=f'Node {node_id} LMP Forecast', 
                    color=lmp_colors.get(node_id, 'gray'),
                    linewidth=2, marker='o', markersize=3, alpha=0.7)
    
    ax1.set_xlabel('Time Period (96 periods)', fontsize=12)
    ax1.set_ylabel('Price (¥/MWh)', fontsize=12)
    ax1.grid(True, linestyle='--', alpha=0.3)
    ax1.set_xlim(0, T-1)
    
    # ========== 上横轴：绘制分段成本曲线（容量）==========
    # 创建共享y轴的上横轴
    ax2 = ax1.twiny()
    
    # 为每个机组绘制分段成本曲线
    for idx, unit_id in enumerate(unit_ids):
        unit_info = unit_params[unit_id]
        segments = unit_info.get('segments', [])
        
        if not segments:
            continue
        
        # 构建分段成本曲线（阶梯函数）
        # x: 累积容量, y: 成本
        x_points = []
        y_points = []
        
        cumulative_capacity = 0
        for seg in segments:
            capacity = seg.get('capacity', 0)
            cost = seg.get('cost', 0)
            # 添加阶梯点
            x_points.append(cumulative_capacity)
            y_points.append(cost)
            cumulative_capacity += capacity
            x_points.append(cumulative_capacity)
            y_points.append(cost)
        
        # 绘制分段成本曲线（阶梯函数）
        ax2.step(x_points, y_points, where='post', 
                label=f'{unit_id} Segment Cost', 
                linewidth=2.5, color=colors[idx], alpha=0.8)
        ax2.axhline(y=y_points[0], color=colors[idx], linestyle='--', linewidth=2.5, alpha=0.5)
    
    # 获取容量x轴范围
    x_max_capacity = max([sum([seg.get('capacity', 0) for seg in unit_params[u].get('segments', [])]) 
                          for u in unit_ids]) if unit_ids else 1000
    
    ax2.set_xlabel('Cumulative Capacity (MW)', fontsize=12)
    ax2.set_xlim(0, x_max_capacity * 1.1)
    ax2.tick_params(axis='x', labeltop=True, labelbottom=False)
    
    # 设置标题和图例
    ax1.set_title('Unit Segment Cost Curves (Top X-axis: Capacity) and LMP Forecast Prices (Bottom X-axis: Time)', 
                 fontsize=14, fontweight='bold', pad=20)
    
    # 合并图例
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=9, ncol=2)
    
    fig.tight_layout()
    
    return fig


if __name__ == "__main__":
    import os
    import sys
    
    base_path = "/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/rule2"
    results_path = os.path.join(base_path, "results_type1.json")
    
    # 加载结果数据
    with open(results_path, "r", encoding='utf-8') as f:
        results = json.load(f)
    
    # 绘制图表
    figures = plot_type1(results)
    
    boundary_conditions = {
        "T": 96,
        "dt": 0.25,
        "node_ids": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "unit_params": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node": "4",
                "num_segments": 10,
                "segments": [
                    {"capacity": 150, "cost": 280},
                    {"capacity": 16.67, "cost": 300},
                    {"capacity": 16.67, "cost": 320},
                    {"capacity": 16.67, "cost": 340},
                    {"capacity": 16.67, "cost": 360},
                    {"capacity": 16.67, "cost": 380},
                    {"capacity": 16.67, "cost": 400},
                    {"capacity": 16.67, "cost": 420},
                    {"capacity": 16.67, "cost": 440},
                    {"capacity": 16.67, "cost": 460}
                ],
                "cost_no_load": 80,
                "cost_startup": 450000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "p_min": 0,
                "p_max": 300,
                "ramp_up": 70,
                "ramp_down": 70,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node": "4",
                "num_segments": 10,
                "segments": [
                    {"capacity": 300, "cost": 230},
                    {"capacity": 33.33, "cost": 250},
                    {"capacity": 33.33, "cost": 270},
                    {"capacity": 33.33, "cost": 290},
                    {"capacity": 33.33, "cost": 310},
                    {"capacity": 33.33, "cost": 330},
                    {"capacity": 33.33, "cost": 350},
                    {"capacity": 33.33, "cost": 370},
                    {"capacity": 33.33, "cost": 390},
                    {"capacity": 33.33, "cost": 410}
                ],
                "cost_no_load": 100,
                "cost_startup": 600000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "p_min": 0,
                "p_max": 600,
                "ramp_up": 50,
                "ramp_down": 50,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node": "5",
                "num_segments": 10,
                "segments": [
                    {"capacity": 50, "cost": 550},
                    {"capacity": 5.56, "cost": 570},
                    {"capacity": 5.56, "cost": 590},
                    {"capacity": 5.56, "cost": 610},
                    {"capacity": 5.56, "cost": 630},
                    {"capacity": 5.56, "cost": 650},
                    {"capacity": 5.56, "cost": 670},
                    {"capacity": 5.56, "cost": 690},
                    {"capacity": 5.56, "cost": 710},
                    {"capacity": 5.56, "cost": 730}
                ],
                "cost_no_load": 50,
                "cost_startup": 50000,
                "initial_status": 1,
                "initial_power": 0,
                "initial_on_time": 1,
                "initial_off_time": 0,
                "min_on_time": 1,
                "min_off_time": 1,
                "p_min": 0,
                "p_max": 100,
                "ramp_up": 100,
                "ramp_down": 100,
                "contract_price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "contract_quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            }
        },
        "da_lmp_forecast": {
            "4" : [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
            "5" : [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77]
        },
        "Q_LT": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        },
        "P_LT": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        },
        "Q_dev": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        },
        "P_dev": {
            "g_c1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_c2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "g_g1": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        }
    }
    
    # 如果成功获取 boundary_conditions，绘制分段成本图
    if boundary_conditions:
        fig4 = plot_unit_segments_and_lmp(boundary_conditions)
        if fig4:
            figures.append(fig4)
        
        # 绘制新的分段成本和LMP价格详细图
        fig5 = plot_unit_segments_and_lmp_detailed(boundary_conditions)
        if fig5:
            figures.append(fig5)
    
    if figures:
        # 显示所有图形
        for fig in figures:
            plt.figure(fig.number)
            plt.show()
    else:
        print("绘图失败")
