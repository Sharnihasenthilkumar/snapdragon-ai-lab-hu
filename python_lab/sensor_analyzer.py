"""
Snapdragon AI Lab - Challenge #81 (Python Automation Lab)
==========================================================
A beginner-friendly Python script that reads SIMULATED sensor CSV data
and SIMULATED system log files, validates every entry, computes basic
statistics, handles errors safely, and outputs a clear report.

IMPORTANT:
- Uses sample data ONLY.
- Does NOT access real devices, hardware sensors, networks, or sensitive logs.
- Uses ONLY the Python standard library (no pip packages required).
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Validation limits for simulated readings (educational thresholds)
MIN_TEMP_C = -40.0
MAX_TEMP_C = 125.0
TEMP_WARNING_C = 75.0
MIN_POWER_W = 0.0
MAX_POWER_W = 200.0
ALLOWED_LOG_LEVELS = {"INFO", "WARN", "ERROR"}
REQUIRED_CSV_COLUMNS = ("timestamp", "sensor_id", "temperature_c", "power_w")

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_SENSOR_FILE = BASE_DIR / "data" / "sample_sensor_data.csv"
DEFAULT_LOG_FILE = BASE_DIR / "data" / "sample_system_logs.txt"
DEFAULT_OUTPUT_DIR = BASE_DIR / "output"


def parse_timestamp(raw_value: str) -> bool:
    """Return True if raw_value matches 'YYYY-MM-DD HH:MM:SS'."""
    try:
        datetime.strptime(raw_value.strip(), "%Y-%m-%d %H:%M:%S")
        return True
    except ValueError:
        return False


def validate_sensor_row(row: dict[str, Any], line_number: int) -> tuple[dict[str, Any] | None, str | None]:
    """Validate one CSV sensor row. Returns (clean_record, error_message)."""
    errors: list[str] = []

    timestamp = (row.get("timestamp") or "").strip()
    sensor_id = (row.get("sensor_id") or "").strip()
    temp_raw = (row.get("temperature_c") or "").strip()
    power_raw = (row.get("power_w") or "").strip()
    note = (row.get("status_note") or "").strip()

    if not timestamp:
        errors.append("Missing timestamp")
    elif not parse_timestamp(timestamp):
        errors.append(f"Invalid timestamp format ('{timestamp}')")

    if not sensor_id:
        errors.append("Missing sensor_id")

    temp_val: float | None = None
    if not temp_raw:
        errors.append("Missing temperature_c")
    else:
        try:
            temp_val = float(temp_raw)
            if not (MIN_TEMP_C <= temp_val <= MAX_TEMP_C):
                errors.append(
                    f"Temperature {temp_val} C outside allowed range ({MIN_TEMP_C} to {MAX_TEMP_C} C)"
                )
        except ValueError:
            errors.append(f"Non-numeric temperature ('{temp_raw}')")

    power_val: float | None = None
    if not power_raw:
        errors.append("Missing power_w")
    else:
        try:
            power_val = float(power_raw)
            if not (MIN_POWER_W <= power_val <= MAX_POWER_W):
                errors.append(
                    f"Power {power_val} W outside allowed range ({MIN_POWER_W} to {MAX_POWER_W} W)"
                )
        except ValueError:
            errors.append(f"Non-numeric power ('{power_raw}')")

    if errors or temp_val is None or power_val is None:
        return None, "; ".join(errors)

    status = "WARNING" if temp_val >= TEMP_WARNING_C else "NORMAL"
    return {
        "line": line_number,
        "timestamp": timestamp,
        "sensor_id": sensor_id,
        "temperature_c": round(temp_val, 2),
        "power_w": round(power_val, 2),
        "status": status,
        "status_note": note or "Sample reading",
    }, None


def compute_numeric_stats(values: list[float]) -> dict[str, float] | None:
    """Compute min, max, mean, and median for a non-empty list of floats."""
    if not values:
        return None
    return {
        "min": round(min(values), 2),
        "max": round(max(values), 2),
        "mean": round(statistics.mean(values), 2),
        "median": round(statistics.median(values), 2),
    }


def analyze_sensor_csv(file_path: Path) -> dict[str, Any]:
    """Read, validate, and summarize a simulated sensor CSV file safely."""
    if not file_path.exists():
        raise FileNotFoundError(f"Sensor sample file not found: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Expected a file path, got: {file_path}")

    valid_records: list[dict[str, Any]] = []
    invalid_records: list[dict[str, Any]] = []

    with file_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing a header row.")

        missing_cols = [col for col in REQUIRED_CSV_COLUMNS if col not in reader.fieldnames]
        if missing_cols:
            raise ValueError(f"CSV is missing required column(s): {', '.join(missing_cols)}")

        for line_number, row in enumerate(reader, start=2):
            # Skip completely blank lines safely
            if not any((val or "").strip() for val in row.values() if isinstance(val, str)):
                continue

            record, error = validate_sensor_row(row, line_number)
            if error is not None or record is None:
                invalid_records.append(
                    {
                        "line": line_number,
                        "raw": {key: (row.get(key) or "").strip() for key in REQUIRED_CSV_COLUMNS},
                        "reason": error or "Unknown validation error",
                    }
                )
            else:
                valid_records.append(record)

    temperatures = [item["temperature_c"] for item in valid_records]
    powers = [item["power_w"] for item in valid_records]
    warning_count = sum(1 for item in valid_records if item["status"] == "WARNING")

    return {
        "source_file": file_path.name,
        "data_notice": "SIMULATED SAMPLE DATA ONLY - Not from real Snapdragon hardware",
        "total_rows": len(valid_records) + len(invalid_records),
        "valid_rows": len(valid_records),
        "invalid_rows": len(invalid_records),
        "warning_count": warning_count,
        "warning_threshold_c": TEMP_WARNING_C,
        "temperature_stats_c": compute_numeric_stats(temperatures),
        "power_stats_w": compute_numeric_stats(powers),
        "valid_records": valid_records,
        "invalid_records": invalid_records,
    }


def validate_log_line(raw_line: str, line_number: int) -> tuple[dict[str, Any] | None, str | None]:
    """Validate one pipe-delimited sample log line."""
    parts = [part.strip() for part in raw_line.split("|")]
    if len(parts) != 4:
        return None, "Expected 4 pipe-separated fields: timestamp | level | module | message"

    timestamp, level, module, message = parts
    errors: list[str] = []

    if not parse_timestamp(timestamp):
        errors.append(f"Invalid timestamp format ('{timestamp}')")
    if level.upper() not in ALLOWED_LOG_LEVELS:
        errors.append(f"Unsupported log level ('{level}'). Allowed: INFO, WARN, ERROR")
    if not module:
        errors.append("Missing module name")
    if not message:
        errors.append("Missing log message")

    if errors:
        return None, "; ".join(errors)

    return {
        "line": line_number,
        "timestamp": timestamp,
        "level": level.upper(),
        "module": module,
        "message": message,
    }, None


def analyze_log_file(file_path: Path) -> dict[str, Any]:
    """Read, validate, and summarize a simulated system log file safely."""
    if not file_path.exists():
        raise FileNotFoundError(f"Log sample file not found: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Expected a file path, got: {file_path}")

    valid_entries: list[dict[str, Any]] = []
    invalid_entries: list[dict[str, Any]] = []

    with file_path.open("r", encoding="utf-8") as log_file:
        for line_number, raw_line in enumerate(log_file, start=1):
            stripped = raw_line.strip()
            if not stripped:
                continue

            entry, error = validate_log_line(stripped, line_number)
            if error is not None or entry is None:
                invalid_entries.append(
                    {
                        "line": line_number,
                        "raw": stripped,
                        "reason": error or "Malformed log entry",
                    }
                )
            else:
                valid_entries.append(entry)

    level_counts = Counter(entry["level"] for entry in valid_entries)
    module_counts = Counter(entry["module"] for entry in valid_entries)
    top_module = module_counts.most_common(1)[0][0] if module_counts else None

    return {
        "source_file": file_path.name,
        "data_notice": "SIMULATED SAMPLE LOGS ONLY - No real device or user data",
        "total_lines": len(valid_entries) + len(invalid_entries),
        "valid_lines": len(valid_entries),
        "invalid_lines": len(invalid_entries),
        "level_counts": {
            "INFO": level_counts.get("INFO", 0),
            "WARN": level_counts.get("WARN", 0),
            "ERROR": level_counts.get("ERROR", 0),
        },
        "top_module": top_module,
        "valid_entries": valid_entries,
        "invalid_entries": invalid_entries,
    }


def print_sensor_report(report: dict[str, Any]) -> None:
    """Print a clean, readable sensor analysis summary to the terminal."""
    print("\n" + "=" * 64)
    print("  SNAPDRAGON AI LAB - SAMPLE SENSOR CSV REPORT")
    print("=" * 64)
    print(f"Notice        : {report['data_notice']}")
    print(f"Source file   : {report['source_file']}")
    print(f"Total rows    : {report['total_rows']}")
    print(f"Valid rows    : {report['valid_rows']}")
    print(f"Invalid rows  : {report['invalid_rows']}")
    print(f"High-temp (>= {report['warning_threshold_c']} C) warnings: {report['warning_count']}")

    temp_stats = report["temperature_stats_c"]
    power_stats = report["power_stats_w"]

    if temp_stats:
        print(
            f"\nTemperature (C): min={temp_stats['min']}, "
            f"max={temp_stats['max']}, mean={temp_stats['mean']}, "
            f"median={temp_stats['median']}"
        )
    else:
        print("\nTemperature (C): no valid readings available")

    if power_stats:
        print(
            f"Power (W)      : min={power_stats['min']}, "
            f"max={power_stats['max']}, mean={power_stats['mean']}, "
            f"median={power_stats['median']}"
        )
    else:
        print("Power (W)      : no valid readings available")

    if report["invalid_records"]:
        print("\nRejected Rows (Handled Safely):")
        for bad in report["invalid_records"]:
            print(f"  - Line {bad['line']}: {bad['reason']}")


def print_log_report(report: dict[str, Any]) -> None:
    """Print a clean, readable log analysis summary to the terminal."""
    counts = report["level_counts"]
    print("\n" + "=" * 64)
    print("  SNAPDRAGON AI LAB - SAMPLE SYSTEM LOG REPORT")
    print("=" * 64)
    print(f"Notice        : {report['data_notice']}")
    print(f"Source file   : {report['source_file']}")
    print(f"Total lines   : {report['total_lines']}")
    print(f"Valid lines   : {report['valid_lines']}")
    print(f"Invalid lines : {report['invalid_lines']}")
    print(f"Counts        : INFO={counts['INFO']}, WARN={counts['WARN']}, ERROR={counts['ERROR']}")
    print(f"Top module    : {report['top_module'] or 'N/A'}")

    if report["invalid_entries"]:
        print("\nRejected Log Lines (Handled Safely):")
        for bad in report["invalid_entries"]:
            print(f"  - Line {bad['line']}: {bad['reason']}")


def export_reports(sensor_report: dict[str, Any], log_report: dict[str, Any], output_dir: Path) -> None:
    """Save combined analysis results as JSON and browser-ready JS."""
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "disclaimer": (
            "Generated from simulated sample files for educational demonstration only. "
            "No real Snapdragon hardware benchmarking or live device monitoring was performed."
        ),
        "sensor_report": sensor_report,
        "log_report": log_report,
    }

    json_path = output_dir / "analysis_report.json"
    json_text = json.dumps(payload, indent=2)
    json_path.write_text(json_text, encoding="utf-8")

    # Writing a tiny JS wrapper lets index.html load the exact Python output
    # even when opened directly from disk (file://) without running a web server.
    js_path = output_dir / "analysis_report.js"
    js_path.write_text(
        "// Auto-generated by python_lab/sensor_analyzer.py\n"
        "// Do not edit manually; re-run the Python script to refresh.\n"
        f"window.SNAPDRAGON_LAB_REPORT = {json_text};\n",
        encoding="utf-8",
    )

    print("\n" + "-" * 64)
    print(f"Saved JSON report : {json_path}")
    print(f"Saved JS preview  : {js_path}")
    print("-" * 64 + "\n")


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze simulated sensor CSV and system log files safely."
    )
    parser.add_argument(
        "--sensor-file",
        type=Path,
        default=DEFAULT_SENSOR_FILE,
        help="Path to sample sensor CSV file.",
    )
    parser.add_argument(
        "--log-file",
        type=Path,
        default=DEFAULT_LOG_FILE,
        help="Path to sample log text file.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory where JSON/JS preview reports are saved.",
    )
    parser.add_argument(
        "--no-export",
        action="store_true",
        help="Print terminal summary without writing report files.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    try:
        sensor_report = analyze_sensor_csv(args.sensor_file)
        log_report = analyze_log_file(args.log_file)
    except (FileNotFoundError, PermissionError, UnicodeDecodeError, ValueError) as exc:
        print(f"\n[ERROR] Could not complete analysis safely: {exc}", file=sys.stderr)
        return 1

    print_sensor_report(sensor_report)
    print_log_report(log_report)

    if not args.no_export:
        try:
            export_reports(sensor_report, log_report, args.output_dir)
        except OSError as exc:
            print(f"\n[ERROR] Failed to write output report files: {exc}", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
