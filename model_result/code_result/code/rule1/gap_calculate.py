import csv
import json
from pathlib import Path


def load_real_prices(csv_path: Path, num_time_steps: int = 24):
    real_prices = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            real_prices.append(float(row["real"]))
    if len(real_prices) < num_time_steps:
        raise ValueError(f"real 价格长度不足: {len(real_prices)} < {num_time_steps}")
    return real_prices[:num_time_steps]


def recalculate_objective_with_real(
    result_data: dict,
    p_lt: list,
    p_da_real: list,
    Q_actual: list,
    k_deficit: float = 1.5,
    k_excess: float = 1.2,
    k_dev_low: float = 1.1,
    k_dev_high: float = 0.9,
):
    spread_cost = 0.0
    deficit_cost = 0.0
    excess_cost = 0.0
    dev_low_cost = 0.0
    dev_high_cost = 0.0

    records = result_data["bidding_strategy_per_time"]
    records = sorted(records, key=lambda x: int(x["time_index"]))

    if len(records) != len(p_da_real):
        raise ValueError(
            f"时段数不一致: result={len(records)}, real_price={len(p_da_real)}"
        )

    for t, rec in enumerate(records):
        q_bid_total = float(rec["total_bid_quantity"])
        q_clear = float(rec["total_cleared_quantity"])
        q_bd = rec["quantities_breakdown"]
        q_deficit = max(0, 0.3 * Q_actual[t] - q_bid_total)
        q_excess = max(0, q_bid_total - 1.08 * Q_actual[t])
        q_dev_low = max(0, 0.8 * Q_actual[t] - q_bd["net_contract_q"])
        q_dev_high = max(0, q_bd["net_contract_q"] - 1.15 * Q_actual[t])

        diff_lt_da = p_lt[t] - p_da_real[t]
        diff_da_lt = p_da_real[t] - p_lt[t]

        spread_cost += diff_lt_da * q_clear

        if p_lt[t] > p_da_real[t]:
            deficit_cost += k_deficit * diff_lt_da * q_deficit
            dev_low_cost += k_dev_low * diff_lt_da * q_dev_low
        elif p_da_real[t] > p_lt[t]:
            excess_cost += k_excess * diff_da_lt * q_excess
            dev_high_cost += k_dev_high * diff_da_lt * q_dev_high

    objective_value = (
        spread_cost + deficit_cost + excess_cost + dev_low_cost + dev_high_cost
    )

    return {
        "objective_value_under_real": objective_value,
        "cost_breakdown_under_real": {
            "spread_cost": spread_cost,
            "deficit_cost": deficit_cost,
            "excess_cost": excess_cost,
            "dev_low_cost": dev_low_cost,
            "dev_high_cost": dev_high_cost,
        },
    }

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_tag", type=str, default="0601")
    args = parser.parse_args()
    data_tag = args.data_tag
    base_dir = Path("/Users/markov/Desktop/AI/AI for EL Market/code/model_result/code_result/code/rule1")
    csv_path = Path(f"/Users/markov/Desktop/AI/AI for EL Market/code/data/PJM_price/2025{data_tag}.csv")

    result_data_path = base_dir / "evolve" / f"{data_tag}_result.json"
    result_0108_path = base_dir / "rule1_strategy_noise_result.json"

    with result_data_path.open("r", encoding="utf-8") as f:
        result_data = json.load(f)
    with result_0108_path.open("r", encoding="utf-8") as f:
        result_0108 = json.load(f)

    
    p_da_real = load_real_prices(csv_path, num_time_steps=24)
    # 参照 rule1_0108.py 的设置：lt_clearing_price = [mean(real)] * 24
    p_lt_const = sum(p_da_real) / len(p_da_real)
    p_lt = [p_lt_const] * len(p_da_real)
    Q_96 = [61.13, 62.30, 62.53, 60.22, 58.53, 65.88, 59.82, 64.05, 64.43, 68.00, 68.52, 71.07, 68.34, 76.53, 73.39, 75.03, 77.66, 83.07, 86.17, 90.43, 90.39, 97.45, 98.24, 102.58, 103.32, 105.41, 104.61, 108.39, 110.78, 116.76, 113.74, 118.01, 120.47, 122.02, 124.41, 130.03, 129.19, 130.65, 135.54, 136.82, 133.81, 139.83, 139.72, 136.68, 140.90, 139.74, 139.86, 139.48, 141.73, 137.50, 139.29, 140.35, 136.24, 137.39, 136.79, 134.28, 132.93, 130.07, 131.09, 128.27, 128.47, 126.48, 124.17, 120.80, 120.27, 115.28, 117.76, 114.13, 111.88, 115.49, 107.07, 108.22, 110.35, 113.29, 109.11, 113.88, 111.49, 109.74, 113.56, 110.38, 108.66, 107.20, 100.69, 94.95, 88.67, 83.65, 78.69, 71.65, 73.72, 72.14, 61.35, 63.05, 63.61, 59.11, 63.00, 59.00]
    Q_actual = Q_96[:len(p_da_real)]

    recal_data = recalculate_objective_with_real(result_data, p_lt, p_da_real, Q_actual)
    recal_0108 = recalculate_objective_with_real(result_0108, p_lt, p_da_real, Q_actual)

    compare = {
        "assumption": {
            "lt_clearing_price": f"constant mean(real)={p_lt_const:.6f}",
            "da_spot_price": "use real column from 20250601.csv",
            "formula_reference": "rule1_0108.py objective and cost_breakdown logic",
        },
        "result_data": {
            "original_objective_value": result_data.get("objective_value"),
            **recal_data,
        },
        "result_0108": {
            "original_objective_value": result_0108.get("objective_value"),
            **recal_0108,
        },
        "gap_under_real": (
            recal_data["objective_value_under_real"]
            - recal_0108["objective_value_under_real"]
        ),
    }

    out_path = base_dir / "gap_compare_under_real.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(compare, f, ensure_ascii=False, indent=2)

    print("=== Recalculated Objective Under REAL Price ===")
    print(f"{data_tag} objective_under_real: {recal_data['objective_value_under_real']:.6f}")
    print(f"0108 objective_under_real: {recal_0108['objective_value_under_real']:.6f}")
    print(f"gap ({data_tag} - 0108): {compare['gap_under_real']:.6f}")
    print(f"saved: {out_path}")
