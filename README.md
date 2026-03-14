<div align="center">

# ✨ Jira Ticket Evaluator

**An AI-powered multi-agent system that autonomously verifies whether a GitHub Pull Request satisfies the Acceptance Criteria of a Jira ticket.**

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green?logo=fastapi)](https://fastapi.tiangolo.com)
[![Google Gemini](https://img.shields.io/badge/Gemini-2.5--flash-orange?logo=google)](https://ai.google.dev)
[![Atlassian Jira](https://img.shields.io/badge/Jira-Cloud-blue?logo=jira)](https://www.atlassian.com/software/jira)
[![GitHub API](https://img.shields.io/badge/GitHub-REST%20API-black?logo=github)](https://docs.github.com/en/rest)

</div>

---

## 🎯 What It Does

The Jira Ticket Evaluator takes two inputs:
- 🎫 A **Jira Ticket ID** (e.g. `SCRUM-8`)
- 🔗 A **GitHub Pull Request URL** (e.g. `https://github.com/owner/repo/pull/2`)

...and outputs a structured **Pass / Partial / Fail** verdict telling you _exactly_ which requirements were met and which weren't — with code-level evidence.

---

## 🖥️ Dashboard Screenshots

### Landing Page
A clean, professional input form where you paste your Jira Ticket ID and GitHub PR URL.

![Dashboard Home](docs/screenshots/dashboard_home.png)

### Live PASS Verdict for SCRUM-8
After running, the header badge instantly updates to show the verdict. Below it, a full Executive Summary is generated describing how the PR mapped to all requirements.

![Dashboard Results - PASS](docs/screenshots/dashboard_results.png)

### Per-Requirement Breakdown
Each Acceptance Criterion is evaluated individually with a Pass/Fail badge, confidence %, reasoning text, and exact file + line number code evidence.

![Requirements Breakdown](docs/screenshots/requirements_breakdown.png)

---

## 🏗 Architecture — 4 AI Agents

```
                 ┌────────────────────────────────────────┐
                 │          Jira Ticket Evaluator          │
                 └─────────────────┬──────────────────────┘
                                   │
           ┌───────────────────────▼───────────────────────┐
           │                                               │
    ┌──────▼──────┐                                 ┌──────▼──────┐
    │ Jira Fetcher│                                 │ GitHub PR   │
    │   (REST API)│                                 │ Fetcher     │
    └──────┬──────┘                                 └──────┬──────┘
           │                                               │
           └───────────────┬───────────────────────────────┘
                           │
               ┌───────────▼───────────┐
               │ 1. Requirements Agent │  → Parses ticket into atomic ACs
               └───────────┬───────────┘
                           │
               ┌───────────▼───────────┐
               │  2. PR Analysis Agent  │  → Maps code changes to each AC
               └───────────┬───────────┘
                           │
               ┌───────────▼───────────┐
               │  3. Test Gen Agent    │  → Generates verification tests
               └───────────┬───────────┘
                           │
               ┌───────────▼───────────┐
               │  4. Verdict Agent     │  → PASS / PARTIAL / FAIL + evidence
               └───────────────────────┘
```

| Agent | Role |
|---|---|
| **Requirements Parser** | Distills Jira descriptions into strict, atomic acceptance criteria |
| **PR Analysis** | Maps diff changes and commit messages to each AC with code references |
| **Test Generation** | Generates conceptual Unit/Integration/E2E tests for verification |
| **Verdict Synthesizer** | Aggregates all signals into a final verdict with confidence scores |

---

## 🛠 Setup & Installation

**1. Clone the repo**
```bash
git clone https://github.com/EagleEye-xdata/Jira_Ticket_Evaluator.git
cd Jira_Ticket_Evaluator
```

**2. Install Python dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure your `.env` file**
```bash
cp .env.example .env
```

Fill in all values in `.env`:
```env
GEMINI_API_KEY=your_google_gemini_api_key
GITHUB_TOKEN=ghp_your_classic_personal_access_token
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your@email.com
JIRA_API_TOKEN=your_atlassian_api_token
```

> ⚠️ **Important:** Make sure `JIRA_API_TOKEN` is on a **single line** with no spaces or line breaks.

---

## 💻 Usage

### ▶ Web Dashboard (Recommended)

```bash
python -m uvicorn server:app --host 127.0.0.1 --port 8000 --reload
```

Open your browser at **http://localhost:8000** and fill in:
- **Jira Ticket ID**: e.g. `SCRUM-8`
- **GitHub PR URL**: e.g. `https://github.com/EagleEye-xdata/jira_testing/pull/2`

### ▶ Command Line Interface

```bash
python -m src.main --ticket SCRUM-8 --pr https://github.com/EagleEye-xdata/jira_testing/pull/2
```

### ▶ Local Mock Mode (No API Keys Needed for Testing)

```bash
python -m src.main --local-mock
```

---

## 📁 Project Structure

```
jira-ticket-evaluator/
├── src/
│   ├── agents/               # 4 Gemini AI agent wrappers
│   │   ├── requirements_agent.py
│   │   ├── pr_analysis_agent.py
│   │   ├── test_gen_agent.py
│   │   └── verdict_agent.py
│   ├── models/               # Pydantic structured output schemas
│   ├── prompts/              # Base prompt templates
│   ├── tools/                # External API integrations
│   │   ├── jira_fetcher.py   # Atlassian REST API
│   │   └── github_fetcher.py # GitHub REST API (diff, commits, files)
│   ├── utils/                # Logging, JSON parsing, config loading
│   └── main.py               # CLI entrypoint
├── ui/                       # Web Dashboard
│   ├── index.html
│   ├── style.css             # Glass + light theme
│   └── app.js
├── server.py                 # FastAPI ASGI server
├── docs/screenshots/         # UI screenshots
├── examples/                 # Mock data for offline testing
├── requirements.txt
└── .env.example
```

---

## 🔒 Security

- `.env` is listed in `.gitignore` — API keys are never committed to version control.
- GitHub tokens require only `repo` (read) permissions.
- Atlassian API tokens are scoped to read-only Jira access.

---

## 📄 License

MIT License — free to use, modify, and distribute.
