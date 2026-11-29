"""
电力市场策略模型归因分析器
基于对偶分析的预测误差敏感性诊断
"""

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace


import numpy as np
import pandas as pd
import argparse
import io
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
from contextlib import redirect_stdout
import json
import re
import zipfile
import xml.etree.ElementTree as ET
Path = _workspace.WorkspacePath
import sys
import gurobipy as gp
import numpy as np
from gurobipy import GRB

try:
    from attribution.code.llm.uncertainty_analyze.tools import (
        compute_basic_metrics,
        analyze_error_distribution,
        analyze_temporal_patterns,
        analyze_conditional_accuracy,
        assess_usability,
        analyze_cross_correlations,
    )
except ModuleNotFoundError:
    sys.path.append(str(_workspace.CODE_ROOT))
    from attribution.code.llm.uncertainty_analyze.tools import (
        compute_basic_metrics,
        analyze_error_distribution,
        analyze_temporal_patterns,
        analyze_conditional_accuracy,
        assess_usability,
        analyze_cross_correlations,
    )
    
def solve_strategy(params):
    """
    山西零售商中长期申报策略优化模型。

    输入输出风格参考 PJM 版本：输入为一个参数字典，输出为一个结果字典。
    与上一版不同，这里保留原模型中的完整关键结构：
    1. 两段报价价格 P_bid[h, s]
    2. 二进制成交变量 x[h]
    3. 出清电量 Q_LT_clear[h] 与申报电量 Q_bid[h] 的分离

    说明：
    - 两个分段的申报电量相等，显式建模为 Q_bid_seg[h, s]。
    - 每个分段都有独立成交变量 x[h, s]，因此模型可以表达只出清一段的情况。
    - x[h, s] 由申报价和中长期出清价决定：买方申报价 >= 出清价时该段成交。
    - Q_bid[h] 表示总申报电量，Q_LT_clear[h] 表示总出清电量。
    - 用户已确认可直接使用真实值代替预测值，因此 main() 中直接读取真实数据。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )

    num_time_steps = int(params.get("num_time_steps", len(load_series)))
    num_days = float(params.get("num_days", 1.0))
    num_segments = int(params.get("num_segments", 2))

    bid_quantity_upper_bound = np.asarray(
        params.get("bid_quantity_upper_bound", 1.2 * load_series),
        dtype=float,
    )
    bid_price_upper_bound = np.asarray(
        params.get("bid_price_upper_bound", np.full(num_time_steps, 2000.0)),
        dtype=float,
    )
    bid_price_lower_bound = np.asarray(
        params.get("bid_price_lower_bound", np.zeros(num_time_steps)),
        dtype=float,
    )

    alpha_0 = float(params.get("alpha_0", 0.60))
    theta_minus = float(params.get("theta_minus", 0.30))
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_minus = float(params.get("gamma_minus", 0.20))
    gamma_plus = float(params.get("gamma_plus", 0.55))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")

    time_set = range(num_time_steps)
    segment_set = range(num_segments)
    delta = lt_price - da_price
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    q_above = alpha_0 * load_series
    price_big_m = (
        max(
            float(np.max(np.abs(bid_price_upper_bound))),
            float(np.max(np.abs(bid_price_lower_bound))),
            float(np.max(np.abs(lt_price))),
        )
        * 2.0
        + 1.0
    )
    price_epsilon = 1e-6

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # Q_bid_seg[h, s] 表示第 s 段申报电量；两段电量通过等式约束保持相等。
    q_bid_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_bid_seg")
    # Q_bid[h] 表示该小时总申报电量，用于缺额/超额考核。
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # 每个时段保留两个报价价格变量，用于体现完整分段报价结构。
    p_bid = model.addVars(time_set, segment_set, name="P_bid")
    # 每个分段有独立成交变量，因此可以出现“一段成交、一段不成交”。
    x = model.addVars(time_set, segment_set, vtype=GRB.BINARY, name="x")
    # 每段出清电量用于线性化 x[h, s] * Q_bid_seg[h, s]。
    q_clear_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_clear_seg")
    # 总出清电量与总申报电量分离建模，便于严格对应原始数学模型。
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # C1: 两段申报电量相等。
    model.addConstrs(
        (q_bid_seg[t, 0] == q_bid_seg[t, 1] for t in time_set),
        name="equal_bid_quantity_segments",
    )
    # C2: 总申报电量定义与上界。
    model.addConstrs(
        (q_bid_total[t] == gp.quicksum(q_bid_seg[t, s] for s in segment_set) for t in time_set),
        name="total_bid_quantity",
    )
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )
    # C3: 两段报价价格上下界。
    model.addConstrs(
        (
            p_bid[t, s] >= bid_price_lower_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="bid_price_lower_bound",
    )
    model.addConstrs(
        (
            p_bid[t, s] <= bid_price_upper_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="bid_price_upper_bound",
    )
    # C8: 原策略中采用报顶价的支配策略，因此这里显式固定为上限价。
    model.addConstrs(
        (p_bid[t, s] == bid_price_upper_bound[t] for t in time_set for s in segment_set),
        name="bid_at_price_cap",
    )

    # 价格成交一致性：
    # 对零售商买方报价，P_bid[t,s] >= P_LT[t] 时该段成交。
    # 这里用大 M 将价格比较和二进制变量 x[t,s] 绑定，使优化阶段的出清逻辑
    # 与 settlement.py 中用真实价格重算出清的逻辑保持一致。
    model.addConstrs(
        (
            p_bid[t, s] - lt_price[t] >= -price_big_m * (1 - x[t, s])
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_cleared",
    )
    model.addConstrs(
        (
            p_bid[t, s] - lt_price[t] <= price_big_m * x[t, s] - price_epsilon * (1 - x[t, s])
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_not_cleared",
    )

    # C4-C7: 分段出清量的大 M 线性化。
    # 对每个分段单独表达：
    # x[h,s]=1 -> Q_clear_seg[h,s] = Q_bid_seg[h,s]
    # x[h,s]=0 -> Q_clear_seg[h,s] = 0
    model.addConstrs(
        (q_clear_seg[t, s] <= q_bid_seg[t, s] for t in time_set for s in segment_set),
        name="segment_clear_le_bid",
    )
    model.addConstrs(
        (
            q_clear_seg[t, s] <= x[t, s] * bid_quantity_upper_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="segment_clear_le_binary_bound",
    )
    model.addConstrs(
        (
            q_clear_seg[t, s] >= q_bid_seg[t, s] - (1 - x[t, s]) * bid_quantity_upper_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="segment_clear_ge_bid_minus_big_m",
    )
    model.addConstrs(
        (q_lt_clear[t] == gp.quicksum(q_clear_seg[t, s] for s in segment_set) for t in time_set),
        name="total_clear_quantity",
    )

    # C9-C12: 四类考核松弛变量。
    model.addConstrs(
        (q_def[t] >= theta_minus * load_series[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * load_series[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * load_series[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * load_series[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # 原模型中套利成本和曲线偏差考核都基于“出清电量”而不是申报电量。
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_segment_val = np.array([[q_bid_seg[t, s].X for s in segment_set] for t in time_set])
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([[p_bid[t, s].X for s in segment_set] for t in time_set])
    x_val = np.array([[int(round(x[t, s].X)) for s in segment_set] for t in time_set])
    q_clear_segment_val = np.array([[q_clear_seg[t, s].X for s in segment_set] for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus * q_dev_pos_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_bid_segment": q_bid_segment_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "x": x_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "Delta_hat": delta[t],
                "Delta_hat_plus": delta_plus[t],
                "Delta_hat_minus": delta_minus[t],
                "segments": [
                    {
                        "segment_index": s + 1,
                        "bid_quantity": q_bid_segment_val[t, s],
                        "cleared_quantity": q_clear_segment_val[t, s],
                        "bid_price": p_bid_val[t, s],
                        "is_cleared": x_val[t, s],
                    }
                    for s in segment_set
                ],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "_model": model,
        "Q_bid": q_bid_val,
        "Q_bid_segment": q_bid_segment_val,
        "P_bid": p_bid_val,
        "x": x_val,
        "Q_clear_segment": q_clear_segment_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "Delta_hat": delta,
        "Delta_hat_plus": delta_plus,
        "Delta_hat_minus": delta_minus,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
        },
    }
    return results

# 第一部分：数据结构定义

@dataclass
class SolveState:
    """优化求解状态（提取Gurobi模型的关键信息）"""
    
    # 决策变量值
    decision_vars: Dict[str, np.ndarray]
    # 目标函数值
    objective_value: float
    
    # 约束对偶乘子（影子价格）
    constraint_duals: Dict[str, np.ndarray]
    
    # 约束松弛量
    constraint_slacks: Dict[str, np.ndarray]
    
    # 约束紧绷状态（布尔数组）
    constraint_binding: Dict[str, np.ndarray]
    
    # 求解状态
    status: str
    
    # 输入数据（用于追溯）
    boundary_conditions: Dict

@dataclass
class ConstraintSensitivity:
    """单个约束的敏感性分析结果"""
    
    constraint_name: str
    
    # 对偶乘子变化
    dual_max_change: float
    dual_mean_change: float
    dual_change_series: np.ndarray
    
    # 活跃集变化
    binding_change: int  # 紧绷时段数变化
    newly_active_periods: List[int]  # 预测场景额外紧绷的时段
    newly_inactive_periods: List[int]  # 真实场景才紧绷的时段
    
    # 松弛量变化
    slack_max_change_ratio: float
    slack_mean_change_ratio: float
    
    # 敏感性评分（0-1，越大越敏感）
    sensitivity_score: float
    
    # 诊断和建议
    diagnosis: str
    recommendation: str
    priority: str  # 'HIGH', 'MEDIUM', 'LOW'

@dataclass
class AttributionResult:
    """完整的归因分析结果"""
    
    # 输入误差
    forecast_errors: Dict[str, Dict]
    forecast_bias_analysis: Dict[str, Any]
    
    # 求解状态对比
    state_predicted: SolveState
    state_actual: SolveState
    
    # 约束敏感性排名
    constraint_sensitivities: List[ConstraintSensitivity]
    
    # 决策变化归因
    decision_attribution: Dict
    
    # 目标函数分解
    objective_breakdown: Dict
    
    # 改进建议
    improvement_suggestions: List[Dict]
    
    # 汇总指标
    summary: Dict
  
  
# 第二部分：状态提取器
  
class GurobiStateExtractor:
    """从Gurobi模型中提取求解状态（支持MIP）"""
    
    @staticmethod
    def extract_state(model: Any,
                      boundary_conditions: Dict) -> SolveState:
        """
        提取求解状态
        对MIP模型自动执行Fix-and-Solve获取对偶乘子
        """
        
        if isinstance(model, dict):
            model = model.get("_model")
            if model is None:
                raise ValueError("结果字典缺少 `_model` 字段，无法提取 Gurobi 求解状态")

        if model.Status != GRB.OPTIMAL:
            raise ValueError(f"模型未求得最优解，状态码: {model.Status}")
        
        # 判断是否为MIP
        is_mip = model.IsMIP
        
        if is_mip:
            # MIP模型：固定整数变量后重新求解LP获取对偶乘子
            lp_model = GurobiStateExtractor._build_fixed_lp(model)
        else:
            lp_model = model
        
        # 提取决策变量
        decision_vars = GurobiStateExtractor._extract_decision_vars(model)
        
        # 从LP中提取对偶信息
        constraint_duals, constraint_slacks, constraint_binding = \
            GurobiStateExtractor._extract_dual_info(lp_model)
        
        # 清理临时LP模型
        if is_mip:
            lp_model.dispose()
        
        return SolveState(
            decision_vars=decision_vars,
            objective_value=model.ObjVal,
            constraint_duals=constraint_duals,
            constraint_slacks=constraint_slacks,
            constraint_binding=constraint_binding,
            status='optimal',
            boundary_conditions=boundary_conditions
        )
    
    @staticmethod
    def _build_fixed_lp(mip_model: gp.Model) -> gp.Model:
        """
        构建固定整数变量后的LP模型
        
        Step 1: 复制MIP模型
        Step 2: 将所有整数/二进制变量固定为MIP最优值
        Step 3: 将变量类型改为连续型
        Step 4: 求解LP
        """
        
        # 复制模型（不影响原始MIP模型）
        lp_model = mip_model.copy()
        lp_model.setParam('OutputFlag', 0)  # 静默求解
        
        # 遍历所有变量
        for var in lp_model.getVars():
            original_var = mip_model.getVarByName(var.VarName)
            
            if var.VType in (GRB.BINARY, GRB.INTEGER):
                # 获取MIP最优值
                mip_value = original_var.X
                
                # 固定变量：将上下界都设为MIP最优值
                var.LB = mip_value
                var.UB = mip_value
                
                # 将变量类型改为连续型（使LP可以提取对偶）
                var.VType = GRB.CONTINUOUS
        
        # 更新模型
        lp_model.update()
        
        # 求解固定后的LP
        lp_model.optimize()
        
        if lp_model.Status != GRB.OPTIMAL:
            raise ValueError(
                f"Fix-and-Solve LP 求解失败，状态码: {lp_model.Status}。"
                f"可能原因：MIP 最优解在 LP 固定后变为不可行（数值精度问题）。"
            )
        
        return lp_model
    
    @staticmethod
    def _extract_decision_vars(model: gp.Model) -> Dict[str, np.ndarray]:
        """从MIP模型中提取决策变量值"""
        
        decision_vars = {}
        
        for var in model.getVars():
            var_name = var.VarName
            # 解析变量名：dispatch[0] → base_name='dispatch', index=0
            if '[' in var_name:
                base_name = var_name.split('[')[0]
            else:
                base_name = var_name
            
            if base_name not in decision_vars:
                decision_vars[base_name] = []
            decision_vars[base_name].append(var.X)
        
        # 转为numpy数组
        for key in decision_vars:
            decision_vars[key] = np.array(decision_vars[key])
        
        return decision_vars
    
    @staticmethod
    def _extract_dual_info(lp_model: gp.Model) -> Tuple[Dict, Dict, Dict]:
        """从LP模型中提取对偶乘子、松弛量、紧绷状态"""
        
        constraint_duals = {}
        constraint_slacks = {}
        constraint_binding = {}
        
        for constr in lp_model.getConstrs():
            constr_name = constr.ConstrName
            
            # 解析约束名：energy_balance[0] → base_name='energy_balance'
            if '[' in constr_name:
                base_name = constr_name.split('[')[0]
            else:
                base_name = constr_name
            
            if base_name not in constraint_duals:
                constraint_duals[base_name] = []
                constraint_slacks[base_name] = []
                constraint_binding[base_name] = []
            
            # 对偶乘子：带有PWL/SOS等结构时，部分约束可能无法提供Pi
            try:
                dual_value = constr.Pi
            except AttributeError:
                dual_value = np.nan
            constraint_duals[base_name].append(dual_value)
            
            # 松弛量
            try:
                slack_value = constr.Slack
            except AttributeError:
                slack_value = np.nan
            constraint_slacks[base_name].append(slack_value)
            
            # 是否紧绷
            constraint_binding[base_name].append(
                (not np.isnan(slack_value)) and abs(slack_value) < 1e-4
            )
        
        # 转为numpy数组
        for key in constraint_duals:
            constraint_duals[key] = np.array(constraint_duals[key])
            constraint_slacks[key] = np.array(constraint_slacks[key])
            constraint_binding[key] = np.array(constraint_binding[key])
        
        return constraint_duals, constraint_slacks, constraint_binding
        
        
# 第三部分：约束敏感性分析器
        
class ConstraintSensitivityAnalyzer:
    """约束敏感性分析器"""
    
    def __init__(self, tight_threshold: float = 1e-4):
        self.tight_threshold = tight_threshold

    @staticmethod
    def _aligned_arrays(*arrays: np.ndarray) -> List[np.ndarray]:
        """Trim arrays to a shared length so downstream diffs stay well-defined."""
        min_len = min((len(arr) for arr in arrays), default=0)
        return [np.asarray(arr[:min_len]) for arr in arrays]

    def analyze_constraint(self,
                          constraint_name: str,
                          state_pred: SolveState,
                          state_true: SolveState) -> ConstraintSensitivity:
        """
        分析单个约束的敏感性
        
        Args:
            constraint_name: 约束名称
            state_pred: 预测值输入的求解状态
            state_true: 真实值输入的求解状态
        
        Returns:
            ConstraintSensitivity: 该约束的敏感性分析结果
        """
        
        # 提取对偶乘子
        dual_pred = state_pred.constraint_duals.get(constraint_name, np.array([]))
        dual_true = state_true.constraint_duals.get(constraint_name, np.array([]))
        
        if len(dual_pred) == 0 or len(dual_true) == 0:
            return self._empty_sensitivity(constraint_name)

        dual_pred, dual_true = self._aligned_arrays(dual_pred, dual_true)
        if len(dual_pred) == 0:
            return self._empty_sensitivity(constraint_name)
        
        # 对偶变化
        finite_dual_mask = np.isfinite(dual_pred) & np.isfinite(dual_true)
        if np.any(finite_dual_mask):
            dual_change = dual_true[finite_dual_mask] - dual_pred[finite_dual_mask]
            dual_abs_change = np.abs(dual_change)
            dual_max_change = float(np.max(dual_abs_change))
            dual_mean_change = float(np.mean(dual_abs_change))
        else:
            dual_change = np.array([], dtype=float)
            dual_max_change = 0.0
            dual_mean_change = 0.0
        
        # 活跃集分析
        binding_pred = state_pred.constraint_binding.get(constraint_name, np.array([], dtype=bool))
        binding_true = state_true.constraint_binding.get(constraint_name, np.array([], dtype=bool))
        binding_pred, binding_true = self._aligned_arrays(binding_pred, binding_true)
        
        binding_count_pred = np.sum(binding_pred)
        binding_count_true = np.sum(binding_true)
        binding_change = int(binding_count_pred - binding_count_true)
        
        # 找出活跃集变化的时段
        newly_active = np.where(binding_pred & ~binding_true)[0].tolist()
        newly_inactive = np.where(~binding_pred & binding_true)[0].tolist()
        
        # 松弛量变化
        slack_pred = state_pred.constraint_slacks.get(constraint_name, np.array([]))
        slack_true = state_true.constraint_slacks.get(constraint_name, np.array([]))
        slack_pred, slack_true = self._aligned_arrays(slack_pred, slack_true)
        finite_slack_mask = np.isfinite(slack_pred) & np.isfinite(slack_true)
        if np.any(finite_slack_mask):
            slack_change_ratio = (
                (slack_true[finite_slack_mask] - slack_pred[finite_slack_mask]) /
                (np.abs(slack_pred[finite_slack_mask]) + 1e-6)
            )
            slack_abs_change = np.abs(slack_change_ratio)
            slack_max_change_ratio = float(np.max(slack_abs_change))
            slack_mean_change_ratio = float(np.mean(slack_abs_change))
        else:
            slack_change_ratio = np.array([], dtype=float)
            slack_max_change_ratio = 0.0
            slack_mean_change_ratio = 0.0
        
        # 计算敏感性评分（综合指标）
        sensitivity_score = self._compute_sensitivity_score(
            dual_max_change, dual_mean_change,
            binding_change, slack_max_change_ratio
        )
        
        # 生成诊断和建议
        diagnosis, recommendation, priority = self._generate_diagnosis(
            constraint_name, sensitivity_score, dual_max_change,
            binding_change, newly_active, newly_inactive
        )
        if not np.any(finite_dual_mask):
            dual_note = "LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算"
            diagnosis = f"{diagnosis}；{dual_note}" if diagnosis else dual_note
        
        return ConstraintSensitivity(
            constraint_name=constraint_name,
            dual_max_change=dual_max_change,
            dual_mean_change=dual_mean_change,
            dual_change_series=dual_change,
            binding_change=binding_change,
            newly_active_periods=newly_active,
            newly_inactive_periods=newly_inactive,
            slack_max_change_ratio=slack_max_change_ratio,
            slack_mean_change_ratio=slack_mean_change_ratio,
            sensitivity_score=sensitivity_score,
            diagnosis=diagnosis,
            recommendation=recommendation,
            priority=priority
        )
    
    def _compute_sensitivity_score(self,dual_max: float,
                                   dual_mean: float,
                                   binding_change: int,
                                   slack_change: float) -> float:
        """计算综合敏感性评分（0-1）"""

        dual_max = float(np.nan_to_num(dual_max, nan=0.0, posinf=1e9, neginf=0.0))
        slack_change = float(np.nan_to_num(slack_change, nan=0.0, posinf=1.0, neginf=0.0))

        # 归一化各指标
        dual_score = min(max(dual_max, 0.0) / 100.0, 1.0) * 0.4
        binding_score = min(abs(binding_change) / 5.0, 1.0) * 0.3
        slack_score = min(max(slack_change, 0.0), 1.0) * 0.3

        return float(min(max(dual_score + binding_score + slack_score, 0.0), 1.0))
    
    def _generate_diagnosis(self,
                           constraint_name: str,
                           score: float,
                           dual_change: float,
                           binding_change: int,
                           newly_active: List[int],
                           newly_inactive: List[int]) -> Tuple[str, str, str]:
        """生成诊断与建议文本。"""
        
        diagnosis_parts = []
        recommendations = []
        
        # 对偶变化诊断
        if dual_change > 50:
            diagnosis_parts.append(
                f"对偶乘子最大变化为 {dual_change:.1f}，预测误差显著改变了该约束的边际价值"
            )
        
        # 活跃集变化诊断
        if binding_change > 0:
            diagnosis_parts.append(
                f"预测场景比真实场景多 {binding_change} 个时段处于紧约束状态"
            )
            if newly_active:
                diagnosis_parts.append(f"新增紧约束时段: {newly_active}")
            recommendations.append("约束可能过紧，建议适度放宽")
        elif binding_change < 0:
            diagnosis_parts.append(
                f"真实场景比预测场景多 {abs(binding_change)} 个时段处于紧约束状态"
            )
            recommendations.append("预测误差掩盖了该约束的必要性，建议增加安全裕量")
        
        # 优先级判断
        if score > 0.7:
            priority = 'HIGH'
            recommendations.append("高优先级改进项")
        elif score > 0.4:
            priority = 'MEDIUM'
        else:
            priority = 'LOW'
        
        diagnosis = '；'.join(diagnosis_parts) if diagnosis_parts else "敏感性较低"
        recommendation = '；'.join(recommendations) if recommendations else "当前阶段暂无建议"
        
        return diagnosis, recommendation, priority
    
    def _empty_sensitivity(self, constraint_name: str) -> ConstraintSensitivity:
        """Return an empty sensitivity result."""
        return ConstraintSensitivity(
            constraint_name=constraint_name,
            dual_max_change=0.0,
            dual_mean_change=0.0,
            dual_change_series=np.array([]),
            binding_change=0,
            newly_active_periods=[],
            newly_inactive_periods=[],
            slack_max_change_ratio=0.0,
            slack_mean_change_ratio=0.0,
            sensitivity_score=0.0,
            diagnosis="未找到该约束或无可用数据",
            recommendation="无",
            priority='LOW'
        )
       
       
# 第四部分：策略模型归因分析器

class StrategyModelAttributor:
    """策略模型归因分析器（主类）"""
    
    def __init__(self, solve_function):
        """
        Args:
            solve_function: 策略求解函数，签名为 solve_generator_bidding_strategy(boundary_conditions)
                返回已求解的Gurobi模型
        """
        self.solve_function = solve_function
        self.extractor = GurobiStateExtractor()
        self.sensitivity_analyzer = ConstraintSensitivityAnalyzer()

    @staticmethod
    def _is_numeric_scalar(x: Any) -> bool:
        return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool)

    def _flatten_numeric_leaves(self, obj: Any, prefix: str = "") -> Dict[str, np.ndarray]:
        out: Dict[str, np.ndarray] = {}

        if isinstance(obj, dict):
            for k, v in obj.items():
                next_prefix = f"{prefix}.{k}" if prefix else str(k)
                out.update(self._flatten_numeric_leaves(v, next_prefix))
            return out

        if self._is_numeric_scalar(obj):
            out[prefix] = np.array([float(obj)], dtype=float)
            return out

        if isinstance(obj, (list, tuple, np.ndarray)):
            arr = np.array(obj)
            if arr.dtype != object:
                try:
                    arr = arr.astype(float)
                    out[prefix] = arr.reshape(-1)
                    if arr.ndim == 2 and arr.shape[1] > 1:
                        for col_idx in range(arr.shape[1]):
                            out[f"{prefix}[:,{col_idx}]"] = arr[:, col_idx].reshape(-1)
                    return out
                except Exception:
                    pass

            for i, v in enumerate(obj):
                next_prefix = f"{prefix}[{i}]"
                out.update(self._flatten_numeric_leaves(v, next_prefix))
            return out

        return out

    def _collect_comparable_numeric_series(self,
                                           pred_cond: Dict,
                                           true_cond: Dict) -> Dict[str, Dict[str, np.ndarray]]:
        pred_flat = self._flatten_numeric_leaves(pred_cond)
        true_flat = self._flatten_numeric_leaves(true_cond)

        comparable: Dict[str, Dict[str, np.ndarray]] = {}
        for key in sorted(set(pred_flat.keys()) & set(true_flat.keys())):
            pred_val = np.asarray(pred_flat[key], dtype=float).reshape(-1)
            true_val = np.asarray(true_flat[key], dtype=float).reshape(-1)

            if pred_val.shape != true_val.shape or pred_val.size == 0:
                continue
            if np.allclose(pred_val, true_val, equal_nan=True):
                continue

            finite_mask = np.isfinite(pred_val) & np.isfinite(true_val)
            if not finite_mask.any():
                continue

            comparable[key] = {
                "predicted": pred_val[finite_mask],
                "actual": true_val[finite_mask],
            }

        return comparable

    @staticmethod
    def _infer_feature_role(feature_name: str) -> str:
        if feature_name.startswith("P_E_hat") or feature_name.startswith("P_AS_hat"):
            return "目标函数系数"
        if "unit_params" in feature_name:
            return "约束阈值基准"
        return "决策参考信号"

    @staticmethod
    def _priority_label(priority: str) -> str:
        return {"HIGH": "高", "MEDIUM": "中", "LOW": "低"}.get(priority, priority)

    @classmethod
    def _translate_usability(cls, usability: Dict[str, Any]) -> Dict[str, Any]:
        grade = usability.get("grade", "未知")
        return {
            "grade": grade,
            "grade_identifier": grade,
            "rationale": usability.get("rationale", ""),
            "failed_criteria": usability.get("failed_criteria", []),
            "recommended_action": usability.get("recommended_action", ""),
            "model_role": usability.get("model_role", ""),
        }

    def _compute_forecast_bias_analysis(self,
                                        pred_cond: Dict,
                                        true_cond: Dict) -> Dict[str, Any]:
        comparable = self._collect_comparable_numeric_series(pred_cond, true_cond)
        return self._compute_forecast_bias_analysis_from_comparable(comparable)

    def _compute_forecast_bias_analysis_from_comparable(self,
                                                        comparable: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, Any]:
        per_feature: Dict[str, Dict[str, Any]] = {}
        cross_feature_inputs: List[Dict[str, Any]] = []

        for feature_name, series in comparable.items():
            pred = np.asarray(series["predicted"], dtype=float).reshape(-1)
            actual = np.asarray(series["actual"], dtype=float).reshape(-1)

            if pred.size < 2:
                continue

            basic = compute_basic_metrics(feature_name, pred.tolist(), actual.tolist())
            distribution = analyze_error_distribution(feature_name, pred.tolist(), actual.tolist())
            temporal = analyze_temporal_patterns(feature_name, pred.tolist(), actual.tolist(), timestamps=None)
            conditional = analyze_conditional_accuracy(feature_name, pred.tolist(), actual.tolist())
            usability_raw = assess_usability(
                feature_name,
                self._infer_feature_role(feature_name),
                basic,
                distribution,
                conditional,
            )
            usability_raw["model_role"] = self._infer_feature_role(feature_name)
            usability = self._translate_usability(usability_raw)

            per_feature[feature_name] = {
                "basic_metrics": basic,
                "error_distribution": distribution,
                "temporal_patterns": temporal,
                "conditional_accuracy": conditional,
                "usability": usability,
            }
            cross_feature_inputs.append({
                "feature_name": feature_name,
                "prediected": pred.tolist(),
                "actual": actual.tolist(),
            })

        cross_feature = {}
        if len(cross_feature_inputs) >= 2:
            try:
                cross_feature = analyze_cross_correlations(cross_feature_inputs)
            except Exception as e:
                cross_feature = {"error": f"跨特征相关性分析失败: {e}"}

        ranked = sorted(
            per_feature.items(),
            key=lambda item: item[1]["basic_metrics"]["RMSE"],
            reverse=True,
        )
        non_normal = [
            name for name, payload in per_feature.items()
            if not payload["error_distribution"]["normality_test"]["is_normal"]
        ]
        heavy_tail = [
            name for name, payload in per_feature.items()
            if payload["error_distribution"]["heavy_tail_detected"]
        ]
        unreliable = [
            name for name, payload in per_feature.items()
            if payload["usability"]["grade"] in ("不可靠", "失效")
        ]

        return {
            "per_feature": per_feature,
            "cross_feature_correlation": cross_feature,
            "summary": {
                "n_features_analyzed": len(per_feature),
                "worst_feature_by_rmse": ranked[0][0] if ranked else None,
                "worst_feature_rmse": ranked[0][1]["basic_metrics"]["RMSE"] if ranked else 0.0,
                "non_normal_features": non_normal,
                "heavy_tail_features": heavy_tail,
                "unreliable_features": unreliable,
            },
        }
    
    def attribute(self,
                  predicted_conditions: Dict,
                  actual_conditions: Dict) -> AttributionResult:
        """
        Run attribution analysis.
        
        Args:
            predicted_conditions: Predicted boundary conditions
            actual_conditions: Actual boundary conditions
        
        Returns:
            AttributionResult: Full attribution analysis result
        """
        
        print("=" * 60)
        print("开始归因分析...")
        print("=" * 60)
        
        # Step 1: solve both scenarios
        print("\n[1/5] 求解预测场景与真实场景...")
        model_pred = self.solve_function(predicted_conditions)
        model_true = self.solve_function(actual_conditions)
        
        state_pred = self.extractor.extract_state(model_pred, predicted_conditions)
        state_true = self.extractor.extract_state(model_true, actual_conditions)
        
        print(f"  预测场景目标值: {state_pred.objective_value:.2f}")
        print(f"  真实场景目标值: {state_true.objective_value:.2f}")
        print(f"  目标值差异: {state_true.objective_value - state_pred.objective_value:.2f}")
        
        # Step 2: compute forecast errors
        print("\n[2/5] 计算预测误差...")
        forecast_errors = self._compute_forecast_errors(
            predicted_conditions, actual_conditions
        )
        forecast_bias_analysis = self._compute_forecast_bias_analysis(
            predicted_conditions, actual_conditions
        )

        # Step 3: constraint sensitivity analysis
        print("\n[3/5] 分析约束敏感性...")
        constraint_sensitivities = self._analyze_all_constraints(
            state_pred, state_true
        )

        # Step 4: attribute decision changes
        print("\n[4/5] 归因决策变化...")
        decision_attribution = self._attribute_decision_changes(
            state_pred, state_true, constraint_sensitivities
        )

        # Step 5: generate improvement suggestions
        print("\n[5/5] 生成改进建议...")
        improvement_suggestions = self._generate_improvements(
            constraint_sensitivities, forecast_errors
        )

        objective_breakdown = self._breakdown_objective(state_pred, state_true)

        summary = self._create_summary(
            state_pred, state_true, constraint_sensitivities, forecast_errors
        )
        
        print("\n归因分析完成。")
        return AttributionResult(
            forecast_errors=forecast_errors,
            forecast_bias_analysis=forecast_bias_analysis,
            state_predicted=state_pred,
            state_actual=state_true,
            constraint_sensitivities=constraint_sensitivities,
            decision_attribution=decision_attribution,
            objective_breakdown=objective_breakdown,
            improvement_suggestions=improvement_suggestions,
            summary=summary
        )
        
    def _compute_forecast_errors(self,
                                 pred_cond: Dict,
                                 true_cond: Dict) -> Dict[str, Dict]:
        """
        Compute forecast error statistics.
        
        Args:
            pred_cond: Predicted boundary conditions
            true_cond: Actual boundary conditions
        
        Returns:
            Dict: Forecast error statistics for each variable
        """
        comparable = self._collect_comparable_numeric_series(pred_cond, true_cond)
        errors = self._compute_forecast_errors_from_comparable(comparable)
        if not comparable:
            print("  警告：未找到可比较的数值字段")
            return errors

        for key, err in errors.items():
            print(
                f"  {key}: MAE={err['mae']:.2f}, "
                f"bias={err['bias']:+.2f}, "
                f"MAPE={err['mape']:.1f}%"
            )

        return errors

    def _compute_forecast_errors_from_comparable(self,
                                                 comparable: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, Dict]:
        errors = {}
        if not comparable:
            return errors

        for key, series in comparable.items():
            pred_val = np.asarray(series["predicted"], dtype=float).reshape(-1)
            true_val = np.asarray(series["actual"], dtype=float).reshape(-1)

            # 计算误差
            error = pred_val - true_val
            abs_error = np.abs(error)
            rel_error = error / (np.abs(true_val) + 1e-6)

            errors[key] = {
                'mae': float(np.mean(abs_error)),
                'rmse': float(np.sqrt(np.mean(error ** 2))),
                'mape': float(np.mean(np.abs(rel_error)) * 100),
                'bias': float(np.mean(error)),
                'max_error': float(np.max(abs_error)),
                'std': float(np.std(error)),
                'error_series': np.atleast_1d(error).tolist(),
            }

        return errors
    
    def _analyze_all_constraints(self,
                                 state_pred: SolveState,
                                 state_true: SolveState) -> List[ConstraintSensitivity]:
        """
        Analyze sensitivity for all constraints.
        
        Args:
            state_pred: Solve state under predicted inputs
            state_true: Solve state under actual inputs
        
        Returns:
            List[ConstraintSensitivity]: Constraints sorted by sensitivity score
        """
        
        # 获取所有约束名称（两个状态的并集）
        all_constraints = set(state_pred.constraint_duals.keys()) | \
                         set(state_true.constraint_duals.keys())
        
        sensitivities = []
        
        for constraint_name in sorted(all_constraints):
            # 调用约束敏感性分析器
            sensitivity = self.sensitivity_analyzer.analyze_constraint(
                constraint_name, state_pred, state_true
            )
            sensitivities.append(sensitivity)
            
            # 打印高敏感性约束
            if sensitivity.sensitivity_score > 0.3:
                print(f"  {constraint_name}: "
                      f"敏感性={sensitivity.sensitivity_score:.3f}, "
                      f"优先级={self._priority_label(sensitivity.priority)}, "
                      f"对偶变化={sensitivity.dual_max_change:.2f}")
        
        # 按敏感性评分降序排序
        sensitivities.sort(key=lambda x: x.sensitivity_score, reverse=True)
        
        return sensitivities
        
    def _attribute_decision_changes(self,
                                    state_pred: SolveState,
                                    state_true: SolveState,
                                    sensitivities: List[ConstraintSensitivity]) -> Dict:
        """
        决策变化归因
        
        核心思路：
          决策变量的变化 = Σ 各约束对偶乘子变化 × 约束对决策的影响系数
          通过对比预测/真实场景的对偶乘子，找出主导决策变化的约束
        """
        attribution = {}
        
        for var_name, val_pred in state_pred.decision_vars.items():
            if var_name not in state_true.decision_vars:
                continue
            
            val_true = state_true.decision_vars[var_name]
            decision_change = val_true - val_pred
            
            # 计算每个约束对该决策变化的解释程度
            # 方法：对偶乘子变化越大，对决策变化的解释力越强
            constraint_contributions = {}
            total_dual_change = 0.0
            
            for s in sensitivities:
                if len(s.dual_change_series) == 0:
                    continue
                
                # 对偶变化与决策变化的内积（方向一致性）
                if len(s.dual_change_series) == len(decision_change):
                    contribution = float(np.dot(
                        np.abs(s.dual_change_series),
                        np.abs(decision_change)
                    ))
                else:
                    # 时序长度不匹配时（如爬坡约束比容量约束少一个时段）
                    # 取较短的长度做对齐
                    min_len = min(len(s.dual_change_series), len(decision_change))
                    contribution = float(np.dot(
                        np.abs(s.dual_change_series[:min_len]),
                        np.abs(decision_change[:min_len])
                    ))
                
                constraint_contributions[s.constraint_name] = contribution
                total_dual_change += contribution
            
            # 归一化为贡献占比
            if total_dual_change > 1e-6:
                contribution_ratios = {
                    k: v / total_dual_change
                    for k, v in constraint_contributions.items()
                }
            else:
                contribution_ratios = {
                    k: 0.0 for k in constraint_contributions
                }
            
            # 找出主导约束
            dominant_constraint = max(
                contribution_ratios.items(),
                key=lambda x: x[1]
            ) if contribution_ratios else ('未知', 0.0)
            
            attribution[var_name] = {
                # 决策变化的基本统计
                'max_change': float(np.max(np.abs(decision_change))),
                'mean_change': float(np.mean(np.abs(decision_change))),
                'change_series': decision_change.tolist(),
                
                # 约束贡献分解
                'constraint_contributions': contribution_ratios,
                
                # 主导约束
                'dominant_constraint': dominant_constraint[0],
                'dominant_contribution_ratio': dominant_constraint[1],
            }
        
        return attribution
    
    def _generate_improvements(self,
                               sensitivities: List[ConstraintSensitivity],
                               forecast_errors: Dict) -> List[Dict]:
        """
        Generate strategy-model improvement suggestions based on
        constraint sensitivity and forecast error.
        """
        suggestions = []
        
        for s in sensitivities:
            
            if s.sensitivity_score < 0.3:
                # 敏感性低，跳过
                continue
            
            suggestion = {
                'constraint': s.constraint_name,
                'priority': s.priority,
                'sensitivity_score': round(s.sensitivity_score, 3),
                'evidence': {},
                'actions': [],
            }
            
            # ── 证据1：约束活跃集变化 ──────────────────────────────
            if s.binding_change > 0:
                # 预测场景比真实场景更多时段紧绷
                # → 预测误差使约束"误触发"
                # → 约束可能过紧，或需要引入预测误差裕量
                suggestion['evidence']['active_set'] = (
                    f"预测场景额外紧约束 {s.binding_change} 个时段"
                    f"（时段 {s.newly_active_periods}），预测误差导致约束被过早触发"
                )
                suggestion['actions'].append({
                    'type': 'relax_constraint',
                    'description': (
                        f"适度放宽 {s.constraint_name} 的边界，"
                        f"为预测误差留出缓冲空间"
                    ),
                    'direction': '放宽约束',
                })
                
            elif s.binding_change < 0:
                # 真实场景比预测场景更多时段紧绷
                # → 预测误差掩盖了约束的必要性
                # → 需要在约束中引入保守裕量
                suggestion['evidence']['active_set'] = (
                    f"真实场景额外紧约束 {abs(s.binding_change)} 个时段"
                    f"（时段 {s.newly_inactive_periods}），预测误差掩盖了该约束的必要性"
                )
                suggestion['actions'].append({
                    'type': 'add_safety_margin',
                    'description': (
                        f"在 {s.constraint_name} 中增加安全裕量，"
                        f"防止预测误差导致约束被忽视"
                    ),
                    'direction': '收紧约束',
                })
            
            # ── 证据2：对偶乘子变化 ──────────────────────────────
            if s.dual_max_change > 50:
                suggestion['evidence']['dual_change'] = (
                    f"对偶乘子最大变化 {s.dual_max_change:.1f}，"
                    f"平均变化 {s.dual_mean_change:.1f}，"
                    f"预测误差显著改变了该约束的边际价值"
                )
                suggestion['actions'].append({
                    'type': 'robust_objective',
                    'description': (
                        f"在目标函数中引入与 {s.constraint_name} 相关的鲁棒性惩罚项，"
                        f"降低对预测误差的敏感性"
                    ),
                    'direction': '目标函数改进',
                })
            
            # ── 证据3：结合预测误差方向 ──────────────────────────────
            # 找出与该约束最相关的预测误差来源
            related_error = self._find_related_forecast_error(
                s, forecast_errors
            )
            if related_error:
                error_key, error_info = related_error
                suggestion['evidence']['forecast_error'] = (
                    f"相关预测误差: {error_key}，"
                    f"偏差={error_info['bias']:+.2f}，"
                    f"MAE={error_info['mae']:.2f}"
                )
                
                # 根据误差方向细化建议
                if error_info['bias'] > 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key} 存在系统性高估（偏差 {error_info['bias']:+.2f}）；"
                            f"在 {s.constraint_name} 中引入非对称裕量，"
                            f"为高估留出更多缓冲"
                        ),
                        'direction': '非对称约束',
                    })
                elif error_info['bias'] < 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key} 存在系统性低估（偏差 {error_info['bias']:+.2f}）；"
                            f"在 {s.constraint_name} 中引入非对称裕量，"
                            f"为低估留出更多缓冲"
                        ),
                        'direction': '非对称约束',
                    })
            
            suggestions.append(suggestion)
        
        # 按优先级排序
        priority_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
        suggestions.sort(key=lambda x: priority_order.get(x['priority'], 3))
        
        return suggestions
    
    def _find_related_forecast_error(self,
                                     sensitivity: ConstraintSensitivity,
                                     forecast_errors: Dict) -> Optional[Tuple]:
        """
        找出与某个约束最相关的预测误差来源
        
        思路：
          对偶乘子变化序列与预测误差序列做相关性分析
          相关性最高的预测变量就是该约束的主要误差来源
        """
        if len(sensitivity.dual_change_series) == 0:
            return None
        
        best_corr = 0.0
        best_error = None
        
        for error_key, error_info in forecast_errors.items():
            error_series = np.array(error_info['error_series'])
            dual_change = sensitivity.dual_change_series
            
            # 对齐长度
            min_len = min(len(error_series), len(dual_change))
            if min_len < 3:
                continue
            
            # 计算相关系数
            corr = np.corrcoef(
                error_series[:min_len],
                dual_change[:min_len]
            )[0, 1]
            
            if np.isnan(corr):
                continue
            
            if abs(corr) > abs(best_corr):
                best_corr = corr
                best_error = (error_key, error_info)
        
        # 相关性阈值：>0.4才认为有关联
        if abs(best_corr) > 0.4 and best_error is not None:
            return best_error
        
        return None
    
    def _create_summary(self,
                        state_pred: SolveState,
                        state_true: SolveState,
                        sensitivities: List[ConstraintSensitivity],
                        forecast_errors: Dict) -> Dict:
        """生成归因汇总"""
        
        # 目标值差异
        obj_diff = state_true.objective_value - state_pred.objective_value
        
        # 高敏感性约束
        high_sensitivity = [
            s for s in sensitivities if s.priority == 'HIGH'
        ]
        medium_sensitivity = [
            s for s in sensitivities if s.priority == 'MEDIUM'
        ]
        
        # 最敏感的约束
        top_constraint = sensitivities[0] if sensitivities else None
        
        # 预测误差最大的变量
        worst_forecast = max(
            forecast_errors.items(),
            key=lambda x: x[1]['mae']
        ) if forecast_errors else None
        
        # 约束活跃集总体变化
        total_binding_change = sum(
            abs(s.binding_change) for s in sensitivities
        )
        
        return {
            # 目标值对比
            'objective_pred': round(state_pred.objective_value, 2),
            'objective_true': round(state_true.objective_value, 2),
            'objective_diff': round(obj_diff, 2),
            'objective_diff_pct': round(obj_diff / (abs(state_pred.objective_value) + 1e-6) * 100, 2),
            
            # 约束敏感性汇总
            'n_high_sensitivity_constraints': len(high_sensitivity),
            'n_medium_sensitivity_constraints': len(medium_sensitivity),
            'top_sensitive_constraint': top_constraint.constraint_name if top_constraint else None,
            'top_sensitivity_score': round(top_constraint.sensitivity_score, 3) if top_constraint else 0,
            'total_binding_change': total_binding_change,
            
            # 预测误差汇总
            'worst_forecast_variable': worst_forecast[0] if worst_forecast else None,
            'worst_forecast_mae': round(worst_forecast[1]['mae'], 2) if worst_forecast else 0,
            
            # 总体诊断
            'overall_diagnosis': self._overall_diagnosis(
                high_sensitivity, obj_diff, forecast_errors
            ),
        }
    
    def _overall_diagnosis(self,
                           high_sensitivity: List[ConstraintSensitivity],
                           obj_diff: float,
                           forecast_errors: Dict) -> str:
        """Generate the overall diagnosis text."""
        
        parts = []
        
        if abs(obj_diff) < 1e-3:
            parts.append("策略模型对预测误差具有鲁棒性，目标值几乎不受影响")
            return '；'.join(parts)
        
        if high_sensitivity:
            constraint_names = [s.constraint_name for s in high_sensitivity[:3]]
            parts.append(
                f"高敏感约束: {constraint_names}；"
                f"这些约束在预测误差下会显著影响决策"
            )
        
        if forecast_errors:
            max_bias_key = max(
                forecast_errors.items(),
                key=lambda x: abs(x[1]['bias'])
            )
            parts.append(
                f"{max_bias_key[0]} 系统性偏差最大"
                f"（{max_bias_key[1]['bias']:+.2f}），是约束敏感性的主要触发因素"
            )
        
        return '；'.join(parts) if parts else "需要进一步分析"
    
    def _breakdown_objective(self,
                             state_pred: SolveState,
                             state_true: SolveState) -> Dict:
        """
        目标函数分解对比
        
        注意：具体分解项依赖于策略模型的目标函数结构
        这里通过决策变量的变化来间接推断各项贡献
        """
        breakdown = {}
        
        for var_name in state_pred.decision_vars:
            if var_name not in state_true.decision_vars:
                continue
            
            val_pred = state_pred.decision_vars[var_name]
            val_true = state_true.decision_vars[var_name]
            
            breakdown[var_name] = {
                'mean_pred': float(np.mean(val_pred)),
                'mean_true': float(np.mean(val_true)),
                'total_pred': float(np.sum(val_pred)),
                'total_true': float(np.sum(val_true)),
                'total_change': float(np.sum(val_true) - np.sum(val_pred)),
                'change_pct': float(
                    (np.sum(val_true) - np.sum(val_pred)) /
                    (abs(np.sum(val_pred)) + 1e-6) * 100
                ),
            }
        
        return breakdown
    
    def _print_forecast_analysis_sections(self,
                                          forecast_errors: Dict[str, Dict],
                                          forecast_bias_analysis: Dict[str, Any]) -> None:
        max_feature_reports = 12

        print(f"\n[预测误差统计]")
        for key, err in forecast_errors.items():
            print(f"  {key}: MAE={err['mae']:.2f}, "
                  f"偏差={err['bias']:+.2f}, "
                  f"MAPE={err['mape']:.1f}%")

        bias_summary = forecast_bias_analysis.get("summary", {})
        bias_features = forecast_bias_analysis.get("per_feature", {})
        ranked_features = sorted(
            bias_features.items(),
            key=lambda item: item[1]["basic_metrics"]["RMSE"],
            reverse=True,
        )
        print(f"\n[预测-真实偏差统计分析]")
        print(f"  分析特征数: {bias_summary.get('n_features_analyzed', 0)}")
        if bias_summary.get("worst_feature_by_rmse"):
            print(
                f"  RMSE 最差特征: {bias_summary['worst_feature_by_rmse']} "
                f"(RMSE={bias_summary['worst_feature_rmse']:.2f})"
            )
        if bias_summary.get("non_normal_features"):
            print(f"  非正态特征: {bias_summary['non_normal_features']}")
        if bias_summary.get("heavy_tail_features"):
            print(f"  厚尾特征: {bias_summary['heavy_tail_features']}")
        if bias_summary.get("unreliable_features"):
            print(f"  不可靠特征: {bias_summary['unreliable_features']}")

        shown_features = ranked_features[:max_feature_reports]
        print(
            f"  展示前 {len(shown_features)} / {len(ranked_features)} 个特征偏差报告"
        )
        for feature_name, payload in shown_features:
            basic = payload["basic_metrics"]
            dist = payload["error_distribution"]
            temporal = payload["temporal_patterns"]
            conditional = payload["conditional_accuracy"]
            usability = payload["usability"]
            normality = dist["normality_test"]

            print(f"\n  [特征] {feature_name}")
            print(
                f"    精度: MAE={basic['MAE']:.2f}, RMSE={basic['RMSE']:.2f}, "
                f"MAPE={basic['MAPE']:.2f}%, MBE={basic['MBE']:+.2f}, R2={basic['R2']:.3f}"
            )
            print(
                f"    分布: 标准差={dist['error_std']:.2f}, 偏度={dist['skewness']:+.2f}, "
                f"峰度={dist['kurtosis']:+.2f}, "
                f"{normality['test_name']} p={normality['p_value']:.4f}, "
                f"正态={normality['is_normal']}"
            )
            print(
                f"    分位数: P5={dist['percentiles']['P5']:.2f}, "
                f"P50={dist['percentiles']['P50']:.2f}, "
                f"P95={dist['percentiles']['P95']:.2f}, "
                f"厚尾={dist['heavy_tail_detected']} "
                f"(极端比例={dist['extreme_ratio']:.2f}%)"
            )
            print(
                f"    时序: 序列相关={temporal['is_serially_correlated']}, "
                f"趋势={temporal['trend']} ({temporal['trend_slope']:+.2f})"
            )
            print(
                f"    条件精度: 高波动MAPE={conditional['high_volatility_mape']:.2f}%, "
                f"平稳MAPE={conditional['calm_mape']:.2f}%, "
                f"方向准确率={conditional['direction_prediction_accuracy']:.2f}%"
            )
            print(
                f"    可用性: {usability['grade_identifier']} | "
                f"{usability['rationale']} | 建议: {usability['recommended_action']}"
            )

        cross_feature = forecast_bias_analysis.get("cross_feature_correlation", {})
        compound_pairs = cross_feature.get("compound_risk_feature_pairs", []) if isinstance(cross_feature, dict) else []
        if compound_pairs:
            print(f"\n[跨特征误差相关性]")
            for pair in compound_pairs[:5]:
                feature_pair = pair.get("特征组合", ["unknown_a", "unknown_b"])
                print(
                    f"  {feature_pair[0]} × {feature_pair[1]}: "
                    f"r={pair['误差相关系数']:+.3f}, "
                    f"联合风险={pair['联合不利情景概率']:.3f}"
                )

    def _print_report_body(self,
                           result: AttributionResult,
                           include_forecast_analysis: bool = True) -> None:
        """Print the detailed report body shared by single and batch reports."""
        max_improvement_suggestions = 150

        s = result.summary
        print(f"\n[目标值对比]")
        print(f"  预测场景: {s['objective_pred']:,.2f}")
        print(f"  真实场景: {s['objective_true']:,.2f}")
        print(f"  差异: {s['objective_diff']:+,.2f} ({s['objective_diff_pct']:+.1f}%)")

        if include_forecast_analysis:
            self._print_forecast_analysis_sections(
                result.forecast_errors,
                result.forecast_bias_analysis,
            )

        print(f"\n[约束敏感性排名 (Top 5)]")
        for i, sens in enumerate(result.constraint_sensitivities[:5]):
            print(f"\n  [{i+1}] {sens.constraint_name}")
            print(f"      敏感性评分: {sens.sensitivity_score:.3f} | 优先级: {self._priority_label(sens.priority)}")
            print(f"      对偶变化: 最大={sens.dual_max_change:.2f}, 平均={sens.dual_mean_change:.2f}")
            print(f"      活跃集变化: {sens.binding_change:+d} 个时段")
            if sens.newly_active_periods:
                print(f"      预测场景新增紧约束时段: {sens.newly_active_periods}")
            if sens.newly_inactive_periods:
                print(f"      真实场景新增紧约束时段: {sens.newly_inactive_periods}")
            print(f"      诊断: {sens.diagnosis}")

        print(f"\n[决策变化归因]")
        for var_name, attr in result.decision_attribution.items():
            print(f"\n  {var_name}:")
            print(f"    最大变化: {attr['max_change']:.2f}, "
                  f"平均变化: {attr['mean_change']:.2f}")
            print(f"    主导约束: {attr['dominant_constraint']} "
                  f"(贡献占比 {attr['dominant_contribution_ratio']*100:.1f}%)")

        print(f"\n[改进建议]")
        priority_icons = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}
        shown_suggestions = result.improvement_suggestions[:max_improvement_suggestions]
        print(
            f"  展示前 {len(shown_suggestions)} / "
            f"{len(result.improvement_suggestions)} 条建议"
        )
        for i, sug in enumerate(shown_suggestions):
            icon = priority_icons.get(sug['priority'], '⚪')
            print(f"\n  {icon} [{self._priority_label(sug['priority'])}] {sug['constraint']}"
                  f" (敏感性={sug['sensitivity_score']:.3f})")
            for evidence_key, evidence_val in sug['evidence'].items():
                print(f"    依据: {evidence_val}")
            for action in sug['actions']:
                print(f"    -> [{action['direction']}] {action['description']}")

        print(f"\n[总体诊断]")
        print(f"  {s['overall_diagnosis']}")

    def print_report(self, result: AttributionResult) -> None:
        """打印归因分析报告。"""
        print("\n" + "=" * 60)
        print("归因分析报告")
        print("=" * 60)
        self._print_report_body(result)
        print("\n" + "=" * 60)
        
class BatchAttributor:
    """
    批量归因分析器。
    对多个历史时段运行归因分析，并汇总重复出现的敏感性模式。
    """
    
    def __init__(self, solve_function):
        self.attributor = StrategyModelAttributor(solve_function)
        self.last_results_by_period: List[Tuple[str, AttributionResult]] = []
        self.last_batch_bias_summary: Dict[str, Any] = {}
        self.last_batch_pooled_forecast_errors: Dict[str, Dict] = {}
        self.last_batch_pooled_bias_analysis: Dict[str, Any] = {}

    @staticmethod
    def _rank_periods_by_objective_impact(
        results_by_period: List[Tuple[str, AttributionResult]]
    ) -> List[Tuple[str, AttributionResult]]:
        return sorted(
            results_by_period,
            key=lambda item: abs(item[1].summary.get("objective_diff", 0.0)),
            reverse=True,
        )

    def _build_pooled_comparable_series(
        self,
        successful_history: List[Tuple[Dict, Dict]]
    ) -> Dict[str, Dict[str, np.ndarray]]:
        pooled: Dict[str, Dict[str, List[np.ndarray]]] = {}

        for pred, true in successful_history:
            comparable = self.attributor._collect_comparable_numeric_series(pred, true)
            for feature_name, series in comparable.items():
                if feature_name not in pooled:
                    pooled[feature_name] = {"predicted": [], "actual": []}
                pooled[feature_name]["predicted"].append(
                    np.asarray(series["predicted"], dtype=float).reshape(-1)
                )
                pooled[feature_name]["actual"].append(
                    np.asarray(series["actual"], dtype=float).reshape(-1)
                )

        merged: Dict[str, Dict[str, np.ndarray]] = {}
        for feature_name, series in pooled.items():
            if not series["predicted"] or not series["actual"]:
                continue
            merged[feature_name] = {
                "predicted": np.concatenate(series["predicted"]),
                "actual": np.concatenate(series["actual"]),
            }

        return merged
    
    def run_batch(self,
                  history: List[Tuple[Dict, Dict]],
                  period_ids: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Run batch attribution.
        
        Args:
            history: [(predicted_conditions, actual_conditions), ...]
            period_ids: List of period identifiers
        
        Returns:
            pd.DataFrame: Summary results
        """
        if period_ids is None:
            period_ids = [f"时段_{i}" for i in range(len(history))]
        
        rows = []
        all_results = []
        successful_results_by_period = []
        successful_history = []
        
        for pid, (pred, true) in zip(period_ids, history):
            print(f"\n{'='*40}")
            print(f"处理时段: {pid}")
            
            try:
                result = self.attributor.attribute(pred, true)
                all_results.append(result)
                successful_results_by_period.append((pid, result))
                successful_history.append((pred, true))
                
                # Build one summary row
                row = {'period': pid}
                row.update(result.summary)

                for i, sens in enumerate(result.constraint_sensitivities[:3]):
                    row[f'top{i+1}_constraint'] = sens.constraint_name
                    row[f'top{i+1}_sensitivity'] = sens.sensitivity_score
                    row[f'top{i+1}_binding_change'] = sens.binding_change
                    row[f'top{i+1}_dual_max_change'] = sens.dual_max_change

                rows.append(row)
                
            except Exception as e:
                print(f"  时段 {pid} 归因失败: {e}")
                rows.append({'period': pid, 'error': str(e)})
        
        df = pd.DataFrame(rows)
        self.last_results_by_period = successful_results_by_period
        self.last_batch_bias_summary = self._build_batch_bias_summary(self.last_results_by_period)
        pooled_comparable = self._build_pooled_comparable_series(successful_history)
        self.last_batch_pooled_forecast_errors = (
            self.attributor._compute_forecast_errors_from_comparable(pooled_comparable)
        )
        self.last_batch_pooled_bias_analysis = (
            self.attributor._compute_forecast_bias_analysis_from_comparable(pooled_comparable)
        )
        
        # Print batch summary
        self._print_batch_summary(df, all_results)
        
        return df

    def _build_batch_bias_summary(self,
                                  results_by_period: List[Tuple[str, AttributionResult]]) -> Dict[str, Any]:
        feature_stats: Dict[str, Dict[str, Any]] = {}

        for period_id, result in results_by_period:
            per_feature = result.forecast_bias_analysis.get("per_feature", {})
            for feature_name, payload in per_feature.items():
                if feature_name not in feature_stats:
                    feature_stats[feature_name] = {
                        "periods": [],
                        "mae": [],
                        "rmse": [],
                        "mbe": [],
                        "normal_count": 0,
                        "heavy_tail_count": 0,
                        "grades": [],
                    }

                basic = payload["basic_metrics"]
                dist = payload["error_distribution"]
                usability = payload["usability"]
                stat = feature_stats[feature_name]
                stat["periods"].append(period_id)
                stat["mae"].append(basic["MAE"])
                stat["rmse"].append(basic["RMSE"])
                stat["mbe"].append(basic["MBE"])
                stat["normal_count"] += int(dist["normality_test"]["is_normal"])
                stat["heavy_tail_count"] += int(dist["heavy_tail_detected"])
                stat["grades"].append(usability["grade"])

        summary_rows = []
        for feature_name, stat in feature_stats.items():
            summary_rows.append({
                "feature_name": feature_name,
                "period_count": len(stat["periods"]),
                "avg_mae": float(np.mean(stat["mae"])),
                "avg_rmse": float(np.mean(stat["rmse"])),
                "avg_mbe": float(np.mean(stat["mbe"])),
                "normal_ratio": float(stat["normal_count"] / max(len(stat["periods"]), 1)),
                "heavy_tail_ratio": float(stat["heavy_tail_count"] / max(len(stat["periods"]), 1)),
                "worst_grade": max(
                    stat["grades"],
                    key=lambda x: {"可靠": 0, "降级": 1, "不可靠": 2, "失效": 3}.get(x, -1),
                ) if stat["grades"] else "未知",
                "pending_economic_validation": "待验证" in stat["grades"],
            })

        summary_rows.sort(key=lambda row: row["avg_rmse"], reverse=True)
        return {
            "feature_rows": summary_rows,
            "n_periods": len(results_by_period),
        }
    
    def _print_batch_summary(self,
                             df: pd.DataFrame,
                             results: List[AttributionResult]) -> None:
        """Print summary statistics for batch attribution."""
        
        print("\n" + "=" * 60)
        print("批量归因汇总")
        print("=" * 60)

        constraint_freq = {}
        for result in results:
            for sens in result.constraint_sensitivities:
                if sens.priority in ('HIGH', 'MEDIUM'):
                    name = sens.constraint_name
                    if name not in constraint_freq:
                        constraint_freq[name] = {
                            'count': 0,
                            'avg_score': [],
                            'avg_dual_change': [],
                            'total_binding_change': 0,
                        }
                    constraint_freq[name]['count'] += 1
                    constraint_freq[name]['avg_score'].append(sens.sensitivity_score)
                    constraint_freq[name]['avg_dual_change'].append(sens.dual_max_change)
                    constraint_freq[name]['total_binding_change'] += abs(sens.binding_change)
        sorted_constraints = sorted(
            constraint_freq.items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        print(f"\n[跨时段高频敏感约束] ({len(results)} 个时段)")
        for name, stats in sorted_constraints[:5]:
            freq_pct = stats['count'] / len(results) * 100
            avg_score = np.mean(stats['avg_score'])
            avg_dual = np.mean(stats['avg_dual_change'])
            print(f"\n  {name}:")
            print(f"    出现频率: {stats['count']}/{len(results)} ({freq_pct:.1f}%)")
            print(f"    平均敏感性: {avg_score:.3f}")
            print(f"    平均对偶变化: {avg_dual:.2f}")
            print(f"    累计活跃集变化: {stats['total_binding_change']} 个时段")

        # Objective-difference statistics
        if 'objective_diff' in df.columns:
            print(f"\n[目标值差异统计]")
            print(f"  均值: {df['objective_diff'].mean():+.2f}")
            print(f"  标准差: {df['objective_diff'].std():.2f}")
            print(f"  最大值: {df['objective_diff'].max():+.2f}")
            print(f"  最小值: {df['objective_diff'].min():+.2f}")

        if self.last_batch_bias_summary.get("feature_rows"):
            print(f"\n[批量预测偏差汇总]")
            for row in self.last_batch_bias_summary["feature_rows"][:10]:
                print(
                    f"  {row['feature_name']}: 平均MAE={row['avg_mae']:.2f}, "
                    f"平均RMSE={row['avg_rmse']:.2f}, 平均MBE={row['avg_mbe']:+.2f}, "
                    f"正态比例={row['normal_ratio']:.2f}, "
                    f"厚尾比例={row['heavy_tail_ratio']:.2f}, "
                    f"最差等级={row['worst_grade']}"
                )

    @staticmethod
    def _print_batch_dataframe_rows(df: pd.DataFrame) -> None:
        """Print every field that would otherwise be written to the batch summary CSV."""
        print(f"\n[批量汇总明细行]")

        if df.empty:
            print("  暂无批量汇总数据。")
            return

        for _, row in df.iterrows():
            period_label = row.get("period", "未知时段")
            print(f"\n  时段: {period_label}")
            for column, value in row.items():
                if column == "period":
                    continue
                if pd.isna(value):
                    continue
                if isinstance(value, (float, np.floating)):
                    print(f"    {column}: {value:.6g}")
                else:
                    print(f"    {column}: {value}")

    @staticmethod
    def _print_remaining_period_constraint_means(
        results_by_period: List[Tuple[str, AttributionResult]]
    ) -> None:
        max_constraints = 150
        print(f"\n[其余时段 Top {max_constraints} 约束归因汇总]")

        if not results_by_period:
            print("  无其余时段。")
            return

        aggregated: Dict[str, Dict[str, Any]] = {}

        for period_id, result in results_by_period:
            for sens in result.constraint_sensitivities:
                name = sens.constraint_name
                if name not in aggregated:
                    aggregated[name] = {
                        "periods": [],
                        "objective_diff_abs": [],
                        "sensitivity_scores": [],
                        "dual_max_changes": [],
                        "dual_mean_changes": [],
                        "binding_changes": [],
                        "slack_max_ratios": [],
                        "slack_mean_ratios": [],
                        "priority_counts": {"HIGH": 0, "MEDIUM": 0, "LOW": 0},
                        "diagnosis_counts": {},
                        "recommendation_counts": {},
                    }

                stats = aggregated[name]
                stats["periods"].append(period_id)
                stats["objective_diff_abs"].append(abs(result.summary.get("objective_diff", 0.0)))
                stats["sensitivity_scores"].append(sens.sensitivity_score)
                stats["dual_max_changes"].append(abs(sens.dual_max_change))
                stats["dual_mean_changes"].append(abs(sens.dual_mean_change))
                stats["binding_changes"].append(abs(sens.binding_change))
                stats["slack_max_ratios"].append(abs(sens.slack_max_change_ratio))
                stats["slack_mean_ratios"].append(abs(sens.slack_mean_change_ratio))
                stats["priority_counts"][sens.priority] = stats["priority_counts"].get(sens.priority, 0) + 1
                stats["diagnosis_counts"][sens.diagnosis] = stats["diagnosis_counts"].get(sens.diagnosis, 0) + 1
                stats["recommendation_counts"][sens.recommendation] = stats["recommendation_counts"].get(sens.recommendation, 0) + 1

        if not aggregated:
            print("  其余时段无可用约束敏感性数据。")
            return

        priority_order = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
        rows = []
        for constraint_name, stats in aggregated.items():
            dominant_priority = max(
                stats["priority_counts"],
                key=lambda item: priority_order.get(item, 0),
            )
            dominant_diagnosis = max(
                stats["diagnosis_counts"].items(),
                key=lambda item: item[1],
            )[0]
            dominant_recommendation = max(
                stats["recommendation_counts"].items(),
                key=lambda item: item[1],
            )[0]
            rows.append({
                "constraint_name": constraint_name,
                "period_count": len(stats["periods"]),
                "avg_objective_impact_abs": float(np.mean(stats["objective_diff_abs"])),
                "avg_sensitivity": float(np.mean(stats["sensitivity_scores"])),
                "max_sensitivity": float(np.max(stats["sensitivity_scores"])),
                "avg_abs_dual_max_change": float(np.mean(stats["dual_max_changes"])),
                "avg_abs_dual_mean_change": float(np.mean(stats["dual_mean_changes"])),
                "avg_abs_binding_change": float(np.mean(stats["binding_changes"])),
                "avg_abs_slack_max_ratio": float(np.mean(stats["slack_max_ratios"])),
                "avg_abs_slack_mean_ratio": float(np.mean(stats["slack_mean_ratios"])),
                "priority_counts": stats["priority_counts"],
                "dominant_priority": dominant_priority,
                "dominant_diagnosis": dominant_diagnosis,
                "dominant_recommendation": dominant_recommendation,
                "sample_periods": stats["periods"][:5],
            })

        rows.sort(
            key=lambda row: (
                row["avg_sensitivity"],
                row["period_count"],
                row["max_sensitivity"],
            ),
            reverse=True,
        )

        shown_rows = rows[:max_constraints]
        print(
            f"  汇总自 {len(results_by_period)} 个其余时段；"
            f"按平均敏感性展示前 {len(shown_rows)} / {len(rows)} 个约束。"
        )

        for idx, row in enumerate(shown_rows, start=1):
            priority_counts = row["priority_counts"]
            print(f"\n  [{idx}] {row['constraint_name']}")
            print(
                f"    平均敏感性: {row['avg_sensitivity']:.3f} | "
                f"最大敏感性: {row['max_sensitivity']:.3f} | "
                f"主导优先级: {StrategyModelAttributor._priority_label(row['dominant_priority'])}"
            )
            print(
                f"    覆盖时段数: {row['period_count']} | "
                f"平均 |目标值差异|: {row['avg_objective_impact_abs']:,.2f}"
            )
            print(
                f"    平均变化: 对偶最大={row['avg_abs_dual_max_change']:.3f}, "
                f"对偶平均={row['avg_abs_dual_mean_change']:.3f}, "
                f"活跃集={row['avg_abs_binding_change']:.3f}, "
                f"松弛最大比={row['avg_abs_slack_max_ratio']:.3f}, "
                f"松弛平均比={row['avg_abs_slack_mean_ratio']:.3f}"
            )
            print(
                f"    优先级计数: 高={priority_counts.get('HIGH', 0)}, "
                f"中={priority_counts.get('MEDIUM', 0)}, "
                f"低={priority_counts.get('LOW', 0)}"
            )
            print(f"    代表性诊断: {row['dominant_diagnosis']}")
            print(f"    代表性建议: {row['dominant_recommendation']}")
            print(f"    示例时段: {row['sample_periods']}")

    def _print_pooled_forecast_analysis(self) -> None:
        print(f"\n[全时段汇总预测-真实统计分析]")

        if not self.last_batch_pooled_bias_analysis:
            print("  暂无汇总预测分析数据。")
            return

        self.attributor._print_forecast_analysis_sections(
            self.last_batch_pooled_forecast_errors,
            self.last_batch_pooled_bias_analysis,
        )

    def print_batch_report(self, df: pd.DataFrame) -> None:
        print("\n" + "=" * 60)
        print("批量归因分析报告")
        print("=" * 60)

        if not self.last_results_by_period:
            print("无成功的归因结果。")
            return

        print(f"\n[各时段目标值汇总] ({len(self.last_results_by_period)} 个时段)")
        for period_id, result in self.last_results_by_period:
            s = result.summary
            print(
                f"  {period_id}: 目标值差异={s['objective_diff']:+,.2f}, "
                f"最敏感约束={s['top_sensitive_constraint']}, "
                f"最差预测={s['worst_forecast_variable']}"
            )

        print(f"\n[跨时段优化模型归因]")
        self._print_batch_summary(df, [r for _, r in self.last_results_by_period])
        self._print_pooled_forecast_analysis()
        self._print_batch_dataframe_rows(df)

        ranked_results = self._rank_periods_by_objective_impact(self.last_results_by_period)
        detailed_results = ranked_results[:6]
        remaining_results = ranked_results[6:]

        print(
            f"\n[目标影响 Top {len(detailed_results)} 时段详细归因报告]"
        )
        for period_id, result in detailed_results:
            print("\n" + "-" * 60)
            print(
                f"时段 {period_id} 详细归因报告 "
                f"(|目标值差异|={abs(result.summary.get('objective_diff', 0.0)):,.2f})"
            )
            print("-" * 60)
            self.attributor._print_report_body(result, include_forecast_analysis=False)

        self._print_remaining_period_constraint_means(remaining_results)

        print("\n" + "=" * 60)

# ============================================================
# 使用示例
# ============================================================

def _to_json_serializable(obj):
    if isinstance(obj, np.ndarray):   return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)): return obj.item()
    if isinstance(obj, dict):         return {k: _to_json_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):return [_to_json_serializable(v) for v in obj]
    return obj

