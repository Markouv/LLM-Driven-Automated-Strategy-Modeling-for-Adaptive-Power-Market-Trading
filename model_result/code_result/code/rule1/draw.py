import json
import matplotlib.pyplot as plt
import numpy as np

market_series_data = {
    "lt_clearing_price": [332.68, 333.38, 334.15, 334.99, 335.90, 336.86, 337.89, 338.97, 340.10, 341.27, 342.47, 343.71, 344.98, 346.27, 347.58, 348.90, 350.22, 351.54, 352.86, 354.16, 355.44, 356.70, 357.93, 359.13, 360.29, 361.40, 362.46, 363.46, 364.41, 365.30, 366.12, 366.86, 367.54, 368.13, 368.65, 369.09, 369.44, 369.71, 369.89, 369.99, 369.99, 369.91, 369.75, 369.49, 369.15, 368.73, 368.23, 367.64, 366.98, 366.24, 365.44, 364.56, 363.63, 362.63, 361.58, 360.47, 359.32, 358.13, 356.91, 355.65, 354.37, 353.07, 351.76, 350.44, 349.12, 347.80, 346.49, 345.20, 343.92, 342.68, 341.46, 340.29, 339.15, 338.07, 337.03, 336.05, 335.14, 334.29, 333.50, 332.79, 332.15, 331.60, 331.12, 330.72, 330.41, 330.19, 330.05, 330.00, 330.04, 330.16, 330.37, 330.67, 331.05, 331.51, 332.06, 332.68],
    "da_spot_price": [400.00, 399.78, 399.13, 398.04, 396.52, 394.58, 392.23, 389.47, 386.33, 382.80, 378.91, 374.68, 370.12, 365.26, 360.11, 354.69, 349.04, 343.18, 337.12, 330.90, 324.55, 318.09, 311.55, 304.96, 298.35, 291.74, 285.17, 278.67, 272.26, 265.97, 259.83, 253.87, 248.10, 242.57, 237.28, 232.27, 227.56, 223.16, 219.10, 215.39, 84.82, 83.64, 82.62, 81.76, 81.07, 80.55, 80.20, 80.02, 80.02, 80.20, 80.55, 81.07, 81.76, 82.62, 83.64, 84.82, 86.16, 87.64, 89.26, 91.02, 232.27, 237.28, 242.57, 248.10, 253.87, 259.83, 265.97, 272.26, 278.67, 285.17, 291.74, 298.35, 457.44, 467.32, 477.13, 486.82, 496.35, 505.68, 514.76, 523.56, 532.04, 540.16, 547.89, 555.19, 374.68, 378.91, 382.80, 386.33, 389.47, 392.23, 394.58, 396.52, 398.04, 399.13, 399.78, 400.00],
    "actual_consumption": [61.13, 62.30, 62.53, 60.22, 58.53, 65.88, 59.82, 64.05, 64.43, 68.00, 68.52, 71.07, 68.34, 76.53, 73.39, 75.03, 77.66, 83.07, 86.17, 90.43, 90.39, 97.45, 98.24, 102.58, 103.32, 105.41, 104.61, 108.39, 110.78, 116.76, 113.74, 118.01, 120.47, 122.02, 124.41, 130.03, 129.19, 130.65, 135.54, 136.82, 133.81, 139.83, 139.72, 136.68, 140.90, 139.74, 139.86, 139.48, 141.73, 137.50, 139.29, 140.35, 136.24, 137.39, 136.79, 134.28, 132.93, 130.07, 131.09, 128.27, 128.47, 126.48, 124.17, 120.80, 120.27, 115.28, 117.76, 114.13, 111.88, 115.49, 107.07, 108.22, 110.35, 113.29, 109.11, 113.88, 111.49, 109.74, 113.56, 110.38, 108.66, 107.20, 100.69, 94.95, 88.67, 83.65, 78.69, 71.65, 73.72, 72.14, 61.35, 63.05, 63.61, 59.11, 63.00, 59.00],
    "contract_base_quantity": [36.68, 37.38, 37.52, 36.13, 35.12, 39.53, 35.89, 38.43, 38.66, 40.80, 41.11, 42.64, 41.00, 45.92, 44.03, 45.02, 46.60, 49.84, 51.70, 54.26, 54.23, 58.47, 58.95, 61.55, 61.99, 63.24, 62.77, 65.04, 66.47, 70.06, 68.24, 70.81, 72.28, 73.21, 74.64, 78.02, 77.52, 78.39, 81.33, 82.09, 80.29, 83.90, 83.83, 82.01, 84.54, 83.84, 83.92, 83.69, 85.04, 82.50, 83.57, 84.21, 81.74, 82.44, 82.07, 80.57, 79.76, 78.04, 78.65, 76.96, 77.08, 75.89, 74.50, 72.48, 72.16, 69.17, 70.66, 68.48, 67.13, 69.29, 64.24, 64.93, 66.21, 67.97, 65.46, 68.33, 66.89, 65.84, 68.14, 66.23, 65.20, 64.32, 60.41, 56.97, 53.20, 50.19, 47.21, 42.99, 44.23, 43.28, 36.81, 37.83, 38.16, 35.47, 37.80, 35.40],
}

