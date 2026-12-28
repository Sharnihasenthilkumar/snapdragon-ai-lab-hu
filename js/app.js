/* ==========================================================================
   Snapdragon AI Lab - Computing & Digital Safety Learning Hub
   Clean vanilla JavaScript (no frameworks, no external network requests)
   ========================================================================== */

(function () {
  "use strict";

  const STORAGE_KEY = "snapdragon_ai_lab_progress_v1";

  /* ----------------------------------------------------------------------
     1. Utility helpers
     ---------------------------------------------------------------------- */
  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function copyText(text, buttonEl, defaultLabel) {
    if (!navigator.clipboard) {
      buttonEl.textContent = "Copy unavailable";
      return;
    }
    navigator.clipboard
      .writeText(text)
      .then(() => {
        buttonEl.textContent = "Copied!";
        setTimeout(() => {
          buttonEl.textContent = defaultLabel;
        }, 1600);
      })
      .catch(() => {
        buttonEl.textContent = "Select & copy";
      });
  }

  /* ----------------------------------------------------------------------
     2. Mobile navigation & active scroll link
     ---------------------------------------------------------------------- */
  const navToggle = document.getElementById("navToggle");
  const primaryNav = document.getElementById("primaryNav");
  const navLinks = Array.from(document.querySelectorAll(".nav-link"));

  if (navToggle && primaryNav) {
    navToggle.addEventListener("click", () => {
      const isOpen = primaryNav.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(isOpen));
    });

    navLinks.forEach((link) => {
      link.addEventListener("click", () => {
        primaryNav.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  const sections = navLinks
    .map((link) => document.querySelector(link.getAttribute("href")))
    .filter(Boolean);

  if ("IntersectionObserver" in window && sections.length > 0) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = "#" + entry.target.id;
            navLinks.forEach((link) => {
              link.classList.toggle("active", link.getAttribute("href") === id);
            });
          }
        });
      },
      { rootMargin: "-35% 0px -55% 0px" }
    );
    sections.forEach((sec) => observer.observe(sec));
  }

  /* Generic copy buttons */
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    const original = btn.textContent;
    btn.addEventListener("click", () => {
      copyText(btn.getAttribute("data-copy") || "", btn, original);
    });
  });

  /* ----------------------------------------------------------------------
     3. Command-Line Fundamentals Toggle (Windows PowerShell vs Linux/macOS)
     ---------------------------------------------------------------------- */
  const CLI_COMMANDS = {
    windows: [
      { cmd: "Get-Location", desc: "Shows the current folder path (alias: pwd)." },
      { cmd: "Get-ChildItem", desc: "Lists files and folders here (alias: ls / dir)." },
      { cmd: "Set-Location data", desc: "Moves into the 'data' folder (alias: cd data)." },
      { cmd: "New-Item -ItemType Directory notes", desc: "Creates a new folder named 'notes' (alias: mkdir notes)." },
      { cmd: "python --version", desc: "Checks which Python version is installed." },
      { cmd: "git status", desc: "Shows modified and untracked files in your repo." }
    ],
    unix: [
      { cmd: "pwd", desc: "Prints your current working directory path." },
      { cmd: "ls -la", desc: "Lists all files and folders, including hidden ones." },
      { cmd: "cd data", desc: "Moves into the 'data' subfolder." },
      { cmd: "mkdir notes", desc: "Creates a new folder named 'notes'." },
      { cmd: "python3 --version", desc: "Checks which Python 3 version is installed." },
      { cmd: "git status", desc: "Shows modified and untracked files in your repo." }
    ]
  };

  const cliGrid = document.getElementById("cliCommandsGrid");
  function renderCliCommands(osKey) {
    if (!cliGrid) return;
    const list = CLI_COMMANDS[osKey] || CLI_COMMANDS.windows;
    cliGrid.innerHTML = list
      .map(
        (item) => `
        <div class="cli-card">
          <div class="cli-card-top">
            <code>${escapeHtml(item.cmd)}</code>
            <button type="button" class="copy-mini" data-cli-copy="${escapeHtml(item.cmd)}">Copy</button>
          </div>
          <p>${escapeHtml(item.desc)}</p>
        </div>`
      )
      .join("");

    cliGrid.querySelectorAll("[data-cli-copy]").forEach((btn) => {
      btn.addEventListener("click", () => {
        copyText(btn.getAttribute("data-cli-copy") || "", btn, "Copy");
      });
    });
  }

  document.querySelectorAll("[data-cli-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-cli-tab]").forEach((b) => {
        b.classList.remove("active");
        b.setAttribute("aria-selected", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-selected", "true");
      renderCliCommands(btn.getAttribute("data-cli-tab"));
    });
  });
  renderCliCommands("windows");

  /* ----------------------------------------------------------------------
     4. Digital Safety: Pre-built Password Pattern Explorer (NO input box!)
     ---------------------------------------------------------------------- */
  const PASSWORD_SAMPLES = {
    weak1: {
      sample: "password123",
      label: "Very Weak",
      score: 18,
      color: "#ef4444",
      checks: [
        { text: "11 chars (< 12)", ok: false },
        { text: "Common word", ok: false },
        { text: "No uppercase", ok: false },
        { text: "No symbol", ok: false }
      ],
      tip: "Avoid dictionary words and '123'. Attackers try these first in seconds."
    },
    weak2: {
      sample: "Rahul2026",
      label: "Weak",
      score: 36,
      color: "#f59e0b",
      checks: [
        { text: "9 chars (< 12)", ok: false },
        { text: "Name + year pattern", ok: false },
        { text: "Mixed case", ok: true },
        { text: "No symbol", ok: false }
      ],
      tip: "Personal names plus the current year are easy to guess using social media profiles."
    },
    medium: {
      sample: "Lab!Coffee48",
      label: "Moderate",
      score: 68,
      color: "#38bdf8",
      checks: [
        { text: "12 chars", ok: true },
        { text: "Mixed case", ok: true },
        { text: "Numbers + symbol", ok: true },
        { text: "Still short vs. passphrase", ok: false }
      ],
      tip: "Better! Still avoid reusing it across websites, and enable MFA."
    },
    strong: {
      sample: "mint-river-atlas-orbit-74!",
      label: "Strong Passphrase",
      score: 95,
      color: "#22c55e",
      checks: [
        { text: "26 chars (long!)", ok: true },
        { text: "4 unrelated words", ok: true },
        { text: "Numbers + symbols", ok: true },
        { text: "Easy for humans to memorize", ok: true }
      ],
      tip: "Long random passphrases resist guessing far better than short complex strings. Always pair with MFA."
    }
  };

  const pwResultBox = document.getElementById("pwResultBox");
  function renderPasswordSample(key) {
    if (!pwResultBox) return;
    const item = PASSWORD_SAMPLES[key] || PASSWORD_SAMPLES.weak1;
    pwResultBox.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;">
        <span>Sample: <code>${escapeHtml(item.sample)}</code></span>
        <strong style="color:${item.color};">${escapeHtml(item.label)}</strong>
      </div>
      <div class="pw-meter-track">
        <div class="pw-meter-fill" style="width:${item.score}%;background:${item.color};"></div>
      </div>
      <p style="margin:0;color:#cbd5e1;">${escapeHtml(item.tip)}</p>
      <div class="pw-badges">
        ${item.checks
          .map(
            (c) => `<span class="mini-badge ${c.ok ? "ok" : ""}">${c.ok ? "&#10003;" : "&times;"} ${escapeHtml(c.text)}</span>`
          )
          .join("")}
      </div>
    `;
  }

  document.querySelectorAll("[data-pw-sample]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-pw-sample]").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderPasswordSample(btn.getAttribute("data-pw-sample"));
    });
  });
  renderPasswordSample("weak1");

  /* ----------------------------------------------------------------------
     5. Digital Safety: Phishing Red Flag Explorer
     ---------------------------------------------------------------------- */
  const PHISHING_FLAGS = {
    sender:
      "Red Flag — Misspelled Domain: Notice 'campuss-support-example.test' (extra 's' and lookalike domain). Always inspect the full email address, not just the display name.",
    urgency:
      "Red Flag — Artificial Urgency: Threatening suspension in 2 hours pushes you to panic and skip careful checking.",
    link:
      "Red Flag — Unencrypted / Unrelated Link: It uses plain 'http://' (no HTTPS) and points to an unfamiliar login domain instead of the official portal.",
    secret:
      "Red Flag — Asking for Credentials & OTP: Legitimate colleges, banks, and IT teams will never ask you to email your password or one-time MFA code."
  };

  const flagExplanation = document.getElementById("flagExplanation");
  document.querySelectorAll("[data-flag]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-flag]").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      const key = btn.getAttribute("data-flag");
      if (flagExplanation) {
        flagExplanation.textContent = PHISHING_FLAGS[key] || "";
      }
    });
  });

  /* ----------------------------------------------------------------------
     6. Networking Interactive SVG Diagram
     ---------------------------------------------------------------------- */
  const NET_STEPS = {
    1: {
      title: "Step 1 — User Enters URL",
      desc: "You type https://example.edu in your browser. The 'https://' tells the browser to prepare an encrypted TLS connection on default port 443.",
      activeNodes: ["node-client"],
      activeEdges: []
    },
    2: {
      title: "Step 2 — DNS Lookup Query (Port 53)",
      desc: "Computers communicate using IP addresses, not words. Your browser asks a DNS resolver: 'What is the IP address for example.edu?'",
      activeNodes: ["node-client", "node-dns"],
      activeEdges: ["edge-dns-req"]
    },
    3: {
      title: "Step 3 — DNS Returns IP Address",
      desc: "The DNS resolver replies with the example IP address 192.0.2.10 (an RFC 5737 documentation address used safely for teaching).",
      activeNodes: ["node-dns", "node-client"],
      activeEdges: ["edge-dns-res"]
    },
    4: {
      title: "Step 4 — Encrypted HTTPS Request (Port 443)",
      desc: "Your browser completes a TLS handshake with 192.0.2.10 on port 443, then sends an encrypted HTTP GET request asking for /index.html.",
      activeNodes: ["node-client", "node-server"],
      activeEdges: ["edge-http-req"]
    },
    5: {
      title: "Step 5 — Server Response (200 OK)",
      desc: "The web server sends back status '200 OK' along with the encrypted HTML, CSS, and JavaScript files so your browser renders the page.",
      activeNodes: ["node-server", "node-client"],
      activeEdges: ["edge-http-res"]
    }
  };

  const netStepDetail = document.getElementById("netStepDetail");
  const allNodeIds = ["node-client", "node-dns", "node-server"];
  const allEdgeIds = ["edge-dns-req", "edge-dns-res", "edge-http-req", "edge-http-res"];

  function setNetworkStep(stepNum) {
    const info = NET_STEPS[stepNum] || NET_STEPS[1];

    allNodeIds.forEach((id) => {
      const rect = document.querySelector(`#${id} rect`);
      if (!rect) return;
      const isActive = info.activeNodes.includes(id);
      rect.setAttribute("stroke", isActive ? "#22C55E" : "#334155");
      rect.setAttribute("stroke-width", isActive ? "3" : "2");
    });

    allEdgeIds.forEach((id) => {
      const path = document.getElementById(id);
      if (!path) return;
      const isActive = info.activeEdges.includes(id);
      path.setAttribute("stroke", isActive ? "#16A34A" : "#94A3B8");
      path.setAttribute("stroke-width", isActive ? "4.2" : "2.5");
      path.setAttribute("marker-end", isActive ? "url(#arrowGreen)" : "url(#arrowBlue)");
    });

    if (netStepDetail) {
      netStepDetail.innerHTML = `<strong>${escapeHtml(info.title)}:</strong> ${escapeHtml(info.desc)}`;
    }
  }

  document.querySelectorAll("[data-net-step]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-net-step]").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      setNetworkStep(Number(btn.getAttribute("data-net-step")));
    });
  });
  setNetworkStep(1);

  /* ----------------------------------------------------------------------
     7. Python Automation Lab: Render Real Generated Report
     ---------------------------------------------------------------------- */
  const reportContainer = document.getElementById("pythonReportContainer");
  const reportTimestampText = document.getElementById("reportTimestampText");
  const reportData = window.SNAPDRAGON_LAB_REPORT || null;

  if (reportData && reportTimestampText) {
    reportTimestampText.innerHTML =
      `Generated by <code>python_lab/sensor_analyzer.py</code> on <strong>${escapeHtml(reportData.generated_at_utc)}</strong> &bull; Simulated sample data only.`;
  }

  function renderSensorReport(sensor) {
    const tStats = sensor.temperature_stats_c;
    const pStats = sensor.power_stats_w;
    return `
      <div class="kpi-grid">
        <div class="kpi-box"><small>Total Rows</small><strong>${sensor.total_rows}</strong></div>
        <div class="kpi-box"><small>Valid Rows</small><strong class="ok">${sensor.valid_rows}</strong></div>
        <div class="kpi-box"><small>Invalid Rejected</small><strong class="err">${sensor.invalid_rows}</strong></div>
        <div class="kpi-box"><small>Temp Warnings (&ge;${sensor.warning_threshold_c}&deg;C)</small><strong class="warn">${sensor.warning_count}</strong></div>
      </div>

      <div class="stats-summary-row">
        <div class="stats-box">
          <h4>Temperature Statistics (&deg;C)</h4>
          <div class="stats-values">
            ${
              tStats
                ? `<span>Min: <strong>${tStats.min}</strong></span>
                   <span>Max: <strong>${tStats.max}</strong></span>
                   <span>Mean: <strong>${tStats.mean}</strong></span>
                   <span>Median: <strong>${tStats.median}</strong></span>`
                : `<span>No valid readings</span>`
            }
          </div>
        </div>
        <div class="stats-box">
          <h4>Power Statistics (W)</h4>
          <div class="stats-values">
            ${
              pStats
                ? `<span>Min: <strong>${pStats.min}</strong></span>
                   <span>Max: <strong>${pStats.max}</strong></span>
                   <span>Mean: <strong>${pStats.mean}</strong></span>
                   <span>Median: <strong>${pStats.median}</strong></span>`
                : `<span>No valid readings</span>`
            }
          </div>
        </div>
      </div>

      <h4 class="sub-heading-sm">Valid Sample Readings (${escapeHtml(sensor.source_file)})</h4>
      <div class="dark-table-wrap">
        <table class="dark-table">
          <thead>
            <tr><th>Line</th><th>Timestamp</th><th>Sensor ID</th><th>Temp (&deg;C)</th><th>Power (W)</th><th>Status</th></tr>
          </thead>
          <tbody>
            ${sensor.valid_records
              .map(
                (r) => `
              <tr>
                <td>${r.line}</td>
                <td><code>${escapeHtml(r.timestamp)}</code></td>
                <td>${escapeHtml(r.sensor_id)}</td>
                <td>${r.temperature_c}</td>
                <td>${r.power_w}</td>
                <td><span class="status-pill ${r.status.toLowerCase()}">${escapeHtml(r.status)}</span></td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>

      <h4 class="sub-heading-sm">Invalid Rows Handled Safely (${sensor.invalid_records.length})</h4>
      <div class="dark-table-wrap">
        <table class="dark-table">
          <thead>
            <tr><th>Line</th><th>Validation Reason</th></tr>
          </thead>
          <tbody>
            ${sensor.invalid_records
              .map(
                (b) => `
              <tr>
                <td>Line ${b.line}</td>
                <td>${escapeHtml(b.reason)}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>
    `;
  }

  function renderLogReport(logs) {
    const totalValid = Math.max(logs.valid_lines, 1);
    const counts = logs.level_counts;
    return `
      <div class="kpi-grid">
        <div class="kpi-box"><small>Total Lines</small><strong>${logs.total_lines}</strong></div>
        <div class="kpi-box"><small>Valid Entries</small><strong class="ok">${logs.valid_lines}</strong></div>
        <div class="kpi-box"><small>Malformed Rejected</small><strong class="err">${logs.invalid_lines}</strong></div>
        <div class="kpi-box"><small>Top Module</small><strong class="ok" style="font-size:1.1rem;">${escapeHtml(logs.top_module || "N/A")}</strong></div>
      </div>

      <div class="level-bars">
        ${["INFO", "WARN", "ERROR"]
          .map((lvl) => {
            const pct = Math.round(((counts[lvl] || 0) / totalValid) * 100);
            return `
            <div class="level-bar-row">
              <span class="status-pill ${lvl.toLowerCase()}">${lvl}</span>
              <div class="bar-track"><div class="bar-fill ${lvl.toLowerCase()}" style="width:${pct}%;"></div></div>
              <strong>${counts[lvl] || 0}</strong>
            </div>`;
          })
          .join("")}
      </div>

      <h4 class="sub-heading-sm">Valid Sample Log Entries (${escapeHtml(logs.source_file)})</h4>
      <div class="dark-table-wrap">
        <table class="dark-table">
          <thead>
            <tr><th>Line</th><th>Timestamp</th><th>Level</th><th>Module</th><th>Message</th></tr>
          </thead>
          <tbody>
            ${logs.valid_entries
              .map(
                (e) => `
              <tr>
                <td>${e.line}</td>
                <td><code>${escapeHtml(e.timestamp)}</code></td>
                <td><span class="status-pill ${e.level.toLowerCase()}">${escapeHtml(e.level)}</span></td>
                <td><code>${escapeHtml(e.module)}</code></td>
                <td>${escapeHtml(e.message)}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>

      <h4 class="sub-heading-sm">Malformed Lines Handled Safely (${logs.invalid_entries.length})</h4>
      <div class="dark-table-wrap">
        <table class="dark-table">
          <thead>
            <tr><th>Line</th><th>Raw Input</th><th>Reason</th></tr>
          </thead>
          <tbody>
            ${logs.invalid_entries
              .map(
                (b) => `
              <tr>
                <td>Line ${b.line}</td>
                <td><code>${escapeHtml(b.raw)}</code></td>
                <td>${escapeHtml(b.reason)}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>
    `;
  }

  function showPythonReport(tab) {
    if (!reportContainer) return;
    if (!reportData) {
      reportContainer.innerHTML = `
        <div class="pw-result-box">
          <strong>Report file not loaded.</strong> Run
          <code>python python_lab/sensor_analyzer.py</code> from the project root to generate
          <code>output/analysis_report.js</code>, then refresh this page.
        </div>`;
      return;
    }
    reportContainer.innerHTML =
      tab === "logs"
        ? renderLogReport(reportData.log_report)
        : renderSensorReport(reportData.sensor_report);
  }

  document.querySelectorAll("[data-report-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-report-tab]").forEach((b) => {
        b.classList.remove("active");
        b.setAttribute("aria-selected", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-selected", "true");
      showPythonReport(btn.getAttribute("data-report-tab"));
    });
  });
  showPythonReport("sensor");

  /* ----------------------------------------------------------------------
     8. Python Automation Lab: Browser CSV Validation Playground
     ---------------------------------------------------------------------- */
  const DEFAULT_PLAYGROUND_CSV = [
    "timestamp,sensor_id,temperature_c,power_w,status_note",
    "2026-12-20 09:00:00,SIM-NODE-01,42.5,16.2,Normal sample",
    "2026-12-20 09:05:00,SIM-NODE-02,77.8,43.0,High temp warning demo",
    "2026-12-20 09:10:00,SIM-NODE-01,not_a_number,19.0,Bad temp test",
    "2026-12-20 09:15:00,,48.0,-3.5,Missing ID and negative power"
  ].join("\n");

  const csvInput = document.getElementById("csvPlaygroundInput");
  const csvOutput = document.getElementById("csvPlaygroundOutput");
  const validateCsvBtn = document.getElementById("validateCsvBtn");
  const resetCsvBtn = document.getElementById("resetCsvBtn");

  function isValidTimestamp(str) {
    const m = /^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2}):(\d{2})$/.exec(str.trim());
    if (!m) return false;
    const year = Number(m[1]);
    const month = Number(m[2]);
    const day = Number(m[3]);
    const hour = Number(m[4]);
    const min = Number(m[5]);
    const sec = Number(m[6]);
    if (month < 1 || month > 12 || day < 1 || day > 31 || hour > 23 || min > 59 || sec > 59) {
      return false;
    }
    const d = new Date(year, month - 1, day, hour, min, sec);
    return d.getFullYear() === year && d.getMonth() === month - 1 && d.getDate() === day;
  }

  function runCsvValidationMirror() {
    if (!csvInput || !csvOutput) return;
    const lines = csvInput.value.split(/\r?\n/).filter((l) => l.trim() !== "");
    if (lines.length === 0) {
      csvOutput.innerHTML = `<div class="pw-result-box"><strong>Input is empty.</strong> Add a header row and sample data lines.</div>`;
      return;
    }

    const header = lines[0].split(",").map((h) => h.trim());
    const required = ["timestamp", "sensor_id", "temperature_c", "power_w"];
    const missing = required.filter((col) => !header.includes(col));
    if (missing.length > 0) {
      csvOutput.innerHTML = `<div class="pw-result-box"><strong style="color:#f87171;">Header Error:</strong> Missing required column(s): <code>${escapeHtml(missing.join(", "))}</code></div>`;
      return;
    }

    const valid = [];
    const invalid = [];

    for (let i = 1; i < lines.length; i++) {
      const cols = lines[i].split(",");
      const row = {};
      header.forEach((h, idx) => {
        row[h] = (cols[idx] || "").trim();
      });

      const errors = [];
      if (!row.timestamp) errors.push("Missing timestamp");
      else if (!isValidTimestamp(row.timestamp)) errors.push(`Invalid timestamp ('${row.timestamp}')`);

      if (!row.sensor_id) errors.push("Missing sensor_id");

      let temp = null;
      if (!row.temperature_c) errors.push("Missing temperature_c");
      else {
        temp = Number(row.temperature_c);
        if (!Number.isFinite(temp)) errors.push(`Non-numeric temperature ('${row.temperature_c}')`);
        else if (temp < -40 || temp > 125) errors.push(`Temperature ${temp} C outside -40 to 125 C`);
      }

      let power = null;
      if (!row.power_w) errors.push("Missing power_w");
      else {
        power = Number(row.power_w);
        if (!Number.isFinite(power)) errors.push(`Non-numeric power ('${row.power_w}')`);
        else if (power < 0 || power > 200) errors.push(`Power ${power} W outside 0 to 200 W`);
      }

      if (errors.length > 0) {
        invalid.push({ line: i + 1, reason: errors.join("; ") });
      } else {
        valid.push({ line: i + 1, sensor_id: row.sensor_id, temp, power, status: temp >= 75 ? "WARNING" : "NORMAL" });
      }
    }

    const meanTemp = valid.length
      ? (valid.reduce((acc, r) => acc + r.temp, 0) / valid.length).toFixed(2) + " °C"
      : "N/A";

    csvOutput.innerHTML = `
      <div class="pw-result-box">
        <div style="display:flex;flex-wrap:wrap;gap:1.2rem;margin-bottom:0.65rem;">
          <span>Valid: <strong style="color:#4ade80;">${valid.length}</strong></span>
          <span>Invalid: <strong style="color:#f87171;">${invalid.length}</strong></span>
          <span>Mean Temp: <strong>${escapeHtml(meanTemp)}</strong></span>
        </div>
        ${
          invalid.length
            ? `<ul style="margin:0;padding-left:1.15rem;color:#fca5a5;">
                ${invalid.map((b) => `<li><strong>Line ${b.line}:</strong> ${escapeHtml(b.reason)}</li>`).join("")}
               </ul>`
            : `<p style="margin:0;color:#86efac;">All sample rows passed validation cleanly!</p>`
        }
      </div>
    `;
  }

  if (csvInput) {
    csvInput.value = DEFAULT_PLAYGROUND_CSV;
    runCsvValidationMirror();
  }
  if (validateCsvBtn) validateCsvBtn.addEventListener("click", runCsvValidationMirror);
  if (resetCsvBtn && csvInput) {
    resetCsvBtn.addEventListener("click", () => {
      csvInput.value = DEFAULT_PLAYGROUND_CSV;
      runCsvValidationMirror();
    });
  }

  /* ----------------------------------------------------------------------
     9. Learning Progress Tracker (Starts at 0/15, honest localStorage state)
     ---------------------------------------------------------------------- */
  const WEEKS = [
    {
      id: "week1",
      title: "Week 1: Foundations",
      items: [
        { id: "w1_1", text: "Computing and digital safety baseline" },
        { id: "w1_2", text: "Approved tools and lab safety" },
        { id: "w1_3", text: "Hardware and operating-system basics" },
        { id: "w1_4", text: "Command-line practice" },
        { id: "w1_5", text: "Project log and baseline results" }
      ]
    },
    {
      id: "week2",
      title: "Week 2: Networking",
      items: [
        { id: "w2_1", text: "IP, DNS and ports" },
        { id: "w2_2", text: "HTTP and HTTPS" },
        { id: "w2_3", text: "Network communication diagram" },
        { id: "w2_4", text: "Approved simulator observation" },
        { id: "w2_5", text: "Network fundamentals worksheet" }
      ]
    },
    {
      id: "week3",
      title: "Week 3: Python Automation",
      items: [
        { id: "w3_1", text: "Python scripting" },
        { id: "w3_2", text: "Sample log or sensor parsing" },
        { id: "w3_3", text: "Input validation" },
        { id: "w3_4", text: "Error handling" },
        { id: "w3_5", text: "README documentation" }
      ]
    }
  ];

  function loadProgressState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return { checked: {}, notes: {} };
      const parsed = JSON.parse(raw);
      return {
        checked: parsed && typeof parsed.checked === "object" ? parsed.checked : {},
        notes: parsed && typeof parsed.notes === "object" ? parsed.notes : {}
      };
    } catch {
      return { checked: {}, notes: {} };
    }
  }

  function saveProgressState(state) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      // Ignore storage quota errors gracefully
    }
  }

  let progressState = loadProgressState();
  const trackerGrid = document.getElementById("trackerGrid");

  function updateProgressCounters() {
    const total = WEEKS.reduce((sum, w) => sum + w.items.length, 0);
    let totalChecked = 0;

    WEEKS.forEach((week, index) => {
      const weekDone = week.items.filter((item) => Boolean(progressState.checked[item.id])).length;
      totalChecked += weekDone;

      const weekBadge = document.getElementById(`badge-${week.id}`);
      if (weekBadge) weekBadge.textContent = `${weekDone} / ${week.items.length}`;

      const heroWeekEl = document.getElementById(`heroWeek${index + 1}Count`);
      if (heroWeekEl) heroWeekEl.textContent = `${weekDone} / ${week.items.length} checked`;
    });

    const pct = total > 0 ? Math.round((totalChecked / total) * 100) : 0;

    const titleEl = document.getElementById("overallProgressTitle");
    const fillEl = document.getElementById("overallProgressFill");
    const trackEl = document.getElementById("overallProgressTrack");
    const heroText = document.getElementById("heroProgressText");
    const heroBar = document.getElementById("heroProgressBar");

    if (titleEl) titleEl.textContent = `${totalChecked} of ${total} Milestones Checked (${pct}%)`;
    if (fillEl) fillEl.style.width = `${pct}%`;
    if (trackEl) trackEl.setAttribute("aria-valuenow", String(totalChecked));
    if (heroText) heroText.textContent = `${totalChecked} / ${total} items`;
    if (heroBar) heroBar.style.width = `${pct}%`;
  }

  function renderTracker() {
    if (!trackerGrid) return;
    trackerGrid.innerHTML = WEEKS.map(
      (week) => `
      <article class="week-tracker-card">
        <div class="week-tracker-header">
          <h3>${escapeHtml(week.title)}</h3>
          <span class="week-badge" id="badge-${week.id}">0 / ${week.items.length}</span>
        </div>
        <ul class="task-list">
          ${week.items
            .map((item) => {
              const checked = Boolean(progressState.checked[item.id]);
              return `
              <li class="task-item ${checked ? "done" : ""}" id="li-${item.id}">
                <label>
                  <input type="checkbox" data-task-id="${item.id}" ${checked ? "checked" : ""} />
                  <span>${escapeHtml(item.text)}</span>
                </label>
              </li>`;
            })
            .join("")}
        </ul>
        <div>
          <label class="note-label" for="note-${week.id}">My Reflection Notes (local only, no sensitive data)</label>
          <textarea
            id="note-${week.id}"
            class="week-note-input"
            rows="2"
            data-week-note="${week.id}"
            placeholder="Record what you actually practiced this week..."
          >${escapeHtml(progressState.notes[week.id] || "")}</textarea>
        </div>
      </article>`
    ).join("");

    trackerGrid.querySelectorAll("[data-task-id]").forEach((cb) => {
      cb.addEventListener("change", () => {
        const id = cb.getAttribute("data-task-id");
        progressState.checked[id] = cb.checked;
        const li = document.getElementById(`li-${id}`);
        if (li) li.classList.toggle("done", cb.checked);
        saveProgressState(progressState);
        updateProgressCounters();
      });
    });

    trackerGrid.querySelectorAll("[data-week-note]").forEach((ta) => {
      ta.addEventListener("input", () => {
        const wid = ta.getAttribute("data-week-note");
        progressState.notes[wid] = ta.value;
        saveProgressState(progressState);
      });
    });

    updateProgressCounters();
  }

  const resetProgressBtn = document.getElementById("resetProgressBtn");
  if (resetProgressBtn) {
    resetProgressBtn.addEventListener("click", () => {
      if (!window.confirm("Reset all checked milestones and local notes back to empty?")) {
        return;
      }
      progressState = { checked: {}, notes: {} };
      saveProgressState(progressState);
      renderTracker();
    });
  }

  const exportProgressBtn = document.getElementById("exportProgressBtn");
  if (exportProgressBtn) {
    exportProgressBtn.addEventListener("click", () => {
      const lines = [
        "Snapdragon AI Lab - Challenge #81 Progress Summary",
        "Exported locally from browser (no fabricated data)",
        "=".repeat(52),
        ""
      ];
      WEEKS.forEach((week) => {
        lines.push(week.title);
        week.items.forEach((item) => {
          const mark = progressState.checked[item.id] ? "[x]" : "[ ]";
          lines.push(`  ${mark} ${item.text}`);
        });
        const note = (progressState.notes[week.id] || "").trim();
        lines.push(`  Notes: ${note || "(none recorded yet)"}`);
        lines.push("");
      });
      const blob = new Blob([lines.join("\n")], { type: "text/plain;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "snapdragon_ai_lab_progress.txt";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    });
  }

  renderTracker();
})();
