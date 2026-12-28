# BIT Open Hiring Challenges — Weekly Student Progress Report (Week 1)

## 1. Student and Reporting Details

| Field | Details |
| --- | --- |
| **Student Name** | Sharniha S |
| **Register Number** | 7376252AL214 |
| **Department / Year** | B.Tech Artificial Intelligence and Machine Learning, 2nd Year |
| **Organizer** | Qualcomm |
| **Report Week** | Week 1 |
| **Week Period** | 20 December 2026 to 26 December 2026 |
| **Submission Date** | 28 December 2026 |
| **GitHub Repository** | https://github.com/Sharnihasenthilkumar/snapdragon-ai-lab-hu |

---

## 2. Domain

**Domain 3 — Emerging Technologies**

---

## 3. Challenge Name and Description

- **Challenge:** #81 — Snapdragon AI Lab Build & Present Challenge 2026
- **Organizer:** Qualcomm
- **Description:** Build foundational computing, digital safety, networking, and Python automation habits while maintaining an honest, evidence-backed engineering log and learning hub suitable for presentation and version control.
- **Week 1 Mandatory Task:** Create a project log and record baseline results. Expected evidence: learning report with supporting proofs.

---

## 4. Work / Task Summary for Week 1

| Day | Planned Task | Current Status | Notes |
| --- | --- | --- | --- |
| **Day 1** | Complete baseline assessment in computing and digital safety. | Quiz evaluated & recorded; screenshot proof pending | 15-question CLI quiz evaluated via [`assessments/baseline_assessment.py`](../assessments/baseline_assessment.py) on `2026-12-29T00:03:35+05:30`: **15 / 15 (100.00%)** (`3/3` per section). Details in [`assessments/BASELINE_RESULTS.md`](../assessments/BASELINE_RESULTS.md). |
| **Day 2** | Install approved tools and review lab safety rules. | Tool setup verified; safety sign-off pending student completion | `Python 3.13.7` and `git version 2.55.0.windows.5` verified; `.gitignore` hardened; personal safety review pending. |
| **Day 3** | Learn computer hardware, operating system, and file basics. | Pending student completion | Educational modules are present in `index.html`; student reading and personal notes pending. |
| **Day 4** | Practise command-line and file navigation. | Pending student completion | Safe PowerShell/CLI practice and screenshot proof pending student completion. |
| **Day 5** | Create project log and record baseline results. | Structure & factual technical baseline completed; final student review pending | [`docs/PROJECT_LOG.md`](PROJECT_LOG.md), [`assessments/BASELINE_RESULTS.md`](../assessments/BASELINE_RESULTS.md), and this report created without fabricating scores or proofs. |

---

## 5. Tools / Technologies Used

- **Python `3.13.7` (Standard Library Only):** `argparse`, `dataclasses`, `datetime`, `json`, `pathlib`, `sys`, `unittest`, `tempfile` (zero third-party packages required)
- **Git `2.55.0.windows.5` & GitHub:** Version control and repository hosting (`main` branch)
- **Markdown:** Documentation, project log, baseline report, and progress report
- **Existing Web Learning Hub (preserved):** HTML5, CSS3, Vanilla JavaScript (no external CDNs/trackers)
- **Execution Mode Clarification:**
  - **CPU Demo:** All Python scripts run locally on CPU.
  - **Simulation:** Sample CSV and system log files use synthetic data only.
  - **Planned NPU Integration:** Future exploration only if approved hardware and runtime/SDK are available.
  - **Measured NPU Execution:** **None.** No Snapdragon NPU hardware or execution provider has been verified or benchmarked.

---

## 6. Output / Progress Achieved

