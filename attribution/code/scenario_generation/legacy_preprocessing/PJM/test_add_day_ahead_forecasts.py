#!/usr/bin/env python3

from __future__ import annotations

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


import csv
import importlib.util
import statistics
import tempfile
import unittest
from datetime import date, datetime
Path = _workspace.WorkspacePath


MODULE_PATH = Path(__file__).with_name("add_day_ahead_forecasts.py")
SPEC = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "add_day_ahead_forecasts", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
forecasts = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(forecasts)


class AddDayAheadForecastsTest(unittest.TestCase):
    def test_regime_schedule_matches_requested_windows(self) -> None:
        expected = {
            date(2025, 6, 1): "A",
            date(2025, 6, 20): "A",
            date(2025, 6, 21): "A_B",
            date(2025, 6, 24): "A_B",
            date(2025, 6, 25): "B",
            date(2025, 7, 15): "B",
            date(2025, 7, 16): "B_C",
            date(2025, 7, 19): "B_C",
            date(2025, 7, 20): "C",
            date(2025, 8, 10): "C",
            date(2025, 8, 11): "C_D",
            date(2025, 8, 15): "C_D",
            date(2025, 8, 16): "D",
            date(2025, 9, 15): "D",
            date(2025, 9, 16): "D_E",
            date(2025, 9, 19): "D_E",
            date(2025, 9, 20): "E",
            date(2025, 10, 10): "E",
            date(2025, 10, 11): "E_F",
            date(2025, 10, 15): "E_F",
            date(2025, 10, 16): "F",
            date(2025, 10, 31): "F",
        }

        for day, label in expected.items():
            self.assertEqual(forecasts.regime_label(day), label)

    def test_adjacent_day_ahead_regimes_are_distinct_and_transition_smoothly(self) -> None:
        stable_days = [
            date(2025, 6, 10),
            date(2025, 6, 30),
            date(2025, 7, 25),
            date(2025, 8, 25),
            date(2025, 9, 25),
            date(2025, 10, 20),
        ]
        price_biases = [
            forecasts.regime_parameters(day, "day_ahead_price")["bias"]
            for day in stable_days
        ]
        pv_biases = [
            forecasts.regime_parameters(day, "day_ahead_pv")["bias"]
            for day in stable_days
        ]

        for left, right in zip(price_biases, price_biases[1:]):
            self.assertGreater(abs(right - left), 45.0)
        for left, right in zip(pv_biases, pv_biases[1:]):
            self.assertGreater(abs(right - left), 0.035)

        a_bias = forecasts.regime_parameters(date(2025, 6, 20), "day_ahead_price")["bias"]
        b_bias = forecasts.regime_parameters(date(2025, 6, 25), "day_ahead_price")["bias"]
        transition_bias = forecasts.regime_parameters(date(2025, 6, 23), "day_ahead_price")["bias"]
        self.assertGreater(transition_bias, min(a_bias, b_bias))
        self.assertLess(transition_bias, max(a_bias, b_bias))

    def test_price_error_larger_during_price_shift_than_baseline(self) -> None:
        baseline = forecasts.price_forecast(50.0, datetime(2025, 6, 15, 18))
        shifted = forecasts.price_forecast(50.0, datetime(2025, 8, 25, 18))

        self.assertGreater(abs(shifted - 50.0), abs(baseline - 50.0))
        self.assertGreater(abs(shifted - 50.0), 25.0)

    def test_price_shift_period_has_large_error_dispersion(self) -> None:
        errors = [
            forecasts.price_forecast(50.0, datetime(2025, 8, day, hour)) - 50.0
            for day in range(21, 29)
            for hour in range(16, 22)
        ]

        self.assertGreater(statistics.pstdev(errors), 35.0)

    def test_price_full_range_has_medium_amplified_dispersion(self) -> None:
        errors = [
            forecasts.price_forecast(50.0, datetime(2025, month, day, hour)) - 50.0
            for month, max_day in [(6, 30), (7, 31), (8, 31), (9, 30), (10, 31)]
            for day in range(1, max_day + 1)
            for hour in range(0, 24)
        ]
        dispersion = statistics.pstdev(errors)

        self.assertGreaterEqual(dispersion, 80.0)
        self.assertLessEqual(dispersion, 95.0)

    def test_price_shift_period_has_large_up_and_down_swings(self) -> None:
        errors = [
            forecasts.price_forecast(50.0, datetime(2025, 8, day, hour)) - 50.0
            for day in range(21, 29)
            for hour in range(0, 24)
        ]

        self.assertGreater(max(errors), 55.0)
        self.assertLess(min(errors), -25.0)

    def test_pv_error_is_larger_during_pv_shift_than_baseline(self) -> None:
        baseline = forecasts.pv_forecast(0.5, datetime(2025, 6, 15, 14))
        shifted = forecasts.pv_forecast(0.5, datetime(2025, 7, 10, 14))

        self.assertGreater(abs(shifted - 0.5), abs(baseline - 0.5))
        self.assertGreater(abs(shifted - 0.5), 0.10)

    def test_pv_daylight_error_has_moderately_amplified_dispersion(self) -> None:
        errors = [
            forecasts.pv_forecast(0.5, datetime(2025, 7, day, hour, minute)) - 0.5
            for day in range(1, 9)
            for hour in range(6, 19)
            for minute in (0, 30)
        ]
        dispersion = statistics.pstdev(errors)

        self.assertGreaterEqual(dispersion, 0.06)
        self.assertLessEqual(dispersion, 0.08)

    def test_pv_forecast_is_clipped_and_night_is_zero(self) -> None:
        night = forecasts.pv_forecast(0.0, datetime(2025, 7, 10, 0))
        high = forecasts.pv_forecast(0.98, datetime(2025, 7, 10, 14))

        self.assertEqual(night, 0.0)
        self.assertGreaterEqual(high, 0.0)
        self.assertLessEqual(high, forecasts.PV_FORECAST_MAX_CF)

    def test_pv_forecast_avoids_full_capacity_on_20250704(self) -> None:
        risky_value = forecasts.pv_forecast(0.784698, datetime(2025, 7, 4, 15))

        self.assertLess(risky_value, 1.0)
        self.assertLessEqual(risky_value, forecasts.PV_FORECAST_MAX_CF)

    def test_pv_forecast_caps_single_hour_upward_error(self) -> None:
        actual = 0.576273
        forecast = forecasts.pv_forecast(actual, datetime(2025, 7, 4, 13))

        self.assertLessEqual(forecast - actual, forecasts.PV_FORECAST_MAX_UPWARD_ERROR)

    def test_append_or_replace_column_adds_forecast_as_last_column(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "sample.csv"
            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=["Time Stamp", "LBMP ($/MWHr)"])
                writer.writeheader()
                writer.writerow({"Time Stamp": "06/01/2025 00:00", "LBMP ($/MWHr)": "10"})

            forecasts.append_or_replace_column(
                path,
                "LBMP ($/MWHr)",
                "LBMP_forecast ($/MWHr)",
                forecasts.parse_price_timestamp,
                forecasts.price_forecast,
            )

            with path.open(newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(reader.fieldnames[-1], "LBMP_forecast ($/MWHr)")
            self.assertEqual(len(rows), 1)
            self.assertIn("LBMP_forecast ($/MWHr)", rows[0])

    def test_iter_target_files_can_filter_price_only(self) -> None:
        root = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
        targets = list(forecasts.iter_target_files(root, kind_filter="price"))

        self.assertGreater(len(targets), 0)
        self.assertTrue(all(kind == "price" for kind, _path in targets))
        self.assertTrue(all("damlbmp" in path.name for _kind, path in targets))


if __name__ == "__main__":
    unittest.main()