with open("../model_result/code_result/code/rule1/rule1_strategy_result.json", "r") as f:
    results = json.load(f)

# 提取 bidding_strategy_per_time 数据
bidding_strategy = results.get("bidding_strategy_per_time", [])
# 按照 time_index 排序
bidding_strategy.sort(key=lambda x: x.get("time_index", 0))

# 提取需要绘制的数据
time_indices = [item["time_index"] for item in bidding_strategy]
total_bid_quantity = [item["total_bid_quantity"] for item in bidding_strategy]
total_cleared_quantity = [item["total_cleared_quantity"] for item in bidding_strategy]

# 创建图表和左侧 y 轴
fig, ax1 = plt.subplots(figsize=(15, 8))

# 时间序列（假设是 96 个时段，索引从 0 到 95）
num_periods = len(market_series_data["lt_clearing_price"])
time_series = list(range(num_periods))

# 左侧 y 轴：绘制功率相关数据
ax1.set_xlabel('Time Period', fontsize=12)
ax1.set_ylabel('Power (MW)', fontsize=12, color='black')
ax1.plot(time_series, [market_series_data["actual_consumption"][i] * 1.08 for i in range(num_periods)], 
         label='Optimal Bid Quantity(LT Clearing Price < DA Spot Price)', color='blue', linewidth=2, marker='o', markersize=3)
ax1.plot(time_series, [market_series_data["actual_consumption"][i] * 0.4 for i in range(num_periods)], 
         label='Optimal Bid Quantity(LT Clearing Price > DA Spot Price)', color='yellow', linewidth=2, marker='o', markersize=3)
ax1.plot(time_indices, total_bid_quantity, 
         label='Total Bid Quantity', color='green', linewidth=2, marker='s', markersize=3, linestyle='--')
ax1.plot(time_indices, total_cleared_quantity, 
         label='Total Cleared Quantity', color='orange', linewidth=2, marker='^', markersize=3, linestyle=':')
ax1.tick_params(axis='y', labelcolor='black')
ax1.grid(True, linestyle='--', alpha=0.3)
ax1.legend(loc='upper left')

# 右侧 y 轴：绘制价格相关数据
ax2 = ax1.twinx()
ax2.set_ylabel('Price', fontsize=12, color='red')
ax2.plot(time_series, market_series_data["lt_clearing_price"], 
         label='LT Clearing Price', color='red', linewidth=2, marker='.', markersize=3)
ax2.plot(time_series, market_series_data["da_spot_price"], 
         label='DA Spot Price', color='purple', linewidth=2, marker='x', markersize=3, linestyle='--')
ax2.tick_params(axis='y', labelcolor='red')
ax2.legend(loc='upper right')

# 设置标题
plt.title('Market Prices and Power Consumption/Bidding Strategy', fontsize=14, fontweight='bold')

# 调整布局
fig.tight_layout()

# 显示图表
plt.show()

