"""Unit tests for the Snapdragon AI Lab Python Automation Lab script."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from sensor_analyzer import (
    analyze_log_file,
    analyze_sensor_csv,
    compute_numeric_stats,
    main,
    validate_log_line,
    validate_sensor_row,
)


class SensorAnalyzerTests(unittest.TestCase):
    def test_valid_sensor_row_normal(self) -> None:
        record, error = validate_sensor_row(
            {
                "timestamp": "2026-12-20 09:00:00",
                "sensor_id": "SIM-01",
                "temperature_c": "45.5",
                "power_w": "18.2",
                "status_note": "Normal sample",
            },
            line_number=2,
        )
        self.assertIsNone(error)
        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record["status"], "NORMAL")
        self.assertEqual(record["temperature_c"], 45.5)

    def test_valid_sensor_row_warning(self) -> None:
        record, error = validate_sensor_row(
            {
                "timestamp": "2026-12-20 09:15:00",
                "sensor_id": "SIM-02",
                "temperature_c": "76.0",
                "power_w": "40.0",
                "status_note": "Warm sample",
            },
            line_number=3,
        )
        self.assertIsNone(error)
        assert record is not None
        self.assertEqual(record["status"], "WARNING")

    def test_invalid_sensor_row_catches_multiple_errors(self) -> None:
        record, error = validate_sensor_row(
            {
                "timestamp": "invalid-date",
                "sensor_id": "",
                "temperature_c": "abc",
                "power_w": "-10",
            },
            line_number=4,
        )
        self.assertIsNone(record)
        self.assertIsNotNone(error)
        assert error is not None
        self.assertIn("Invalid timestamp format", error)
        self.assertIn("Missing sensor_id", error)
        self.assertIn("Non-numeric temperature", error)
        self.assertIn("outside allowed range", error)

    def test_compute_numeric_stats(self) -> None:
        self.assertIsNone(compute_numeric_stats([]))
        stats = compute_numeric_stats([10.0, 20.0, 30.0, 40.0])
        self.assertEqual(stats, {"min": 10.0, "max": 40.0, "mean": 25.0, "median": 25.0})

    def test_analyze_sensor_csv_handles_bad_and_good_rows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "test_sensors.csv"
            csv_path.write_text(
                "timestamp,sensor_id,temperature_c,power_w,status_note\n"
                "2026-12-20 10:00:00,SIM-1,50.0,20.0,ok\n"
                "2026-12-20 10:05:00,SIM-1,80.0,30.0,warm\n"
                "2026-12-20 10:10:00,SIM-1,not_a_number,10.0,bad\n",
                encoding="utf-8",
            )
            report = analyze_sensor_csv(csv_path)
            self.assertEqual(report["total_rows"], 3)
            self.assertEqual(report["valid_rows"], 2)
            self.assertEqual(report["invalid_rows"], 1)
            self.assertEqual(report["warning_count"], 1)
            self.assertEqual(report["temperature_stats_c"]["mean"], 65.0)

    def test_analyze_log_file_counts_levels_and_rejects_malformed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "test_logs.txt"
            log_path.write_text(
                "2026-12-20 10:00:00 | INFO | parser | Started\n"
                "2026-12-20 10:01:00 | WARN | parser | Threshold near\n"
                "2026-12-20 10:02:00 | ERROR | validator | Bad row\n"
                "2026-12-20 10:03:00 | TRACE | parser | Unsupported level\n"
                "not pipe separated\n",
                encoding="utf-8",
            )
            report = analyze_log_file(log_path)
            self.assertEqual(report["total_lines"], 5)
            self.assertEqual(report["valid_lines"], 3)
            self.assertEqual(report["invalid_lines"], 2)
            self.assertEqual(report["level_counts"], {"INFO": 1, "WARN": 1, "ERROR": 1})
            self.assertEqual(report["top_module"], "parser")

    def test_validate_log_line_missing_message(self) -> None:
        entry, error = validate_log_line("2026-12-20 10:00:00 | INFO | mod | ", line_number=1)
        self.assertIsNone(entry)
        self.assertIsNotNone(error)
        assert error is not None
        self.assertIn("Missing log message", error)

    def test_main_returns_nonzero_for_missing_file(self) -> None:
        exit_code = main(
            [
                "--sensor-file",
                "does_not_exist_12345.csv",
                "--no-export",
            ]
        )
        self.assertEqual(exit_code, 1)


if __name__ == "__main__":
    unittest.main()
