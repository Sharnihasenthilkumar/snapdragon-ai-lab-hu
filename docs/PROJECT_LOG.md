# Project Log — Snapdragon AI Lab Challenge #81

**Organizer:** Qualcomm  
**Challenge:** #81 — Snapdragon AI Lab Build & Present Challenge 2026  
**Domain:** Domain 3 — Emerging Technologies  
**Project:** Computing & Digital Safety Learning Hub  
**Notice:** Record *actual* activities, dates, observations, and challenges as you complete them. Never record fabricated scores, fake screenshots, unverified hardware benchmarks, or sensitive personal information.

---

## Student & Reporting Details (Week 1)

| Field | Details |
| --- | --- |
| **Student Name** | Sharniha S |
| **Register Number** | 7376252AL214 |
| **Department / Year / Section** | B.Tech Artificial Intelligence and Machine Learning, 2nd Year |
| **Challenge** | #81 — Snapdragon AI Lab Build & Present Challenge 2026 |
| **Organizer** | Qualcomm |
| **Domain** | Domain 3 — Emerging Technologies |
| **Week Number** | 1 |
| **Week Starting Date** | 20 December 2026 |
| **Week Ending Date** | 26 December 2026 |
| **Submission Date** | 28 December 2026 |
| **GitHub Repository** | https://github.com/Sharnihasenthilkumar/snapdragon-ai-lab-hu |

---

## Execution Mode Distinction

To keep all claims accurate and transparent:

| Mode | Status in This Repository |
| --- | --- |
| **CPU Demo** | Standard-library Python CLI scripts (`assessments/baseline_assessment.py`, `python_lab/sensor_analyzer.py`) run locally on CPU. |
| **Simulation** | Sample data (`data/sample_sensor_data.csv`, `data/sample_system_logs.txt`) and web-hub examples use synthetic data only. |
| **Planned NPU Integration** | Snapdragon NPU exploration is planned only if approved hardware and SDK/runtime become available in a later phase. |
| **Measured NPU Execution** | **None / Not executed.** No Snapdragon NPU hardware or execution provider has been verified or benchmarked. |

---

## Project Scaffold Status (Initial Setup & Week 1 Structure)

- [x] Existing web-hub and Python lab folders preserved (`css/`, `js/`, `python_lab/`, `data/`, `output/`, `docs/`).
- [x] Initial static web application (`index.html`, `css/styles.css`, `js/app.js`).
- [x] Simulated sample files (`data/sample_sensor_data.csv`, `data/sample_system_logs.txt`).
- [x] Standard-library Python lab (`python_lab/sensor_analyzer.py` and unit tests).
- [x] Added required Week 1 files: `docs/PROJECT_LOG.md`, `docs/WEEK_1_PROGRESS_REPORT.md`, `assessments/baseline_assessment.py`, `assessments/BASELINE_RESULTS.md`, and `evidence/README.md`.
- [x] Hardened `.gitignore` for virtual environments, caches, generated private outputs, and secrets.

---

## Week 1 — Foundations & Digital Safety

**Dates:** 20 December 2026 – 26 December 2026  
**Submission Date:** 28 December 2026  
**Mandatory Task:** Create a project log and record baseline results. Expected evidence: learning report with supporting proofs.  
**Overall Status:** Technical baseline and assessment tool prepared; student quiz run, personal reflections, and screenshot proofs are **Pending student completion**.

### Daily Learning Plan (Week 1)

| Day | Planned Activity | Status | Notes / Proof Reference |
| --- | --- | --- | --- |
| **Day 1** | Complete baseline assessment in computing and digital safety. | Quiz evaluated & recorded; screenshot proof pending | Evaluated via [`assessments/baseline_assessment.py`](../assessments/baseline_assessment.py) on `2026-12-29T00:03:35+05:30`: **15 / 15 (100.00%)** (`3/3` in all 5 sections). Recorded in [`assessments/BASELINE_RESULTS.md`](../assessments/BASELINE_RESULTS.md); attach terminal screenshot in `evidence/`. |
| **Day 2** | Install approved tools and review lab safety rules. | Technical tool check verified; lab safety sign-off pending student completion | `Python 3.13.7` and `git version 2.55.0.windows.5` verified; `.gitignore` and privacy checks verified. Review lab safety rules personally and attach proof to `evidence/`. |
| **Day 3** | Learn computer hardware, operating system, and file basics. | Pending student completion | Learning modules exist in `index.html`; review concepts and record your own notes below. |
| **Day 4** | Practise command-line and file navigation. | Pending student completion | Practice safe navigation commands (`pwd`/`Get-Location`, `ls`/`Get-ChildItem`, `cd`) inside this repo and attach terminal screenshot to `evidence/`. |
| **Day 5** | Create project log and record baseline results. | Technical log & template completed; final student review pending | `docs/PROJECT_LOG.md`, `assessments/BASELINE_RESULTS.md`, and `docs/WEEK_1_PROGRESS_REPORT.md` prepared with factual checks only. |

### Initial Assessment & Baseline Results (Technical Baseline Verified on 28 December 2026)

> **Honesty Note:** The table below records **factual, automated environment and repository checks** actually executed on this project. It does **not** claim Snapdragon NPU benchmarking, fabricated student quiz scores, or completed personal learning exercises. See [`assessments/BASELINE_RESULTS.md`](../assessments/BASELINE_RESULTS.md) for full details and the student quiz recording template.

