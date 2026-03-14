import argparse
import json
from google import genai
import os

from src.utils.config import load_environment
from src.utils.logger import get_logger
from src.tools.jira_fetcher import fetch_jira_ticket
from src.tools.github_fetcher import fetch_github_pr

from src.agents.requirements_agent import run_requirements_agent
from src.agents.pr_analysis_agent import run_pr_analysis_agent
from src.agents.test_gen_agent import run_test_gen_agent
from src.agents.verdict_agent import run_verdict_agent

logger = get_logger("JiraEvaluator")

def main():
    parser = argparse.ArgumentParser(description="AI-powered Jira Ticket Evaluator")
    parser.add_argument("--ticket", type=str, help="Jira Ticket ID or URL")
    parser.add_argument("--pr", type=str, help="GitHub PR URL")
    parser.add_argument("--local-mock", action="store_true", help="Run with local mock data from examples/")
    
    args = parser.parse_args()
    
    env = load_environment()
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    
    logger.info("Starting up Jira Ticket Evaluator pipeline...")
    
    if args.local_mock:
        # Load the mock payload examples
        with open("examples/feature_request/jira_ticket.json", "r") as f:
            jira_data = json.load(f)
        with open("examples/feature_request/pr_data.json", "r") as f:
            pr_data = json.load(f)
    else:
        if not args.ticket or not args.pr:
            logger.error("Must provide --ticket and --pr arguments unless using --local-mock")
            return
            
        jira_data = fetch_jira_ticket(args.ticket)
        pr_data = fetch_github_pr(args.pr)
        
    logger.info(f"Processing Ticket: {jira_data.get('key')} and PR: {pr_data.get('pr_url')}")
    
    # Run the Agents Pipeline
    requirements = run_requirements_agent(client, jira_data)
    coverage = run_pr_analysis_agent(client, requirements, pr_data)
    tests = run_test_gen_agent(client, requirements, coverage)
    verdict = run_verdict_agent(client, requirements, coverage, tests)
    
    print("\\n===========================================")
    print("          FINAL VERDICT REPORT           ")
    print("===========================================\\n")
    print(json.dumps(verdict, indent=2))
    
    # Save verdict output
    with open("examples/feature_request/expected_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2)

if __name__ == "__main__":
    main()
