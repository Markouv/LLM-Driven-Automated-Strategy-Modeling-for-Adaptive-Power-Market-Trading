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


MODULE_PATH = Path(__file__).with_name("add_real_time_forecasts.py")
DAY_AHEAD_MODULE_PATH = Path(__file__).with_name("add_day_ahead_forecasts.py")

SPEC = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "add_real_time_forecasts", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
forecasts = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(forecasts)

DAY_AHEAD_SPEC = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], 
    "add_day_ahead_forecasts", DAY_AHEAD_MODULE_PATH
)
assert DAY_AHEAD_SPEC is not None and DAY_AHEAD_SPEC.loader is not None
day_ahead = importlib.util.module_from_spec(DAY_AHEAD_SPEC)
DAY_AHEAD_SPEC.loader.exec_module(day_ahead)


class AddRealTimeForecastsTest(unittest.TestCase):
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

    def test_adjacent_real_time_regimes_are_distinct_and_transition_smoothly(self) -> None:
        stable_days = [
            date(2025, 6, 10),
            date(2025, 6, 30),
            date(2025, 7, 25),
            date(2025, 8, 25),
            date(2025, 9, 25),
            date(2025, 10, 20),
        ]
        price_biases = [
            forecasts.regime_parameters(day, "real_time_price")["bias"]
            for day in stable_days
        ]
        pv_biases = [
            forecasts.regime_parameters(day, "real_time_pv")["bias"]
            for day in stable_days
        ]

        for left, right in zip(price_biases, price_biases[1:]):
            self.assertGreater(abs(right - left), 18.0)
        for left, right in zip(pv_biases, pv_biases[1:]):
            self.assertGreater(abs(right - left), 0.010)

        a_bias = forecasts.regime_parameters(date(2025, 6, 20), "real_time_price")["bias"]
        b_bias = forecasts.regime_parameters(date(2025, 6, 25), "real_time_price")["bias"]
        transition_bias = forecasts.regime_parameters(date(2025, 6, 23), "real_time_price")["bias"]
        self.assertGreater(transition_bias, min(a_bias, b_bias))
        self.assertLess(transition_bias, max(a_bias, b_bias))

    def test_price_error_dispersion_is_smaller_than_day_ahead(self) -> None:
        timestamps = [
            datetime(2025, 8, day, hour, minute)
            for day in range(21, 29)
            for hour in range(0, 24)
            for minute in (0, 30)
        ]
        real_time_errors = [
            forecasts.price_forecast(50.0, timestamp) - 50.0 for timestamp in timestamps
        ]
        day_ahead_errors = [
            day_ahead.price_forecast(50.0, timestamp) - 50.0 for timestamp in timestamps
        ]
        real_time_dispersion = statistics.pstdev(real_time_errors)

        self.assertGreaterEqual(real_time_dispersion, 28.0)
        self.assertLessEqual(real_time_dispersion, 32.0)
        self.assertLess(
            real_time_dispersion,
            statistics.pstdev(day_ahead_errors),
        )

    def test_pv_error_dispersion_is_smaller_than_day_ahead(self) -> None:
        timestamps = [
            datetime(2025, 7, day, hour, minute)
            for day in range(1, 9)
            for hour in range(6, 19)
            for minute in (0, 30)
        ]
        real_time_errors = [
            forecasts.pv_forecast(0.5, timestamp) - 0.5 for timestamp in timestamps
        ]
        day_ahead_errors = [
            day_ahead.pv_forecast(0.5, timestamp) - 0.5 for timestamp in timestamps
        ]
        real_time_dispersion = statistics.pstdev(real_time_errors)

        self.assertGreaterEqual(real_time_dispersion, 0.012)
        self.assertLessEqual(real_time_dispersion, 0.018)
        self.assertLess(
            real_time_dispersion,
            statistics.pstdev(day_ahead_errors),
        )

    def test_pv_forecast_is_clipped_and_night_is_zero(self) -> None:
        night = forecasts.pv_forecast(0.0, datetime(2025, 7, 10, 0))
        high = forecasts.pv_forecast(0.98, datetime(2025, 7, 10, 14))

        self.assertEqual(night, 0.0)
        self.assertGreaterEqual(high, 0.0)
        self.assertLessEqual(high, forecasts.PV_FORECAST_MAX_CF)

    def test_append_or_replace_column_adds_forecast_as_last_column(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "sample.csv"
            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=["Time Stamp", "LBMP ($/MWHr)"])
                writer.writeheader()
                writer.writerow(
                    {"Time Stamp": "06/01/2025 00:00:00", "LBMP ($/MWHr)": "10"}
                )

            forecasts.append_or_replace_column(
                path,
                "LBMP ($/MWHr)",
                "LBMP_realtime_forecast ($/MWHr)",
                forecasts.parse_price_timestamp,
                forecasts.price_forecast,
            )

            with path.open(newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(reader.fieldnames[-1], "LBMP_realtime_forecast ($/MWHr)")
            self.assertEqual(len(rows), 1)
            self.assertIn("LBMP_realtime_forecast ($/MWHr)", rows[0])

    def test_iter_target_files_can_filter_price_only(self) -> None:
        root = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
        targets = list(forecasts.iter_target_files(root, kind_filter="price"))

        self.assertGreater(len(targets), 0)
        self.assertTrue(all(kind == "price" for kind, _path in targets))
        self.assertTrue(all("realtime" in path.name for _kind, path in targets))


if __name__ == "__main__":
    unittest.main()
