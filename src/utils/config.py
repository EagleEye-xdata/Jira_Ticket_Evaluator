import os
from dotenv import load_dotenv

def load_environment():
    """Loads environment variables from .env and validates essential keys."""
    load_dotenv(override=True)
    
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if not anthropic_key:
        raise ValueError("Missing ANTHROPIC_API_KEY in environment variables or .env file.")
    
    return {
        "anthropic_key": anthropic_key,
        "github_token": os.environ.get("GITHUB_TOKEN"),
        "jira_url": os.environ.get("JIRA_URL"),
        "jira_email": os.environ.get("JIRA_EMAIL"),
        "jira_api_token": os.environ.get("JIRA_API_TOKEN")
    }
