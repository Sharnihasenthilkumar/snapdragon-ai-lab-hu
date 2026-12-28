# Project Log — Snapdragon AI Lab Challenge #81

**Domain:** Domain 3 – Emerging Technologies  
**Project:** Computing & Digital Safety Learning Hub  
**Notice:** Use this log to record *actual* activities, dates, observations, and challenges as you complete them. Do not record fabricated scores, fake reflections, or sensitive personal information.

---

## Student & Submission Details (Week 1)

| Field | Details |
| --- | --- |
| **Student Name** | Sharniha S |
| **Register Number** | 7376252AL214 |
| **Department / Year / Section** | B.Tech Artificial Intelligence and Machine Learning, 2nd Year |
| **Week Number** | 1 |
| **Week Starting Date** | 20 December 2026 |
| **Week Ending Date** | 26 December 2026 |
| **Submission Date** | 28 December 2026 |
| **GitHub Repository** | `https://github.com/Sharnihasenthilkumar/snapdragon-ai-lab-hu` |

---

## Project Scaffold Status (Initial Setup)

- [x] Created folder structure (`css/`, `js/`, `python_lab/`, `data/`, `output/`, `docs/`).
- [x] Built initial static web application (`index.html`, `css/styles.css`, `js/app.js`).
- [x] Created simulated sample files (`data/sample_sensor_data.csv`, `data/sample_system_logs.txt`).
- [x] Built and tested `python_lab/sensor_analyzer.py` (standard library only).
- [x] Generated initial sample reports in `output/`.
- [x] Created `README.md`, `requirements.txt`, `.gitignore`, and `docs/week2_network_worksheet.md`.
- [x] Initialized Git repository on branch `main` and pushed to GitHub (`origin/main`).

---

## Week 1 — Foundations & Digital Safety

**Dates:** 20 December 2026 – 26 December 2026  
**Submission Date:** 28 December 2026  
**Status:** Technical baseline evaluated and recorded; personal self-assessment & reflection pending student review

### Initial Assessment & Baseline Results (Verified on 28 December 2026)

> **Honesty Note:** The results below are **factual, automated environment and repository checks** actually executed on the project. They do **not** claim Snapdragon hardware benchmarking, fabricated quiz scores, or completed personal learning exercises.

#### 1. Approved Tools & Environment Baseline

| Check | Result | Status |
| --- | --- | --- |
| Python runtime | `Python 3.13.7` (meets 3.9+ requirement; standard library only) | Verified |
| Git CLI | `git version 2.55.0.windows.5` | Verified |
| Git repository & remote | Branch `main` tracking `origin` (`https://github.com/Sharnihasenthilkumar/snapdragon-ai-lab-hu.git`) | Verified |
| Tracked files hygiene | 14 tracked files; zero `__pycache__/`, `.pyc`, `.venv/`, or `.env` files committed | Verified |
| `.gitignore` safety rules | Ignores `__pycache__/`, `*.py[cod]`, `.venv/`, `.env`, `*.key`, `*.pem`, OS temp files | Verified |

#### 2. Computing, Safety, Networking & Python Baseline Evaluation