### Completed & Verified Technical Outputs
- Preserved all existing project files (web hub, `python_lab/`, `data/`, `output/`, `docs/week2_network_worksheet.md`).
- Created canonical [`docs/PROJECT_LOG.md`](PROJECT_LOG.md) organized around the 5-day Week 1 plan and honest Week 2/3 tracking tables (with root [`project_log.md`](../project_log.md) retained as a pointer).
- Built [`assessments/baseline_assessment.py`](../assessments/baseline_assessment.py): 15-question standard-library CLI quiz (3 questions each across Hardware & Compute Basics, OS & File Management, Command-Line Basics, Digital Safety Awareness, and AI Computing & Problem-Solving) with input validation, feedback, total/section scoring, percentage, timestamp, and non-overwriting timestamped JSON/TXT saving.
- Created [`assessments/BASELINE_RESULTS.md`](../assessments/BASELINE_RESULTS.md) separating verified technical baseline checks from the pending student quiz attempt.
- Hardened [`.gitignore`](../.gitignore) for virtual environments, caches, generated private/local quiz outputs, and secret patterns.
- Created [`evidence/README.md`](../evidence/README.md) documenting genuine proof slots without fabricating screenshots.
- Evaluated the 15-question Week 1 baseline quiz on `2026-12-29T00:03:35+05:30` (CPU CLI demo, stdlib only): **15 / 15 (100.00%)** — `3/3` in each of Hardware & Compute Basics, OS & File Management, Command-Line Basics, Digital Safety Awareness, and AI Computing & Problem-Solving. Local JSON/TXT reports saved to git-ignored `assessments/results/baseline_assessment_20261229_000335_233964.*`.
- Automated checks executed and passed (see test summary in `assessments/BASELINE_RESULTS.md` and final validation output).

### Items Still Pending Student Completion
- Reviewing Day 2 lab safety rules, Day 3 hardware/OS concepts, and Day 4 command-line practice, then completing self-assessment confidence ratings and personal reflections in [`docs/PROJECT_LOG.md`](PROJECT_LOG.md) and this report.
- Capturing and attaching genuine screenshots/proofs in [`evidence/`](../evidence/README.md).
- Signing and dating the Student Declaration below.

---

## 7. Challenges Faced / Learning Gained

### Technical & Process Observations Verified During Setup
- **Repository alignment:** The existing repository already placed `project_log.md` at the root alongside the web hub and `python_lab/`. Preserving existing work while introducing `docs/PROJECT_LOG.md` avoided breaking earlier history or references.
- **Safe rerun design:** Saving quiz results with microsecond-timestamped filenames (plus collision-safe suffixes and optional `--ask-overwrite`) ensures rerunning the assessment never silently overwrites previous baseline attempts.
- **Honest reporting:** Separating CPU demos and synthetic simulations from planned or measured Snapdragon NPU execution prevents unsupported hardware claims.

### Personal Reflection (Pending student completion)
_Sharniha S: write 3–5 honest sentences describing what challenges you faced during Week 1 and what key concepts you learned._

---

## 8. Next Week's Planned Work (Week 2 — Networking Fundamentals)

- Complete [`docs/week2_network_worksheet.md`](week2_network_worksheet.md).
- Study IP addresses, DNS, ports, HTTP vs. HTTPS, and client–server request/response flow using safe documentation examples and the interactive SVG diagram in `index.html`.
- Perform only approved offline/classroom simulator observations (no unauthorized network scanning or packet interception).
- Record actual Week 2 notes, reflections, and genuine evidence screenshots in `docs/PROJECT_LOG.md` and `evidence/`.

---

## 9. Evidence Slots (Minimum 3 Required)

| # | Caption | Expected File | Status |
| --- | --- | --- | --- |
| **Evidence 1** | Completed baseline assessment CLI quiz summary showing real section scores, total score, percentage, and timestamp (`python assessments/baseline_assessment.py`). | `evidence/week1_baseline_quiz_output.png` | Evidence to be attached |
| **Evidence 2** | Terminal verification of approved tools (`python --version`, `git --version`) and repository safety hygiene (`.gitignore` checks with zero secrets committed). | `evidence/week1_tools_and_safety_check.png` | Evidence to be attached |
| **Evidence 3** | Safe command-line and file-navigation practice inside the project repository (`Get-Location`, `Get-ChildItem`, `cd`, `git status`). | `evidence/week1_cli_practice.png` | Evidence to be attached |
| **Evidence 4** *(Optional)* | Output of `python python_lab/sensor_analyzer.py --no-export` and `python -m unittest discover -s python_lab -v` (CPU demo on simulated sample data). | `evidence/week1_python_lab_and_tests.png` | Evidence to be attached |
| **Evidence 5** *(Optional)* | Git repository log and remote push confirmation on GitHub (`main` branch). | `evidence/week1_git_repo_status.png` | Evidence to be attached |

---

## 10. Student Declaration

I, **Sharniha S** (Register Number: **7376252AL214**), declare that this Week 1 progress report will be reviewed and updated only with genuine learning records, real assessment scores, and authentic screenshots before final submission. No fabricated scores, benchmarks, screenshots, or unverified Snapdragon NPU claims are included.

- **Student Signature:** _Pending student completion_
- **Date:** _Pending student completion_
