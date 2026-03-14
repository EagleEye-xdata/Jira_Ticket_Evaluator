from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import uvicorn
from google import genai

from src.utils.config import load_environment
from src.utils.logger import get_logger
from src.tools.jira_fetcher import fetch_jira_ticket
from src.tools.github_fetcher import fetch_github_pr

from src.agents.requirements_agent import run_requirements_agent
from src.agents.pr_analysis_agent import run_pr_analysis_agent
from src.agents.test_gen_agent import run_test_gen_agent
from src.agents.verdict_agent import run_verdict_agent

app = FastAPI()
logger = get_logger("JiraEvaluator")

class EvalRequest(BaseModel):
    ticket: str
    pr: str

# Static files must be mounted last so they don't override the API routes

@app.post("/api/evaluate")
def evaluate(req: EvalRequest):
    try:
        env = load_environment()
        client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
        
        logger.info(f"API Request to process Ticket: {req.ticket} and PR: {req.pr}")
        
        # Clean inputs of accidental spaces
        safe_ticket = req.ticket.strip()
        safe_pr = req.pr.strip()
        
        jira_data = fetch_jira_ticket(safe_ticket)
        pr_data = fetch_github_pr(safe_pr)
        
        requirements = run_requirements_agent(client, jira_data)
        coverage = run_pr_analysis_agent(client, requirements, pr_data)
        tests = run_test_gen_agent(client, requirements, coverage)
        verdict = run_verdict_agent(client, requirements, coverage, tests)
        
        return verdict
    except Exception as e:
        logger.error(f"Error during evaluation: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Mount static files at root
app.mount("/", StaticFiles(directory="ui", html=True), name="ui")

if __name__ == "__main__":
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
