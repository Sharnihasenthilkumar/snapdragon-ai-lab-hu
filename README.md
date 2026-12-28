# Snapdragon AI Lab — Computing & Digital Safety Learning Hub

Educational web application and Python automation demonstration created for **Qualcomm's Snapdragon AI Lab Build & Present Challenge 2026 (Challenge #81)** under **Domain 3 – Emerging Technologies**.

## Student & Week 1 Submission Details

| Field | Details |
| --- | --- |
| **Student Name** | Sharniha S |
| **Register Number** | 7376252AL214 |
| **Department / Year / Section** | B.Tech Artificial Intelligence and Machine Learning, 2nd Year |
| **Challenge** | #81 — Snapdragon AI Lab Build & Present Challenge 2026 (Qualcomm) |
| **Domain** | Domain 3 — Emerging Technologies |
| **Week Number** | 1 |
| **Week Starting Date** | 20 December 2026 |
| **Week Ending Date** | 26 December 2026 |
| **Submission Date** | 28 December 2026 |

**Key Week 1 Documents:**
- [`docs/PROJECT_LOG.md`](docs/PROJECT_LOG.md) — Canonical 5-day Week 1 learning plan, project log, and technical baseline checks.
- [`docs/WEEK_1_PROGRESS_REPORT.md`](docs/WEEK_1_PROGRESS_REPORT.md) — Weekly student progress report following the BIT Open Hiring Challenges template (with evidence slots and declaration).
- [`assessments/baseline_assessment.py`](assessments/baseline_assessment.py) — 15-question Python CLI baseline quiz *(answer keys are not published in this README)*.
- [`assessments/BASELINE_RESULTS.md`](assessments/BASELINE_RESULTS.md) — Verified technical baseline checks and template for Sharniha S's real quiz result.
- [`evidence/README.md`](evidence/README.md) — Directory reserved for genuine screenshots and proof files.

> **Execution Mode Notice:** All Python scripts run as **CPU demos** using synthetic **simulated** data where applicable. Snapdragon NPU exploration is **planned only** if approved hardware and runtime/SDK become available. **No measured NPU execution or hardware benchmark is claimed.**

---

## Project Overview

This beginner-friendly project brings together the core concepts practiced across a three-week learning challenge in one clean, responsive web application:

1. **Computing Fundamentals** — hardware, CPU/GPU/NPU concepts, RAM vs. storage, operating systems, file management, local vs. cloud computing, and safe command-line basics.
2. **Digital Safety & Responsible AI** — password safety (without collecting passwords), MFA, phishing awareness, safe software installation, data privacy, responsible AI usage, and academic integrity.
3. **Networking Fundamentals** — IP addresses, DNS, ports, HTTP vs. HTTPS, client-server communication, and an interactive SVG request/response diagram.
4. **Python Automation Lab** — a standard-library Python script that reads simulated sensor CSV data and simulated system logs, validates input, handles errors safely, computes summary statistics, and displays the output in both the terminal and the web hub.
5. **Learning Progress Tracker** — a 3-week checklist starting honestly at `0 / 15` (unchecked) that saves your real progress locally in your browser (`localStorage`).

> **Transparency & Safety Notice:** This project uses **simulated sample data only**. It does **not** collect passwords or personal information, does **not** access real hardware/devices/networks, does **not** fabricate assessment scores or completed milestones, and does **not** claim hardware benchmarking on Snapdragon devices.

---

## Objectives

- Explain foundational computing, digital safety, and networking concepts in simple language with everyday examples.
- Demonstrate safe, beginner-friendly Python scripting with input validation, statistics, and error handling.
- Document a realistic three-week learning workflow ready for presentation and GitHub version control.
- Use clean, readable **HTML5, CSS3, JavaScript, and Python** with zero unnecessary frameworks or external packages.

---

## Features

