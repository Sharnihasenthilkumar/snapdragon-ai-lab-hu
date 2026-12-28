# Baseline Results — Week 1 (Challenge #81)

**Student:** Sharniha S (`7376252AL214`)  
**Department:** B.Tech Artificial Intelligence and Machine Learning, 2nd Year  
**Challenge:** #81 — Snapdragon AI Lab Build & Present Challenge 2026 (Qualcomm)  
**Domain:** Domain 3 — Emerging Technologies  
**Week 1 Period:** 20 December 2026 to 26 December 2026  
**Submission Date:** 28 December 2026  

---

## Transparency & Hardware Notice

| Mode | Status |
| --- | --- |
| **CPU Demo** | Python CLI scripts (`assessments/baseline_assessment.py`, `python_lab/sensor_analyzer.py`) execute on local CPU using Python standard library only. |
| **Simulation** | `data/sample_sensor_data.csv` and `data/sample_system_logs.txt` contain synthetic sample records for learning only. |
| **Planned NPU Integration** | Future exploration only if approved Snapdragon hardware and runtime/SDK become available. |
| **Measured NPU Execution** | **None.** No Snapdragon NPU hardware or execution provider has been verified or benchmarked. |

---

## Part A — Student Baseline Quiz Attempt (Pending student completion)

> **Integrity Notice:** No student quiz score is recorded here yet. Run [`assessments/baseline_assessment.py`](baseline_assessment.py) yourself and replace the placeholders below with your genuine output from the generated JSON/TXT report.

- **Quiz Tool:** `python assessments/baseline_assessment.py`
- **Attempt Status:** Pending student completion
- **Timestamp:** _Pending student completion_
- **Saved Report Files (local, git-ignored):** `assessments/results/baseline_assessment_<timestamp>.json` and `.txt`
- **Evidence Screenshot:** _Evidence to be attached in `evidence/`_

| Section | Score | Out Of | Percentage | Status |
| --- | --- | --- | --- | --- |
| Hardware & Compute Basics | _Pending_ | 3 | _Pending_ | Pending student completion |
| OS & File Management | _Pending_ | 3 | _Pending_ | Pending student completion |
| Command-Line Basics | _Pending_ | 3 | _Pending_ | Pending student completion |
| Digital Safety Awareness | _Pending_ | 3 | _Pending_ | Pending student completion |
| AI Computing & Problem-Solving | _Pending_ | 3 | _Pending_ | Pending student completion |
| **Total** | **_Pending_** | **15** | **_Pending_** | **Pending student completion** |

**Personal Takeaways (Sharniha S):**  
_Pending student completion — list the 1–2 strongest areas and 1–2 areas to revise in Week 2._

---

## Part B — Verified Technical & Repository Baseline (28 December 2026)

These checks reflect **actual, automated tool and repository verifications** executed on this workspace. They are **not** student quiz scores or hardware benchmarks.

| Check | Command / Inspection | Outcome | Status |
| --- | --- | --- | --- |
| Python runtime | `python --version` | `Python 3.13.7` (meets 3.9+ stdlib-only requirement) | Verified |
| Git CLI | `git --version` | `git version 2.55.0.windows.5` | Verified |
| Git remote & branch | `git remote -v` / `git branch -a` | Branch `main` tracking `origin` (`https://github.com/Sharnihasenthilkumar/snapdragon-ai-lab-hu.git`) | Verified |
| `.gitignore` coverage | Secret/cache/private file rules | Covers `__pycache__/`, `*.py[cod]`, `.venv/`, `.env`, `*.key`, `*.pem`, `*token*`, `*password*`, `assessments/results/*.json`, `assessments/results/*.txt` | Verified |
| Python lab CPU demo | `python python_lab/sensor_analyzer.py --no-export` | Exit code `0`; 14 sensor rows (9 valid, 5 invalid safely rejected, 2 warnings ≥ 75.0 °C); 11 log lines (9 valid, 2 malformed rejected) | Verified |
| Existing lab unit tests | `python -m unittest discover -s python_lab -v` | `8 / 8` passing | Verified |
| Baseline quiz CLI | `python -m py_compile` & automated test suite | Validated 15-question bank, invalid input rejection, scoring math, JSON/TXT export, and non-overwrite reruns (using temp directory) | Verified |

---

## How to Record Your Real Result

1. Run the quiz from the repository root:
   ```powershell
   python assessments/baseline_assessment.py
   ```
2. Complete all 15 questions honestly (inputs are validated; reruns automatically save timestamped files without overwriting previous attempts).
3. Copy your real section scores, total score, percentage, and timestamp into **Part A** above.
4. Capture a genuine screenshot of the terminal summary (without exposing passwords/tokens/private info) and save it in [`evidence/`](../evidence/README.md).