def build_boundary_conditions(data_root: Path, data_tag: str) -> Tuple[Dict, Dict]:
    """构造与 rule_shanxi/Retailor/strategy_optimal.py 配套的归因输入。

    predicted_conditions 使用数据文件中的预测列：
    - zhongchangqi.forecast_price -> lt_price
    - price.forecast_da_price -> da_price
    - load.forecast_load(MW) -> forecast_load

    actual_conditions 使用对应真实列：
    - zhongchangqi.price -> lt_price
    - price.da_price -> da_price
    - load.load(MW) -> forecast_load

    申报上下限和模型系数与 strategy_optimal.py 的 main() 保持一致。
    """
    month_tag = data_tag[:6]
    price_path = data_root / "price" / month_tag / f"{data_tag}.csv"
    load_path = data_root / "load" / month_tag / f"{data_tag}.csv"
    lt_path = data_root / "zhongchangqi" / month_tag / f"{data_tag}.csv"

    for path in (price_path, load_path, lt_path):
        if not path.is_file():
            raise FileNotFoundError(path)

    price_df = _workspace.mapped_call(pd.read_csv, [0], price_path)
    load_df = _workspace.mapped_call(pd.read_csv, [0], load_path)
    lt_df = _workspace.mapped_call(pd.read_csv, [0], lt_path)

    qmax = 10 * load_df["load(MW)"].to_numpy(dtype=float)
    common = {
        "num_time_steps": 24,
        "num_days": 1,
        "num_segments": 2,
        "bid_quantity_upper_bound": qmax,
        "bid_price_upper_bound": np.full(24, 2000.0),
        "bid_price_lower_bound": np.zeros(24),
        "alpha_0": 0.60,
        "theta_minus": 0.30,
        "theta_plus": 1.08,
        "gamma_minus": 0.20,
        "gamma_plus": 0.55,
        "kappa_1": 1.50,
        "kappa_2": 1.20,
        "kappa_3": 1.10,
        "kappa_4": 0.90,
    }

    predicted_conditions = {
        **common,
        "lt_price": lt_df["forecast_price"].to_numpy(dtype=float),
        "da_price": price_df["forecast_da_price"].to_numpy(dtype=float),
        "forecast_load": load_df["forecast_load(MW)"].to_numpy(dtype=float),
    }
    actual_conditions = {
        **common,
        "lt_price": lt_df["price"].to_numpy(dtype=float),
        "da_price": price_df["da_price"].to_numpy(dtype=float),
        "forecast_load": load_df["load(MW)"].to_numpy(dtype=float),
    }
    return predicted_conditions, actual_conditions