- **Home Dashboard:** Challenge #81 and Qualcomm overview, tech stack summary, live tracker count, and three clickable weekly milestone cards.
- **Computing Fundamentals:** Conceptual cards, CPU/GPU/NPU comparison table, Local vs. Cloud comparison, and an interactive **Windows PowerShell / Linux & macOS** command-line cheat sheet with copy buttons.
- **Digital Safety Section:** Privacy-first guarantee banner, 7 safety cards, a **pre-built sample password pattern explorer** (zero password input boxes!), and an interactive **phishing red-flag email inspector**.
- **Networking Fundamentals:** IP/DNS/Ports/HTTP vs. HTTPS guides plus a 5-step interactive **Client → DNS → Server SVG diagram**.
- **Python Automation Lab:** Displays the real generated report from `python_lab/sensor_analyzer.py` (sensor CSV tab + system log tab) and includes a local browser CSV validation mirror for live experimentation.
- **Learning Progress Tracker:** Exact Week 1, Week 2, and Week 3 milestones (15 items total), starting unchecked at `0 / 15`, with per-week local reflection notes, `.txt` export, and reset controls.

---

## Technologies Used

- **HTML5** — semantic structure and accessible controls
- **CSS3** — responsive Flexbox/Grid layout with a dark navy, white, and green Snapdragon-inspired theme
- **JavaScript (Vanilla ES6+)** — tabs, copy buttons, interactive diagrams, safe browser validation mirror, and `localStorage` tracker
- **Python 3.9+ (Standard Library Only)** — `argparse`, `csv`, `json`, `statistics`, `collections`, `datetime`, `pathlib`, `unittest`
- **Git & GitHub** — version control and repository hosting

---

## Project Folder Structure

```text
snapdragon-ai-lab-hub/
├── index.html                        # Main educational web application
├── css/
│   └── styles.css                    # Navy, white & green responsive styling
├── js/
│   └── app.js                        # Interactivity, SVG diagram, report viewer & tracker
├── python_lab/
│   ├── sensor_analyzer.py            # Reads simulated CSV/logs, validates, computes stats
│   └── test_sensor_analyzer.py       # Unit tests using Python's unittest module
├── data/
│   ├── sample_sensor_data.csv        # Simulated sensor readings (with invalid test rows)
│   └── sample_system_logs.txt        # Simulated log lines (with malformed test lines)
├── output/
│   ├── analysis_report.json          # Structured JSON report generated by Python
│   └── analysis_report.js            # JS wrapper so index.html works over file:// too
├── assessments/
│   ├── baseline_assessment.py        # 15-question CLI quiz (CPU demo, stdlib only)
│   ├── test_baseline_assessment.py   # Automated tests for quiz logic & safe saving
│   └── BASELINE_RESULTS.md           # Technical baseline + pending student result template
├── evidence/
│   └── README.md                     # Folder for genuine screenshots & proofs
├── docs/
│   ├── PROJECT_LOG.md                # Canonical Week 1–3 project log & 5-day plan
│   ├── WEEK_1_PROGRESS_REPORT.md     # Weekly student progress report (10 sections)
│   └── week2_network_worksheet.md    # Blank Week 2 networking worksheet template
├── .gitignore                        # Ignores caches, virtualenvs, local results & secrets
├── requirements.txt                  # Documents standard-library-only setup
├── project_log.md                    # Pointer to docs/PROJECT_LOG.md
└── README.md                         # Project documentation
```

---

## Installation Instructions

