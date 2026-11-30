<div align="center">

# 🛡️ SideWatch

### ⏱️ Timing Leakage Measurement Lab

**Can a stopwatch recover a secret?** SideWatch measures it, tests it statistically, and explains the answer.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-local-003B57?logo=sqlite&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-statistics-8CAAE6?logo=scipy&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES%20modules-F7DF1E?logo=javascript&logoColor=black)
![Tests](https://img.shields.io/badge/tests-172%2F172%20at%20last%20QA%20run-brightgreen)
![Scope](https://img.shields.io/badge/targets-localhost%20only-informational)

*Side-Channel Detection and Mitigation · Information Security*

</div>

---

## 🎯 About

Many comparison routines stop at the first wrong byte. A guess that starts correctly therefore takes slightly longer than one that does not, and with enough repetitions that tiny difference can reveal a secret one byte at a time.

**SideWatch is a small, local laboratory that makes this visible.** It runs deliberately contrasting authentication checks (an early-exit comparison and a constant-time `hmac.compare_digest`), repeats the timing many times, and applies an explicit statistical method. Every verdict comes with the evidence, thresholds and reasons behind it, so a reviewer can reproduce and challenge it.

> It is a teaching and security-analysis tool. It measures **simulated comparisons on your own machine** and is not a scanner for real systems.

---

## ✨ Features

|Requirement | What you get |
|---|---|
| **FR-1 Test harness** | Validated input, a fixture whitelist, clear results and audit records |
| **FR-2 Repeated measurements** | Sample size, warm-up runs and a recorded seed; "Run again" reproduces the schedule |
| **FR-3 Statistical comparison** | Paired t-test p-value, confidence interval and effect size |
| **FR-4 Vulnerable and constant-time examples** | Early-exit comparison versus `hmac.compare_digest`, side by side |
| **FR-5 Charts** | Timing distributions, histogram with data table, confidence-interval plot, prefix-sweep chart, effect-size gauge |
| **FR-6 Mitigation recommendations** | Plain-language reasons and fixes attached to every result |

Plus:

-  Three roles (admin, operator, viewer) enforced on the server
-  Append-only, hash-chained audit log that an administrator can verify
-  Sanitized JSON report export with an integrity digest, and a print / save-as-PDF view
-  A 3D, scroll-driven story on the Home page, parallax effects, and full respect for "reduce motion"
-  Skip link, labelled fields, text alternatives for charts, keyboard-friendly dialogs

---

## 🔬 How it works

```mermaid
flowchart LR
    A[🔑 Sign in] --> B[🧪 Test harness<br/>validate input]
    B --> C[🔁 Repeated<br/>measurements]
    C --> D[📐 Statistical<br/>comparison]
    D --> E[⚔️ Vulnerable vs<br/>constant-time]
    E --> F[📊 Charts]
    F --> G[🛠️ Verdict and<br/>recommendations]
    G --> H[(🧾 Audit log<br/>and report)]
```

1. An authorized user submits a measurement for a whitelisted fixture.
2. The server validates and normalizes it, then runs the engine.
3. The engine times a guess against a control, repeats it, and computes p-value, confidence interval and effect size.
4. Rules decide **leak detected**, **no leak detected** or **inconclusive**, and the reasons are stored with the result.
5. The browser shows the verdict, charts and recommendations. Everything is audited and can be exported.

---

## 🧱 Architecture

| Layer | Where | Responsibility |
|---|---|---|
|  Browser interface | `frontend/` | Validated input and explainable output. No security logic lives only here |
|  API and service layer | `backend/app/api`, `services` | Authentication, authorization, business rules, safe errors |
|  Security engine | `engine/` | Measurement, statistics, decision rules, recommendations |
|  Repository layer | `backend/app/repositories` | Application records and append-only audit events |
|  Test fixtures | `engine/fixtures.py` | Safe, synthetic sample inputs |

The full data-flow diagram, trust boundaries and threat model are in [`document.md`](document.md).

---

## 🧰 Tech stack

| Area | Technology |
|---|---|
|  Language | Python 3.12 |
|  API | FastAPI, Uvicorn |
|  Data | SQLAlchemy 2, SQLite |
|  Passwords | Argon2 (`argon2-cffi`) |
|  Statistics | NumPy, SciPy, pandas |
|  Frontend | Plain HTML, CSS and JavaScript (ES modules). No build step, no CDN |
|  Testing | pytest, httpx |
|  Packaging | `requirements.lock`, optional Docker and Compose |

---

## 📁 Project structure

```text
SideWatch/
├── backend/
│   ├── app/
│   │   ├── api/           
│   │   ├── core/          
│   │   ├── models/       
│   │   ├── repositories/
│   │   ├── schemas/    
│   │   └── services/    
│   └── tests/             
├── engine/                
├── frontend/
│   ├── css/style.css
│   └── js/          
├── scripts/             
├── docs/                
├── document.md           
├── PACKAGING.md     
├── requirements.txt      
├── requirements.lock       
├── Dockerfile
└── docker-compose.yml
```

---

## 🚀 Quick start

> ✅ Verified on **Python 3.12** and **Windows**. Other platforms should work but have not been verified.

**1️⃣ Create the environment and install dependencies** (PowerShell, from the project root)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
```

**2️⃣ Create your private configuration**

```powershell
.\.venv\Scripts\python.exe -m scripts.init_env
```

This writes a `.env` with a generated secret, and never overwrites an existing one.

**3️⃣ Create the first administrator** (the password is typed at a hidden prompt)

```powershell
.\.venv\Scripts\python.exe -m scripts.seed_admin --username admin
```

**4️⃣ Start the app**

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

**5️⃣ Open it** 👉 <http://127.0.0.1:8000/> and sign in.

| 🔗 Address | What it is |
|---|---|
| <http://127.0.0.1:8000/> | The web interface |
| <http://127.0.0.1:8000/api/docs> | Interactive API documentation |
| <http://127.0.0.1:8000/api/health> | Health check |

🐧 On Linux or macOS use `.venv/bin/python` instead of `.\.venv\Scripts\python.exe`.

🔁 To restart, press `Ctrl+C` and run step 4 again. Keep the same `.env` secret, because sessions and the audit chain depend on it.

### ⚙️ Configuration

| Variable | Default | Meaning |
|---|---|---|
| `SECRET_KEY` | generated | Private signing secret, at least 32 characters |
| `APP_ENV` | `development` | Runtime mode |
| `DATABASE_URL` | `sqlite:///./data/sidewatch.db` | Local database |
| `SESSION_TTL_MINUTES` | `30` | Session lifetime |
| `MAX_BODY_BYTES` | `65536` | Largest accepted request body |

---

## 🐳 Docker (optional)

```powershell
python scripts/init_env.py
docker compose up --build -d --wait
docker compose exec app python -m scripts.seed_admin --username admin
```

Open <http://127.0.0.1:8000/>. The container binds to localhost and keeps its database in a named volume. If port 8000 is occupied, set `$env:SIDEWATCH_PORT = '8001'` before running Compose in PowerShell and open <http://127.0.0.1:8001/>. See [PACKAGING.md](PACKAGING.md#docker-path) for the verification checklist.

---

### Verify password hashing and engine verdicts

After building the image, run these checks from the project root. The tests use sample passwords and fixed timing data.

```powershell
docker compose run --rm --no-deps app python -m pytest -q backend/tests/test_security.py
docker compose run --rm --no-deps app python -m pytest -q backend/tests/test_engine.py -k statistical_decision
```

## 🖥️ Using the app

### 👥 Roles

| Action | 👑 admin | 🧑‍🔬 operator | 👁️ viewer |
|---|:---:|:---:|:---:|
| Run measurements | ✅ | ✅ | ❌ |
| See results and export reports | All | Own | Completed only |
| Read the rules | ✅ | ✅ | ❌ |
| Change rules and thresholds | ✅ | ❌ | ❌ |
| Create users, reset passwords | ✅ | ❌ | ❌ |
| Read and verify the audit log | ✅ | ❌ | ❌ |

### 🗺️ A quick tour

1.  **Home**: scroll through the story, then start from a ready-made example.
2.  **New measurement**: pick a single run, a **prefix sweep** (1, 4 and 32 correct bytes) or a **face-off** (vulnerable versus constant-time).
3.  **Result**: read the verdict, the chart, the three rule checks and the recommendations.
4.  **Run again** with the same seed to reproduce the schedule.
5.  **History**: filter, then pick two runs to **Compare**.
6.  **Export report** or **Print / save as PDF**.
7.  **Rules** (admin): change a threshold with confirmation, repeat the test, and see the change in the **Audit log**.

📘 Details: [`docs/USER_GUIDE.md`](docs/USER_GUIDE.md) · 🎬 Demo script: [`docs/DEMO.md`](docs/DEMO.md)

---

## ⚖️ How a verdict is decided

Rule `paired_timing_leakage` (rule version 1, engine version 1.0.0). The thresholds live in the database and are copied into every result so it can be reproduced.

|  Threshold | Default | Range | Meaning |
|---|---|---|---|
| `alpha` | 0.01 | 0.0001 to 0.1 | Significance level of the paired t-test |
| `min_effect_size` | 0.2 | 0 to 5 | Smallest effect (Cohen's dz) treated as meaningful |
| `ci_level` | 0.99 | 0.8 to 0.999 | Confidence level of the interval |

| Verdict | Condition |
|---|---|
| 🔴 **Leak detected** | p-value below `alpha`, **and** the interval excludes zero, **and** the effect size is at least `min_effect_size` |
| 🟢 **No leak detected** | p-value at or above `alpha`, **and** the interval contains zero, **and** the effect size is at most `min_effect_size` |
| 🟡 **Inconclusive** | Anything else, such as a significant but tiny effect, or noisy data |

> 💡 Severity (`high`, `medium`, `low`, `info`) describes how large the timing difference is relative to its noise. It does not measure how exploitable a leak would be in a real system.

---

## 🧪 Fixtures

All fixtures are 32 bytes long and compare against one public demo reference value (not a secret).

| Fixture | Meaning |
|---|---|
| `no_match` | Control, differs at the first byte |
| `prefix_1` | Matches one leading byte |
| `prefix_4` | Matches four leading bytes |
| `full_match` | Matches all 32 bytes |
| `prefix_1_jitter` | One-byte prefix with 250 ns Gaussian measurement jitter |
| `prefix_4_jitter` | Four-byte prefix with the same jitter |

Anything not on this whitelist is rejected before the engine runs.

---

## 🔌 API overview

Base path `/api`. Interactive documentation is at `/api/docs`. State-changing requests need the `X-CSRF-Token` header.

| Area | Endpoints |
|---|---|
|  Auth | `POST /auth/login`, `POST /auth/logout`, `GET /auth/me`, `GET /auth/csrf`, `POST /auth/change-password` |
|  Users (admin) | `GET /users`, `POST /users`, `PATCH /users/{id}/active`, `POST /users/{id}/reset-password` |
|  Measurements | `GET /fixtures`, `POST /submissions`, `GET /submissions`, `GET /submissions/{id}`, `GET /submissions/{id}/result`, `GET /submissions/{id}/report` |
|  Rules | `GET /rules`, `PUT /rules/{key}` (admin, confirmation required) |
|  Audit (admin) | `GET /audit`, `GET /audit/verify` |
|  Health | `GET /health` |

Errors use stable codes (for example `ACCESS_DENIED`, `CSRF_FAILED`) and never expose stack traces.

---

## 🔐 Security features

- Argon2 password hashing, session expiry, lockout after repeated failures
- HttpOnly session cookie plus CSRF token on every state-changing request
- Server-side role checks. A record you may not see returns the same 404 as one that does not exist
- Rate limits on sign-in, password change, submissions and report export
- Strict input validation, server-generated identifiers, parameterized queries
- No inline scripts or styles, strict Content-Security-Policy, no third-party hosts
- Redaction of secrets and unnecessary personal data in logs and reports
- Hash-chained audit log, verifiable from the interface
- Localhost-only targets with a whitelist of synthetic fixtures

---

## ✅ Testing and QA

```powershell
# Full automated test suite
.\.venv\Scripts\python.exe -m pytest -q

# Mandatory evaluation cases T1 to T6
.\.venv\Scripts\python.exe -m engine.evaluation

# End-to-end packaging smoke check (disposable database, real server)
.\.venv\Scripts\python.exe -m scripts.smoke

# Tests plus T1-T6 with saved evidence under artifacts/qa/
.\.venv\Scripts\python.exe -m scripts.qa
```

| Evaluation case | What it demonstrates |
|---|---|
| **T1** | Sample-size sensitivity |
| **T2** | Jitter |
| **T3** | Prefix guesses |
| **T4** | Constant-time comparison |
| **T5** | Confidence intervals |
| **T6** | Reproducibility |
| **T-final** | Malformed or oversized input, unauthorized requests, repeated submission, safe failure, recovery after restart |

📈 At the last recorded QA run (revision `d651d53`, Python 3.12.10, Windows 11) the suite passed **172 of 172** tests and all six T1-T6 checks. Frontend contract tests were added afterwards, so re-run the suite to confirm the current total.

🗂️ Evidence and how to read it: [`docs/QA_REPORT.md`](docs/QA_REPORT.md) · [`docs/evidence/`](docs/evidence/README.md) · [`scripts/QA.md`](scripts/QA.md)

---

## 📚 Documentation

| 📄 File | Contents |
|---|---|
| [`Document.md`](Document.md) | Full project document: architecture, data flow, threat model, API, rules, interface, QA (Parts 1 to 4) |
| [`PACKAGING.md`](Packaging.md) | Setup, restart, backup, smoke check, Docker checklist |
| [`docs/USER_GUIDE.md`](docs/USER_GUIDE.md) | User and administrator guide |
| [`docs/DEMO.md`](docs/DEMO.md) | 14-minute demonstration script |
| [`docs/QA_REPORT.md`](docs/QA_REPORT.md) | Final QA report and findings |
| [`scripts/QA.md`](scripts/QA.md) | QA automation guide |

---

## ⚠️ Limitations and ethics

- **Local use only.** The lab measures built-in synthetic fixtures on your machine. Do not use real passwords, personal records or external systems as targets.
- **A clean result is not proof.** A "no leak detected" verdict means none was found at this sample size and noise level, never that the code is constant-time. Keep using a vetted constant-time comparison.
- **Timing is noisy.** Background load, small samples and multiple comparisons can cause misses or false alerts. A seed reproduces the schedule and injected jitter, not wall-clock timing.
- A report digest detects accidental edits, but it is not a signature.
- No new interactive browser or accessibility rehearsal was run as part of the automated QA.
- Passing tests are not a complete security certification.

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `GET /api/auth/me 401` in the server log on page load | Normal. The page checks for an existing session and shows the sign-in screen when there is none |
| Sessions or the audit check fail after changing `.env` | Restore the original `SECRET_KEY`. Sessions and the audit chain depend on it |
| Old styles or scripts after an update | Hard refresh the page with `Ctrl+F5` |
| "Too many requests" | Wait a minute. Sign-in, submissions and exports are rate-limited |
| Account locked | An administrator can reset the password from **Users**, which clears the lockout |
| `pip check` problems | Install from `requirements.lock` into a fresh virtual environment |
| Database moved or restored | Stop the app, restore `data/sidewatch.db` together with its matching `.env`, restart, then verify the audit chain as administrator |

---

## 👥 Team

| Role | Owner | Work |
|---|---|---|
| Member A | Backend, data and authentication | API, database, sessions, roles, audit chain |
| Member B | Security engine and evaluation fixtures | Measurement, statistics, decision rules, T1-T6 |
| Member C | Frontend, reporting and integration | Interface, charts, history, reports, story and motion |
| Member D | Automation, security testing, packaging, QA | Test suite, smoke and QA runners, packaging, evidence |

---

<div align="center">

🛡️ **SideWatch** · Built for learning, measured with care, kept on localhost.

</div>