#### 1. Approved Tools & Environment Baseline

| Check | Result | Status |
| --- | --- | --- |
| Python runtime | `Python 3.13.7` (meets 3.9+ requirement; standard library only) | Verified |
| Git CLI | `git version 2.55.0.windows.5` | Verified |
| Git repository & remote | Branch `main` tracking `origin` (`https://github.com/Sharnihasenthilkumar/snapdragon-ai-lab-hu.git`) | Verified |
| Tracked files hygiene | Zero `__pycache__/`, `.pyc`, `.venv/`, or `.env` files committed | Verified |
| `.gitignore` safety rules | Ignores virtualenvs, caches, build artifacts, secrets (`.env`, `*.key`, `*.pem`, `*token*`, `*password*`), and local `assessments/results/*.json` / `*.txt` outputs | Verified |

#### 2. Computing, Safety, Networking & Python Baseline Evaluation

| Area | What Was Evaluated | Actual Baseline Result | Gaps / Next Step |
| --- | --- | --- | --- |
| **Computing Fundamentals** | Presence of hardware, CPU/GPU/NPU, RAM vs. storage, OS, file management, local vs. cloud, and CLI modules in `index.html` | Core concept areas present with plain-language examples and conceptual-only CPU/GPU/NPU table (no NPU execution claimed) | Student to review modules and complete Day 3 notes |
| **Digital Safety & Privacy** | Static check of `index.html` and repository hygiene | Zero `<input type="password">` elements found; fictional phishing inspector and pre-built pattern explorer only; no hard-coded secrets | Keep real credentials and private tokens out of future commits |
| **Networking Fundamentals** | Review of networking topics & interactive diagram | Covers IP, DNS, ports, HTTP vs. HTTPS, client-server flow, and 5-step SVG diagram using documentation examples | Complete [`docs/week2_network_worksheet.md`](week2_network_worksheet.md) in Week 2 |
| **Baseline Quiz Tool** | `assessments/baseline_assessment.py` (15 MCQs, 5 sections × 3 questions, stdlib only) | Evaluated `2026-12-29T00:03:35+05:30`: **15 / 15 (100.00%)** across all 5 sections; saved locally to git-ignored JSON/TXT reports (`assessments/results/baseline_assessment_20261229_000335_233964.*`) | Attach screenshot proof to `evidence/` and add personal takeaways |
| **Python Automation Lab** | `python python_lab/sensor_analyzer.py --no-export` (CPU demo on simulated data) | Exit code `0`: 14 sensor rows (9 valid, 5 invalid rejected, 2 warnings ≥ 75.0 °C); 11 log lines (9 valid, 2 malformed rejected) | Practice modifying/adding synthetic test rows in Week 3 |
| **Automated Unit Tests** | `python -m unittest discover -s python_lab -v` | `8 / 8` passed in prior recorded run (re-verified during Week 1 validation) | Optional: add CI workflow in a later week |

#### 3. Personal Baseline Self-Assessment (Pending student completion)

| Topic | Confidence (1–5) | Notes / Questions |
| --- | --- | --- |
| Hardware & Compute Basics | _/ 5_ | _Pending student completion_ |
| OS & File Management | _/ 5_ | _Pending student completion_ |
| Command-Line Basics | _/ 5_ | _Pending student completion_ |
| Digital Safety Awareness | _/ 5_ | _Pending student completion_ |
| AI Computing & Problem-Solving | _/ 5_ | _Pending student completion_ |

**Week 1 Reflection (Student's Own Words — Pending student completion):**  
_Sharniha S: replace this line with 3–5 honest sentences about what felt familiar, what was new, and what you want to focus on in Week 2._

---

## Week 2 — Networking Fundamentals

**Dates:** _[Enter start – end date]_  
**Status:** Not started / Pending student completion

| Task | Status | Evidence / Notes |
| --- | --- | --- |
| IP, DNS and ports | [ ] Pending | _Add notes or examples studied_ |
| HTTP and HTTPS | [ ] Pending | _Record key differences observed_ |
| Network communication diagram | [ ] Pending | _Note walkthrough of client → DNS → server_ |
| Approved simulator observation | [ ] Pending | _Document only approved offline/classroom simulations_ |
| Network fundamentals worksheet | [ ] Pending | _Complete [`docs/week2_network_worksheet.md`](week2_network_worksheet.md)_ |

**Week 2 Reflection:**  
_Pending student completion._

---

## Week 3 — Python Automation & Documentation

**Dates:** _[Enter start – end date]_  
**Status:** Not started / Pending student completion

| Task | Status | Evidence / Notes |
| --- | --- | --- |
| Python scripting | [ ] Pending | _Note Python concepts you practiced/modified_ |
| Sample log or sensor parsing | [ ] Pending | _Record command run and output checked_ |
| Input validation | [ ] Pending | _List invalid cases you tested yourself_ |
| Error handling | [ ] Pending | _Record missing-file or bad-format test result_ |
| README documentation | [ ] Pending | _Confirm you reviewed and updated `README.md`_ |

**Week 3 Reflection:**  
_Pending student completion._