1. **Install Python 3.9 or newer** from [python.org](https://www.python.org/downloads/) (make sure to check *"Add Python to PATH"* on Windows).
2. **Verify Python works** in your terminal:
   ```bash
   python --version
   ```
   *(On macOS/Linux you may need `python3 --version`.)*
3. **No `pip install` packages are required.** All Python features use built-in standard library modules (see `requirements.txt`).
4. **Clone or open** the project folder in VS Code or any code editor.

---

## How to Run the Application

### Option 1: Run the Week 1 Baseline Assessment CLI Quiz
From the repository root (`snapdragon-ai-lab-hub/`):

```bash
python assessments/baseline_assessment.py
```

This runs a 15-question multiple-choice quiz (3 questions each across Hardware & Compute Basics, OS & File Management, Command-Line Basics, Digital Safety Awareness, and AI Computing & Problem-Solving), validates inputs, calculates total and per-section scores with percentages and a timestamp, and saves unique timestamped JSON and TXT reports inside `assessments/results/` without overwriting earlier runs.

Useful optional flags:
```bash
# Run without writing JSON/TXT files
python assessments/baseline_assessment.py --no-save

# Save under a custom prefix (auto-suffixes instead of overwriting; add --ask-overwrite to prompt)
python assessments/baseline_assessment.py --prefix week1_attempt1
```

Run the quiz automated tests:
```bash
python -m unittest discover -s assessments -v
```

### Option 2: Run the Python Automation Lab Script
From the project root (`snapdragon-ai-lab-hub/`):

```bash
python python_lab/sensor_analyzer.py
```

This prints the formatted sensor CSV and system log analysis in your terminal and refreshes `output/analysis_report.json` and `output/analysis_report.js`.

Optional flags:
```bash
# Print results without writing output files
python python_lab/sensor_analyzer.py --no-export

# Analyze custom sample CSV / log files
python python_lab/sensor_analyzer.py --sensor-file data/sample_sensor_data.csv --log-file data/sample_system_logs.txt
```

### Run the Python Unit Tests
```bash
python -m unittest discover -s python_lab -v
```

### Option 3: Open the Web Application
- **Recommended (Local Web Server):**
  ```bash
  python -m http.server 8000
  ```
  Then visit `http://localhost:8000` in your browser. Press `Ctrl+C` in the terminal to stop the server.
- **Direct Open:** Double-click `index.html`. Because the Python script also exports `output/analysis_report.js`, the Python output preview works even without a local server.

---

## Python Script Explanation (`python_lab/sensor_analyzer.py`)

| Function | Purpose |
| --- | --- |
| `parse_timestamp()` | Checks that timestamps follow the exact `YYYY-MM-DD HH:MM:SS` format. |
| `validate_sensor_row()` | Verifies required columns (`timestamp`, `sensor_id`, `temperature_c`, `power_w`), numeric parsing, and safe educational ranges (`-40` to `125 °C`, `0` to `200 W`). |
| `compute_numeric_stats()` | Computes `min`, `max`, `mean`, and `median` using Python's `statistics` module, rounded to 2 decimal places. |
| `analyze_sensor_csv()` | Reads CSV safely, skips blank lines, separates valid vs. invalid rows, and counts readings at or above `75.0 °C`. |
| `validate_log_line()` | Checks pipe-delimited log format (`timestamp | level | module | message`) and allows only `INFO`, `WARN`, or `ERROR`. |
| `analyze_log_file()` | Counts log levels (`Counter`), identifies the most active module, and records malformed lines safely. |
| `export_reports()` | Saves `output/analysis_report.json` and `output/analysis_report.js` so the web hub shows real script output. |
| `main()` | Handles CLI flags and catches expected errors (`FileNotFoundError`, `ValueError`, `UnicodeDecodeError`, `PermissionError`) with friendly messages instead of crashing. |

---

## Limitations

- **Simulated data only:** The CSV and log files contain synthetic sample rows created for learning; they do not represent real Snapdragon device telemetry or benchmarks.
- **Browser-local progress:** Checked milestones and weekly notes are stored only in the current browser's `localStorage` (not synced to a database or account).
- **Static educational frontend:** The browser validation playground mirrors the Python rules in JavaScript for instant interaction; it does not execute Python directly inside the browser.
- **No backend authentication:** Intentionally omitted so no passwords or personal data are collected.

---

## Future Improvements

- Add downloadable CSV export of cleaned valid sensor rows from the Python script.
- Add simple matplotlib or SVG charts generated directly from validated sensor data.
- Expand Week 2 with additional safe, offline networking mini-quizzes.
- Add GitHub Actions to run `python -m unittest` automatically on every push.
- If real approved hardware becomes available in a future lab phase, document verified measurements separately with exact methodology and environment details.

---

## Pushing This Project to GitHub

```bash
cd snapdragon-ai-lab-hub
git init
git add .
git commit -m "Initial commit: Snapdragon AI Lab Challenge #81 Learning Hub"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

Replace `<your-username>` and `<your-repo-name>` with your actual GitHub repository details.