if __name__ == "__main__":

    
    # 单次归因
    attributor = StrategyModelAttributor(solve_strategy)
    
    parser = argparse.ArgumentParser(description="山西零售商策略归因分析")
    parser.add_argument("--date_tag", type=str, default="20241201", help="单日分析日期，如 20241201")
    parser.add_argument(
        "--batch_dates",
        type=str,
        default="",
        help="批量分析日期，逗号分隔，如 20241201,20241202,20241203",
    )
    parser.add_argument(
        "--timestamp",
        type=str,
        default="",
        help="输出文件名时间戳标签，如 20260513_103000",
    )
    args = parser.parse_args()
    data_tag = args.date_tag
    data_root = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data/SHANXI'))
    ts   = args.timestamp or datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/legacy_llm/attribution/Retailor'))
    report_dir.mkdir(parents=True, exist_ok=True)

    batch_dates = [d.strip() for d in args.batch_dates.split(",") if d.strip()]
    if batch_dates:
        history = []
        for batch_date in batch_dates:
            predicted_conditions, actual_conditions = build_boundary_conditions(data_root, batch_date)
            history.append((predicted_conditions, actual_conditions))

        batch_attributor = BatchAttributor(solve_strategy)
        batch_df = batch_attributor.run_batch(history, period_ids=batch_dates)
        report_path = report_dir / f"batch_attribution_report_{ts}.md"
        with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
            with redirect_stdout(f):
                batch_attributor.print_batch_report(batch_df)
        print(f"批量归因报告已保存至: {report_path}")
    else:
        predicted_conditions, actual_conditions = build_boundary_conditions(data_root, data_tag)
        result = attributor.attribute(predicted_conditions, actual_conditions)
        report_path = report_dir / f"attribution_report_{ts}.md"
        with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
            with redirect_stdout(f):
                attributor.print_report(result)
        print(f"单时段归因报告已保存至: {report_path}")
