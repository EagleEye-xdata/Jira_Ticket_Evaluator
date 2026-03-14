<div align="center">
  <h1>✨ Jira Ticket Evaluator ✨</h1>
  <p><i>An AI-powered multi-agent system that autonomously verifies if Code Pull Requests meet Jira Ticket Acceptance Criteria.</i></p>
</div>

<hr/>

## 🎯 Overview

The **Jira Ticket Evaluator** bridges the gap between Product Management and Engineering by automating code reviews against explicit business requirements. 

Given a Jira Ticket ID and a GitHub Pull Request URL, the platform runs a 4-stage analytical AI pipeline powered by Google Gemini (gemini-2.5-flash) to synthesize the ticket's Acceptance Criteria, parse the code diff modifications, generate synthetic verification tests, and render a final **Pass, Partial**, or **Fail** verdict with a detailed gap analysis.

## 🚀 Features

- **Premium Web Dashboard:** A beautiful, responsive glassmorphism web interface built with pure HTML/CSS/JS to execute evaluations natively from your browser.
- **REST APIs Integration:**
  - Connects instantly to your Atlassian Cloud instance to parse Jira Agile Boards and extract Atlassian Document Format (ADF) ticket descriptions.
  - Interfaces natively with GitHub REST API to pull Commit Logs, Files Changed, Additions/Deletions, and raw Diff outputs.
- **Multi-Agent Pipeline Architecture:**
  1. **Requirements Parser Agent**: Distills verbose Jira tickets into strict, atomic, verifiable acceptance criteria.
  2. **PR Analysis Agent**: Analyzes code diffs and commit messages to verify implementation coverage against the parsed requirements.
  3. **Test Generation Agent**: Generates conceptual automated tests (Unit/Integration/E2E) that should logically pass if the code is correct.
  4. **Verdict Synthesizer**: Correlates everything into a definitive Go/No-Go decision with explicit evidence and missing gaps.
- **FastAPI Backend:** Fully asynchronous, lightweight backend orchestrator powering the dashboard requests.

## 🛠 Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/EagleEye-xdata/jira_testing.git
cd jira-ticket-evaluator
```

**2. Install Python Dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure Environment Variables**
Copy the template `.env.example` into a local `.env` file in the root directory:
```bash
cp .env.example .env
```
Populate the variables in your `.env` file:
- `GEMINI_API_KEY`: Your Google GenAI Studio Key
- `GITHUB_TOKEN`: Classic Personal Access Token with `repo` permissions
- `JIRA_URL`: Your Atlassian domain (e.g., `https://your-domain.atlassian.net`)
- `JIRA_EMAIL`: Your Jira Account Email
- `JIRA_API_TOKEN`: Atlassian Security Token (Ensure there are NO trailing spaces or line breaks)

## 💻 Usage

### Web Dashboard (Recommended)

Start the Uvicorn FastApi server:
```bash
python -m uvicorn server:app --host 127.0.0.1 --port 8000 --reload
```
Navigate to **http://localhost:8000/** in your browser. 
Input your Jira Ticket ID (ex: `SCRUM-5`) and a deep-link to a GitHub Pull Request (ex: `https://github.com/EagleEye-xdata/jira_testing/pull/1`), then click Run!

### Command Line Interface

You can bypass the UI and execute evaluations purely via CLI using `src/main.py`:
```bash
python -m src.main --ticket SCRUM-5 --pr https://github.com/EagleEye-xdata/jira_testing/pull/1
```

For rapid testing against mock data without incurring API costs:
```bash
python -m src.main --local-mock
```

## 🏗 Repository Structure
```
jira-ticket-evaluator/
├── src/
│   ├── agents/          # LLM Prompt Wrappers for Requirements, PR, Test, Verdict
│   ├── models/          # Structured PyDantic Outputs
│   ├── prompts/         # Base Prompt Templates
│   ├── tools/           # External API integration logic (Github, Jira)
│   ├── utils/           # Configuration and log routing
│   └── main.py          # CLI Entrypoint
├── ui/                  # Web Dashboard HTML/CSS/JS Assets
├── examples/            # Static Mock Data for offline testing
├── server.py            # FastAPI ASGI Web Server
├── requirements.txt
└── .env
```
