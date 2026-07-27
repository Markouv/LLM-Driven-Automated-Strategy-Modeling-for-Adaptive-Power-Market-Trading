import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def plot_type2(results):
    """
    根据 results_type2.json 数据格式绘制图表
    
    绘制四张图：
    1. 各机组运行状态 "status"
    2. 各机组出力 "output_mw"（各场景）
    3. 各机组分段出力 "segment_output_mw"（各场景）
    4. 目标函数值、期望利润、风险价值、条件风险价值
    """
    # 提取数据
    unit_commitment_plan = results.get('unit_commitment_plan', {})
    scenario_dispatch_plan = results.get('scenario_dispatch_plan', {})
    financial_metrics = results.get('financial_metrics', {})
    
    if not unit_commitment_plan:
        print("警告: 没有找到机组数据")
        return None
    
    # 获取机组列表和时间序列
    unit_ids = list(unit_commitment_plan.keys())
    first_unit = unit_ids[0]
    num_periods = len(unit_commitment_plan[first_unit]['status'])
    
    # 生成时间索引（15分钟间隔，96个时段）
    start_time = datetime(2024, 1, 1, 0, 0)
    time_index = [start_time + timedelta(minutes=15*i) for i in range(num_periods)]
    
    # 获取场景列表
    scenarios = []
    if unit_ids and unit_ids[0] in scenario_dispatch_plan:
        if 'output_mw' in scenario_dispatch_plan[unit_ids[0]]:
            scenarios = sorted(list(scenario_dispatch_plan[unit_ids[0]]['output_mw'].keys()))
    
    # 创建四个独立的图形
    fig1, ax1 = plt.subplots(figsize=(15, 6))
    fig2, ax2 = plt.subplots(figsize=(15, 6))
    fig3 = plt.figure(figsize=(15, 8))  # 图3使用 add_subplot，所以只创建 figure
    fig4, ax4 = plt.subplots(figsize=(10, 6))
    
    # ========== 图1: 各机组运行状态 ==========
    ax1.set_title('Unit Commitment Status', fontsize=14, fontweight='bold')
    
    for idx, unit_id in enumerate(unit_ids):
        status_values = unit_commitment_plan[unit_id]['status']
        y_pos = idx
        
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
    
    # ========== 图2: 各机组出力（加权平均） ==========
    ax2.set_title('Unit Power Dispatch', fontsize=14, fontweight='bold')
    
    # 场景权重
    scenario_weights = {'p25': 0.25, 'p50': 0.5, 'p75': 0.25}
    colors = plt.cm.tab10(np.linspace(0, 1, len(unit_ids)))
    
    for idx, unit_id in enumerate(unit_ids):
        color = colors[idx]
        if unit_id in scenario_dispatch_plan and 'output_mw' in scenario_dispatch_plan[unit_id]:
            output_mw = scenario_dispatch_plan[unit_id]['output_mw']
            
            # 计算加权平均出力
            weighted_power = None
            for scenario in scenarios:
                if scenario in output_mw and scenario in scenario_weights:
                    power_list = np.array(output_mw[scenario][:len(time_index)])
                    weight = scenario_weights[scenario]
                    
                    if weighted_power is None:
                        weighted_power = weight * power_list
                    else:
                        weighted_power += weight * power_list
            
            # 绘制加权平均出力
            if weighted_power is not None:
                ax2.plot(time_index, weighted_power, 
                        label=f'{unit_id}', linewidth=2.5,
                        color=color, alpha=0.8, marker='o', markersize=3)
    
    ax2.set_ylabel('Power Output (MW)', fontsize=12)
    ax2.set_xlabel('Time of Day', fontsize=12)
    ax2.legend(loc='upper right', fontsize=9)
    ax2.grid(True, linestyle='--', alpha=0.3)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    ax2.xaxis.set_major_locator(mdates.HourLocator(interval=4))
    plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
    fig2.tight_layout()
    
    # ========== 图3: 各机组分段出力详情（加权平均） ==========
    num_units = len(unit_ids)
    
    # 场景权重
    scenario_weights = {'p25': 0.25, 'p50': 0.5, 'p75': 0.25}
    
    fig3.suptitle('Unit Segment Power Output Details', 
                  fontsize=16, fontweight='bold')
    
    # 确定分段数量（从第一个机组第一个场景获取）
    num_segments = 0
    if unit_ids:
        first_unit = unit_ids[0]
        if (first_unit in scenario_dispatch_plan and 
            'segment_output_mw' in scenario_dispatch_plan[first_unit]):
            # 尝试从任一场景获取分段数量
            for scenario in scenarios:
                if scenario in scenario_dispatch_plan[first_unit]['segment_output_mw']:
                    first_segment_data = scenario_dispatch_plan[first_unit]['segment_output_mw'][scenario]
                    if first_segment_data and len(first_segment_data) > 0:
                        num_segments = len(first_segment_data[0])
                        break
    
    # 为每个机组创建子图
    for idx, unit_id in enumerate(unit_ids):
        ax = fig3.add_subplot(num_units, 1, idx + 1)
        
        if (unit_id in scenario_dispatch_plan and 
            'segment_output_mw' in scenario_dispatch_plan[unit_id]):
            
            # 计算加权平均分段出力
            weighted_segment_array = None
            
            for scenario in scenarios:
                if (scenario in scenario_dispatch_plan[unit_id]['segment_output_mw'] and
                    scenario in scenario_weights):
                    segment_data = scenario_dispatch_plan[unit_id]['segment_output_mw'][scenario]
                    weight = scenario_weights[scenario]
                    
                    # 转换为数组
                    segment_array = np.array(segment_data)  # shape: (num_periods, num_segments)
                    
                    # 加权累加
                    if weighted_segment_array is None:
                        weighted_segment_array = weight * segment_array
                    else:
                        weighted_segment_array += weight * segment_array
            
            # 绘制加权平均分段出力
            if weighted_segment_array is not None and num_segments > 0:
                colors_seg = plt.cm.tab10(np.linspace(0, 1, num_segments))
                ax.stackplot(time_index, *weighted_segment_array.T, 
                            labels=[f'Segment {i+1}' for i in range(num_segments)],
                            alpha=0.7, colors=colors_seg)
                
                # 同时绘制加权平均总出力线（用于验证）
                weighted_total_power = None
                if unit_id in scenario_dispatch_plan and 'output_mw' in scenario_dispatch_plan[unit_id]:
                    output_mw = scenario_dispatch_plan[unit_id]['output_mw']
                    for scenario in scenarios:
                        if scenario in output_mw and scenario in scenario_weights:
                            power_list = np.array(output_mw[scenario][:len(time_index)])
                            weight = scenario_weights[scenario]
                            
                            if weighted_total_power is None:
                                weighted_total_power = weight * power_list
                            else:
                                weighted_total_power += weight * power_list
                
                if weighted_total_power is not None:
                    ax.plot(time_index, weighted_total_power, 'k--', linewidth=1.5, 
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
    
    # ========== 图4: 目标函数值、期望利润、风险价值、条件风险价值 ==========
    ax4.set_title('Financial and Risk Metrics', fontsize=14, fontweight='bold')
    
    # 准备数据
    metrics_labels = []
    metrics_values = []
    
    if 'objective_value' in financial_metrics:
        metrics_labels.append('Objective\nValue')
        metrics_values.append(financial_metrics['objective_value'])
    
    if 'expected_profit' in financial_metrics:
        metrics_labels.append('Expected\nProfit')
        metrics_values.append(financial_metrics['expected_profit'])
    
    if 'VaR' in financial_metrics:
        metrics_labels.append('VaR')
        metrics_values.append(financial_metrics['VaR'])
    
    if 'CVaR' in financial_metrics:
        metrics_labels.append('CVaR')
        metrics_values.append(financial_metrics['CVaR'])
    
    if metrics_labels:
        # 使用不同颜色
        bar_colors = ['tab:blue', 'tab:green', 'tab:orange', 'tab:red'][:len(metrics_labels)]
        bars = ax4.bar(metrics_labels, metrics_values, color=bar_colors, alpha=0.7)
        
        ax4.set_ylabel('Value (CNY)', fontsize=12)
        ax4.grid(True, linestyle='--', alpha=0.3, axis='y')
        
        # 在柱状图上标注数值
        for bar, val in zip(bars, metrics_values):
            height = bar.get_height()
            ax4.annotate(f'{val:,.0f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=10)
        
        # 格式化y轴，使用科学计数法或千位分隔符
        ax4.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e6:.1f}M' if x >= 1e6 else f'{x/1e3:.0f}K'))
    else:
        ax4.text(0.5, 0.5, 'No financial metrics data available', 
                ha='center', va='center', transform=ax4.transAxes, fontsize=12)
    
    fig4.tight_layout()
    
    return [fig1, fig2, fig3, fig4]


def plot_unit_segments_and_price_forecasts(boundary_conditions):
    """
    绘制机组分段成本和价格预测的详细图表
    上横轴：容量（用于分段成本曲线）
    下横轴：时间（96点，用于价格预测）
    纵轴：价格
    
    Args:
        boundary_conditions: 包含 unit_specifications 和 price_forecasts 的字典
    """
    unit_specifications = boundary_conditions.get('unit_specifications', {})
    price_forecasts = boundary_conditions.get('price_forecasts', {})
    num_time_periods = boundary_conditions.get('num_time_periods', 96)
    
    if not unit_specifications:
        print("警告: 没有找到机组参数数据")
        return None
    
    # 创建图形和主坐标轴（用于价格预测，下横轴）
    fig, ax1 = plt.subplots(figsize=(16, 8))
    
    unit_ids = list(unit_specifications.keys())
    
    # ========== 下横轴：绘制价格预测（时间序列）==========
    time_index = list(range(num_time_periods))  # 0到95，共96个时段
    
    # 按节点组织价格数据
    # g_c1和g_c2 -> Node4, g_g1 -> Node5
    node_price_data = {}
    
    # 映射：单元ID -> 节点ID
    unit_to_node = {}
    for unit_id in unit_ids:
        if unit_id in unit_specifications:
            node_id = unit_specifications[unit_id].get('node', '')
            unit_to_node[unit_id] = node_id
            if node_id and node_id not in node_price_data:
                node_price_data[node_id] = {}
    
    # 收集各节点的价格数据（使用第一个可用机组的数据，因为相同节点的价格相同）
    for unit_id in unit_ids:
        if unit_id in price_forecasts and unit_id in unit_to_node:
            node_id = unit_to_node[unit_id]
            if not node_price_data[node_id]:  # 如果节点数据为空，则填充
                unit_prices = price_forecasts[unit_id]
                node_price_data[node_id] = unit_prices
    
    # 为每个节点绘制概率预测价格范围（用浅色填充p25到p75的范围）
    node_colors = {'4': 'blue', '5': 'green'}  # Node4用蓝色，Node5用绿色
    
    for node_id, node_prices in node_price_data.items():
        color = node_colors.get(node_id, 'black')
        if 'p25' in node_prices and 'p75' in node_prices:
            p25 = node_prices['p25']
            p75 = node_prices['p75']
            if len(p25) == num_time_periods and len(p75) == num_time_periods:
                # 用浅色填充p25到p75的范围
                ax1.fill_between(time_index, p25, p75,
                                label=f'Node{node_id} Price Forecast Range (p25-p75)',
                                color=color, alpha=0.2)
        
        # 可选：画p50中位线（如果需要的话）
        if 'p50' in node_prices:
            p50 = node_prices['p50']
            if len(p50) == num_time_periods:
                ax1.plot(time_index, p50,
                        label=f'Node{node_id} Price Forecast (p50)',
                        color=color, linestyle='-', linewidth=1.5, alpha=0.6)
    
    ax1.set_xlabel('Time Period (96 periods)', fontsize=12)
    ax1.set_ylabel('Price (¥/MWh)', fontsize=12)
    ax1.grid(True, linestyle='--', alpha=0.3)
    ax1.set_xlim(0, num_time_periods-1)
    
    # ========== 上横轴：绘制分段成本曲线（容量）==========
    # 创建共享y轴的上横轴
    ax2 = ax1.twiny()
    
    # 为每个机组绘制分段成本曲线
    unit_colors = plt.cm.tab10(np.linspace(0, 1, len(unit_ids)))
    
    for idx, unit_id in enumerate(unit_ids):
        unit_info = unit_specifications[unit_id]
        cost_segments = unit_info.get('cost_segments', [])
        
        if not cost_segments:
            continue
        
        # 构建分段成本曲线（阶梯函数）
        # x: 累积容量, y: 边际成本
        x_points = []
        y_points = []
        
        cumulative_capacity = 0
        for seg in cost_segments:
            capacity_limit = seg.get('capacity_limit', 0)
            marginal_cost = seg.get('marginal_cost', 0)
            # 添加阶梯点
            x_points.append(cumulative_capacity)
            y_points.append(marginal_cost)
            cumulative_capacity += capacity_limit
            x_points.append(cumulative_capacity)
            y_points.append(marginal_cost)
        
        # 绘制分段成本曲线（阶梯函数）
        if x_points and y_points:
            ax2.step(x_points, y_points, where='post', 
                    label=f'{unit_id} Segment Cost', 
                    linewidth=2.5, color=unit_colors[idx], alpha=0.8)
            ax2.axhline(y=y_points[0], color=unit_colors[idx], linestyle='--', linewidth=2.5, alpha=0.5)
    
    # 获取容量x轴范围
    x_max_capacity = max([sum([seg.get('capacity_limit', 0) for seg in unit_specifications[u].get('cost_segments', [])]) 
                          for u in unit_ids]) if unit_ids else 1000
    
    ax2.set_xlabel('Cumulative Capacity (MW)', fontsize=12)
    ax2.set_xlim(0, x_max_capacity * 1.1)
    ax2.tick_params(axis='x', labeltop=True, labelbottom=False)
    
    # 设置标题和图例
    ax1.set_title('Unit Segment Cost Curves (Top X-axis: Capacity) and Price Forecasts (Bottom X-axis: Time)', 
                 fontsize=14, fontweight='bold', pad=20)
    
    # 合并图例
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=9, ncol=2)
    
    fig.tight_layout()
    
    return fig