| Area | What Was Evaluated | Actual Baseline Result | Gaps / Next Step |
| --- | --- | --- | --- |
| **Computing Fundamentals** | Presence & accuracy of hardware, CPU/GPU/NPU, RAM vs. storage, OS, file management, local vs. cloud, and CLI modules in `index.html` | All 7 core concept areas present with plain-language examples and conceptual-only CPU/GPU/NPU table (no hardware benchmarking claimed) | Student to review modules and complete hands-on CLI practice locally |
| **Digital Safety & Privacy** | Static scan of `index.html` and content coverage | All 7 safety topics covered; `0` `<input type="password">` elements found; pre-built password pattern explorer and fictional phishing inspector only; zero live external trackers/CDNs | Keep real credentials and private tokens out of future commits; consider whether to keep register number in a public repo |
| **Networking Fundamentals** | Review of networking topics & interactive diagram | Covers IP, DNS, ports, HTTP vs. HTTPS, client-server flow, and 5-step SVG diagram using safe example domain (`example.edu`) and documentation IP (`192.0.2.10`) | Complete `docs/week2_network_worksheet.md` in Week 2 |
| **Python Automation Lab** | Executed `python python_lab/sensor_analyzer.py --no-export` | Exit code `0`: **Sensor CSV** (14 total rows → 9 valid, 5 invalid safely rejected, 2 warnings ≥ 75.0 °C; Temp min 38.4 / max 78.1 / mean 56.26 / median 55.2 °C; Power min 12.5 / max 46.5 / mean 28.3 / median 28.9 W). **System Logs** (11 total lines → 9 valid, 2 malformed safely rejected; `INFO=6`, `WARN=2`, `ERROR=1`; top module `csv_parser`). | Try adding/testing your own sample rows in Week 3 |
| **Automated Unit Tests** | Executed `python -m unittest discover -s python_lab -v` | `8 / 8` tests passed (`OK` in `0.016s`), including valid rows, warnings, multi-error detection, stats math, malformed log rejection, and safe missing-file handling (exit code `1`) | Optional: add GitHub Actions CI workflow later |
| **Frontend JS Syntax** | Executed `node --check js/app.js` and `node --check output/analysis_report.js` | Passed (`JS_SYNTAX_OK`) with zero syntax errors | Perform manual visual browser check on desktop & mobile screen widths |
| **Local HTTP Note** | Verified static HTML references | The `http://` (2) and `https://` (1) strings in `index.html` are educational text examples only (not live links/scripts) | Confirm page renders cleanly at `http://localhost:8000` |

#### 3. Week 1 Task Status

| Task | Status | Evidence / Notes |
| --- | --- | --- |
| Computing and digital safety baseline | [x] Technical baseline recorded | Initial environment & repository evaluation completed above (28 December 2026); personal quiz score pending student entry below |
| Approved tools and lab safety | [x] Verified | Python `3.13.7`, Git `2.55.0.windows.5`, zero password inputs, `.gitignore` rules checked, standard-library-only setup confirmed |
| Hardware and operating-system basics | [ ] Pending student review | Modules are built in `index.html`; review concepts and record your own takeaways |
| Command-line practice | [ ] Pending student record | Git commands (`git remote add`, `git push`) initiated; record additional safe CLI commands you practice locally |
| Project log and baseline results | [x] Baseline logged | Student metadata and factual baseline evaluation recorded in `project_log.md`; add your own reflection below |

#### 4. Personal Baseline Self-Assessment (For Sharniha S to Complete Honestly)

| Topic | Confidence (1–5) | Notes / Questions |
| --- | --- | --- |
| Computer hardware, CPU/GPU/NPU | _/ 5_ | _Enter your honest starting confidence_ |
| RAM vs. storage & operating systems | _/ 5_ | _Enter your honest starting confidence_ |
| File management & command line | _/ 5_ | _Enter your honest starting confidence_ |
| Password safety, MFA & phishing awareness | _/ 5_ | _Enter your honest starting confidence_ |
| Data privacy & responsible AI usage | _/ 5_ | _Enter your honest starting confidence_ |

**Week 1 Reflection (Student's Own Words):**  
_Sharniha: replace this line with 3–5 honest sentences about what felt familiar, what was new, and what you want to focus on in Week 2._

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
| Network fundamentals worksheet | [ ] Pending | _Complete `docs/week2_network_worksheet.md`_ |

**Week 2 Reflection:**  
_Write 3–5 honest sentences about networking concepts you practiced._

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
| README documentation | [ ] Pending | _Confirm you reviewed and updated README.md_ |

**Week 3 Reflection:**  
_Write 3–5 honest sentences about running, modifying, and explaining your Python script._
