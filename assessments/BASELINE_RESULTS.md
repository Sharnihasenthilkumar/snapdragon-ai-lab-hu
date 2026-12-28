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

## Part A — Baseline Quiz Attempt (Recorded via `baseline_assessment.py`)

> **Provenance & Integrity Note:** The scores below were computed directly by [`assessments/baseline_assessment.py`](baseline_assessment.py) from responses submitted during the Week 1 review session (no answer keys are listed here). Personal confidence ratings, reflections, and terminal screenshot proof remain pending student completion.

- **Quiz Tool:** `python assessments/baseline_assessment.py`
- **Attempt Status:** Evaluated & recorded (screenshot proof still `Evidence to be attached`)
- **Timestamp:** `2026-12-29T00:03:35+05:30`
- **Execution Mode:** CPU CLI demo (Python standard library only; no NPU execution)
- **Saved Report Files (local, git-ignored):** `assessments/results/baseline_assessment_20261229_000335_233964.json` and `assessments/results/baseline_assessment_20261229_000335_233964.txt`
- **Evidence Screenshot:** _Evidence to be attached in `evidence/`_

| Section | Score | Out Of | Percentage | Status |
| --- | --- | --- | --- | --- |
| Hardware & Compute Basics | 3 | 3 | 100.00% | Recorded |
| OS & File Management | 3 | 3 | 100.00% | Recorded |
| Command-Line Basics | 3 | 3 | 100.00% | Recorded |
| Digital Safety Awareness | 3 | 3 | 100.00% | Recorded |
| AI Computing & Problem-Solving | 3 | 3 | 100.00% | Recorded |
| **Total** | **15** | **15** | **100.00%** | **Recorded** |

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