if __name__ == "__main__":
    import os
    
    base_path = "/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/rule2"
    results_path = os.path.join(base_path, "results_type2.json")
    
    # 加载结果数据
    with open(results_path, "r", encoding='utf-8') as f:
        results = json.load(f)
    
    # 绘制图表
    figures = plot_type2(results)
    
    if figures:
        # 显示所有图形
        for fig in figures:
            plt.figure(fig.number)
            plt.show()
    else:
        print("绘图失败")
        figures = []
    
    # 定义 boundary_conditions（用于绘制分段成本和价格预测图）
    boundary_conditions = {
        "num_time_periods": 96,
        "time_step_duration": 0.25,
        "nodes": ["4", "5"],
        "time": ["0:00", "0:15", "0:30", "0:45", "1:00", "1:15", "1:30", "1:45", "2:00", "2:15", "2:30", "2:45", "3:00", "3:15", "3:30", "3:45", "4:00", "4:15", "4:30", "4:45", "5:00", "5:15", "5:30", "5:45", "6:00", "6:15", "6:30", "6:45", "7:00", "7:15", "7:30", "7:45", "8:00", "8:15", "8:30", "8:45", "9:00", "9:15", "9:30", "9:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30", "12:45", "13:00", "13:15", "13:30", "13:45", "14:00", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00", "16:15", "16:30", "16:45", "17:00", "17:15", "17:30", "17:45", "18:00", "18:15", "18:30", "18:45", "19:00", "19:15", "19:30", "19:45", "20:00", "20:15", "20:30", "20:45", "21:00", "21:15", "21:30", "21:45", "22:00", "22:15", "22:30", "22:45", "23:00", "23:15", "23:30", "23:45"],
        "unit_ids": ["g_c1", "g_c2", "g_g1"],
        "unit_specifications": {
            "g_c1": {
                "type": "coal",
                "capacity": 300,
                "node": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 150, "marginal_cost": 280},
                    {"segment_id": 1, "capacity_limit": 16.67, "marginal_cost": 300},
                    {"segment_id": 2, "capacity_limit": 16.67, "marginal_cost": 320},
                    {"segment_id": 3, "capacity_limit": 16.67, "marginal_cost": 340},
                    {"segment_id": 4, "capacity_limit": 16.67, "marginal_cost": 360},
                    {"segment_id": 5, "capacity_limit": 16.67, "marginal_cost": 380},
                    {"segment_id": 6, "capacity_limit": 16.67, "marginal_cost": 400},
                    {"segment_id": 7, "capacity_limit": 16.67, "marginal_cost": 420},
                    {"segment_id": 8, "capacity_limit": 16.67, "marginal_cost": 440},
                    {"segment_id": 9, "capacity_limit": 16.67, "marginal_cost": 460}
                ],
                "no_load_cost": 80,
                "startup_cost": 450000,
                "initial_conditions": {
                    "status": 1,
                    "on_duration": 1,
                    "off_duration": 0
                },
                "min_on_time": 1,
                "min_off_time": 1,
                "eco_min_output": 0,
                "max_output": 300,
                "ramp_up_rate": 70,
                "ramp_down_rate": 70
            },
            "g_c2": {
                "type": "coal",
                "capacity": 600,
                "node": "4",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 150, "marginal_cost": 230},
                    {"segment_id": 1, "capacity_limit": 33.33, "marginal_cost": 250},
                    {"segment_id": 2, "capacity_limit": 33.33, "marginal_cost": 270},
                    {"segment_id": 3, "capacity_limit": 33.33, "marginal_cost": 290},
                    {"segment_id": 4, "capacity_limit": 33.33, "marginal_cost": 310},
                    {"segment_id": 5, "capacity_limit": 33.33, "marginal_cost": 330},
                    {"segment_id": 6, "capacity_limit": 33.33, "marginal_cost": 350},
                    {"segment_id": 7, "capacity_limit": 33.33, "marginal_cost": 370},
                    {"segment_id": 8, "capacity_limit": 33.33, "marginal_cost": 390},
                    {"segment_id": 9, "capacity_limit": 33.33, "marginal_cost": 410}
                ],
                "no_load_cost": 100,
                "startup_cost": 600000,
                "initial_conditions": {
                    "status": 1,
                    "on_duration": 1,
                    "off_duration": 0
                },
                "min_on_time": 1,
                "min_off_time": 1,
                "eco_min_output": 0,
                "max_output": 600,
                "ramp_up_rate": 50,
                "ramp_down_rate": 50
            },
            "g_g1": {
                "type": "gas",
                "capacity": 100,
                "node": "5",
                "num_segments": 10,
                "cost_segments": [
                    {"segment_id": 0, "capacity_limit": 50, "marginal_cost": 550},
                    {"segment_id": 1, "capacity_limit": 5.56, "marginal_cost": 570},
                    {"segment_id": 2, "capacity_limit": 5.56, "marginal_cost": 590},
                    {"segment_id": 3, "capacity_limit": 5.56, "marginal_cost": 610},
                    {"segment_id": 4, "capacity_limit": 5.56, "marginal_cost": 630},
                    {"segment_id": 5, "capacity_limit": 5.56, "marginal_cost": 650},
                    {"segment_id": 6, "capacity_limit": 5.56, "marginal_cost": 670},
                    {"segment_id": 7, "capacity_limit": 5.56, "marginal_cost": 690},
                    {"segment_id": 8, "capacity_limit": 5.56, "marginal_cost": 710},
                    {"segment_id": 9, "capacity_limit": 5.56, "marginal_cost": 730}
                ],
                "no_load_cost": 50,
                "startup_cost": 50000,
                "initial_conditions": {
                    "status": 1,
                    "on_duration": 1,
                    "off_duration": 0,
                },
                "min_on_time": 1,
                "min_off_time": 1,
                "eco_min_output": 0,
                "max_output": 100,
                "ramp_up_rate": 100,
                "ramp_down_rate": 100
            }
        },
        "price_forecasts": {
            "g_c1": {
                "p25": [293.11, 285.14, 269.31, 241.72, 233.01, 224.89, 197.03, 204.38, 192.91, 186.08, 172.06, 171.28, 161.13, 151.03, 164.12, 158.46, 150.43, 158.12, 154.82, 154.59, 174.59, 190.64, 210.57, 226.70, 266.68, 309.93, 358.00, 406.39, 457.39, 529.16, 583.82, 641.34, 665.59, 707.85, 725.54, 722.59, 740.41, 741.75, 747.39, 743.55, 755.81, 746.36, 730.61, 660.62, 634.13, 573.10, 540.67, 548.20, 578.71, 627.08, 662.94, 655.87, 657.97, 648.54, 665.41, 647.89, 652.71, 666.72, 663.51, 649.66, 682.13, 670.56, 701.45, 713.29, 729.87, 721.03, 725.74, 683.88, 678.41, 679.55, 704.23, 700.15, 688.44, 692.15, 679.74, 684.87, 666.54, 646.56, 652.75, 626.05, 632.87, 615.27, 616.13, 601.56, 596.14, 571.27, 552.38, 532.41, 541.54, 499.07, 473.18, 444.23, 397.45, 362.72, 345.66, 308.90],
                "p50": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                "p75": [389.36, 385.99, 368.53, 339.24, 326.48, 320.55, 289.45, 305.87, 274.19, 277.13, 262.50, 256.58, 259.33, 249.27, 259.21, 254.33, 241.68, 253.46, 253.02, 260.95, 263.68, 282.16, 310.32, 314.97, 360.36, 387.25, 452.13, 495.48, 557.28, 618.97, 673.46, 733.03, 759.77, 811.47, 818.13, 825.59, 837.28, 824.30, 847.87, 841.68, 841.68, 838.12, 823.24, 759.94, 719.50, 675.13, 635.21, 631.64, 674.02, 709.72, 746.95, 742.73, 743.70, 735.99, 751.55, 743.77, 745.34, 749.31, 742.03, 742.80, 768.57, 767.57, 796.20, 798.56, 815.58, 814.50, 819.58, 772.69, 773.75, 779.90, 797.85, 796.71, 774.10, 780.67, 764.38, 765.13, 751.01, 741.31, 749.98, 709.20, 711.09, 707.63, 712.93, 692.08, 686.97, 654.21, 647.52, 634.10, 634.19, 594.20, 553.93, 534.82, 494.78, 459.37, 428.30, 402.46]
            },
            "g_c2": {
                "p25": [293.11, 285.14, 269.31, 241.72, 233.01, 224.89, 197.03, 204.38, 192.91, 186.08, 172.06, 171.28, 161.13, 151.03, 164.12, 158.46, 150.43, 158.12, 154.82, 154.59, 174.59, 190.64, 210.57, 226.70, 266.68, 309.93, 358.00, 406.39, 457.39, 529.16, 583.82, 641.34, 665.59, 707.85, 725.54, 722.59, 740.41, 741.75, 747.39, 743.55, 755.81, 746.36, 730.61, 660.62, 634.13, 573.10, 540.67, 548.20, 578.71, 627.08, 662.94, 655.87, 657.97, 648.54, 665.41, 647.89, 652.71, 666.72, 663.51, 649.66, 682.13, 670.56, 701.45, 713.29, 729.87, 721.03, 725.74, 683.88, 678.41, 679.55, 704.23, 700.15, 688.44, 692.15, 679.74, 684.87, 666.54, 646.56, 652.75, 626.05, 632.87, 615.27, 616.13, 601.56, 596.14, 571.27, 552.38, 532.41, 541.54, 499.07, 473.18, 444.23, 397.45, 362.72, 345.66, 308.90],
                "p50": [341.67, 334.31, 317.84, 291.56, 284.80, 267.87, 247.77, 252.19, 237.50, 228.44, 221.82, 214.90, 210.64, 203.58, 211.53, 204.64, 200.00, 205.77, 204.33, 208.26, 220.00, 238.48, 258.64, 272.28, 317.67, 349.56, 407.45, 453.79, 504.60, 575.29, 632.78, 688.35, 719.10, 757.80, 774.45, 771.91, 784.60, 788.62, 796.19, 789.00, 800.00, 794.43, 779.56, 709.57, 676.13, 622.75, 585.83, 590.26, 626.34, 668.04, 699.27, 699.04, 699.02, 691.31, 706.87, 693.09, 695.66, 706.63, 708.35, 696.12, 723.89, 716.89, 749.52, 753.88, 782.90, 766.82, 776.90, 730.01, 727.06, 729.21, 751.17, 744.02, 731.42, 734.99, 726.70, 728.45, 715.34, 691.64, 699.30, 670.83, 674.72, 663.26, 666.56, 648.71, 643.60, 620.84, 599.16, 583.74, 592.83, 550.53, 519.26, 489.15, 449.11, 409.68, 387.61, 356.77],
                "p75": [389.36, 385.99, 368.53, 339.24, 326.48, 320.55, 289.45, 305.87, 274.19, 277.13, 262.50, 256.58, 259.33, 249.27, 259.21, 254.33, 241.68, 253.46, 253.02, 260.95, 263.68, 282.16, 310.32, 314.97, 360.36, 387.25, 452.13, 495.48, 557.28, 618.97, 673.46, 733.03, 759.77, 811.47, 818.13, 825.59, 837.28, 824.30, 847.87, 841.68, 841.68, 838.12, 823.24, 759.94, 719.50, 675.13, 635.21, 631.64, 674.02, 709.72, 746.95, 742.73, 743.70, 735.99, 751.55, 743.77, 745.34, 749.31, 742.03, 742.80, 768.57, 767.57, 796.20, 798.56, 815.58, 814.50, 819.58, 772.69, 773.75, 779.90, 797.85, 796.71, 774.10, 780.67, 764.38, 765.13, 751.01, 741.31, 749.98, 709.20, 711.09, 707.63, 712.93, 692.08, 686.97, 654.21, 647.52, 634.10, 634.19, 594.20, 553.93, 534.82, 494.78, 459.37, 428.30, 402.46]
            },
            "g_g1": {
                "p25": [277.19, 265.32, 256.77, 221.19, 217.73, 205.77, 168.32, 185.43, 165.60, 148.79, 154.94, 142.27, 133.71, 130.77, 130.92, 124.21, 122.66, 129.61, 135.59, 134.97, 140.47, 164.04, 180.13, 194.71, 241.85, 262.65, 334.38, 372.42, 436.43, 503.60, 567.09, 608.14, 641.45, 691.05, 694.44, 693.61, 713.88, 708.38, 726.24, 715.15, 728.88, 725.05, 696.65, 644.34, 604.35, 551.53, 513.00, 519.95, 560.08, 601.61, 636.36, 622.15, 623.49, 608.46, 621.54, 622.51, 624.84, 640.09, 618.82, 652.02, 638.73, 669.50, 690.74, 706.16, 645.27, 661.96, 662.76, 668.42, 670.85, 670.65, 670.50, 654.09, 658.30, 646.27, 639.72, 647.97, 624.82, 631.32, 600.96, 600.89, 587.69, 590.82, 572.54, 573.55, 542.28, 521.85, 514.71, 486.93, 453.67, 419.24, 419.82, 375.98, 338.98, 322.73, 289.09, 284.29],
                "p50": [358.67, 347.80, 332.25, 305.67, 296.21, 284.25, 249.80, 261.91, 247.08, 235.27, 230.42, 219.75, 212.19, 209.25, 217.40, 208.69, 206.14, 211.09, 209.07, 213.45, 221.95, 242.52, 262.61, 280.19, 319.33, 350.13, 412.86, 454.90, 514.91, 583.08, 638.57, 693.62, 720.93, 765.53, 774.92, 774.09, 794.36, 789.86, 803.72, 792.63, 809.36, 803.53, 783.13, 715.82, 684.83, 631.01, 590.48, 597.43, 635.56, 677.09, 708.84, 705.63, 704.97, 692.94, 708.02, 699.99, 703.32, 716.57, 704.30, 733.50, 719.21, 758.98, 769.22, 784.64, 731.75, 736.44, 735.24, 752.90, 751.33, 740.13, 744.98, 734.57, 732.78, 719.75, 720.20, 721.45, 698.30, 702.80, 677.44, 682.37, 669.17, 673.30, 652.02, 652.03, 622.76, 602.33, 588.19, 558.41, 526.15, 494.72, 496.30, 452.46, 415.46, 396.21, 362.57, 366.77],
                "p75": [439.15, 426.28, 409.73, 393.15, 375.69, 363.73, 334.28, 339.39, 317.56, 307.75, 309.90, 294.23, 287.67, 284.71, 295.88, 287.17, 289.62, 285.57, 288.55, 289.93, 299.43, 326.00, 337.09, 352.67, 406.81, 425.61, 494.34, 532.38, 601.39, 653.56, 710.05, 771.10, 799.41, 850.01, 853.40, 852.57, 877.84, 868.34, 891.20, 870.11, 895.84, 884.01, 859.61, 797.30, 762.31, 706.49, 668.96, 668.91, 719.04, 758.57, 784.32, 782.11, 786.45, 780.42, 785.50, 780.47, 785.80, 792.05, 783.78, 808.98, 796.69, 840.46, 840.70, 867.12, 812.23, 819.92, 799.72, 832.38, 829.81, 821.61, 820.46, 809.05, 810.26, 797.23, 794.68, 805.93, 773.78, 790.28, 758.40, 757.33, 748.13, 754.26, 734.98, 723.99, 703.24, 673.81, 664.67, 637.89, 603.63, 575.20, 576.78, 530.94, 491.94, 472.69, 442.05, 448.25]
            }
        },
        "scenarios": ["p25", "p50", "p75"],
        "scenario_probabilities": {
            "p25": 0.25,
            "p50": 0.50,
            "p75": 0.25,
        },
        "risk_parameters": {
            "beta_confidence": 0.5,
            "lambda_risk": 0.75,
        },
        "long_term_contracts": {
            "g_c1": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_c2": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            },
            "g_g1": {
                "price": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "quantity": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            }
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
    
    # 绘制分段成本和价格预测图
    fig5 = plot_unit_segments_and_price_forecasts(boundary_conditions)
    if fig5:
        figures.append(fig5)
        plt.figure(fig5.number)
        plt.show()
