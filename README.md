# Jira Ticket Evaluator 🚀

An AI-powered system that automatically evaluates GitHub Pull Requests against their originating Jira tickets to determine if all acceptance criteria have been met.

## Architecture

1. **Requirements Parser**: Synthesizes structured logic from Jira descriptions.
2. **PR Analysis**: Analyases code diffs.
3. **Test Generation**: Generates automated verification.
4. **Verdict Synthesizer**: Determines Pass/Partial/Fail.

## Setup

1. Copy `.env.example` to `.env` and fill in API keys
2. Install dependencies: `pip install -r requirements.txt`
3. Check `docs/demo_script.md` for execution steps.

## Usage

```bash
python -m src.main --ticket AUTH-101 --pr https://github.com/company/repo/pull/42
```

To run with local mock data (recommended for quick evaluation):
```bash
python -m src.main --local-mock
```
