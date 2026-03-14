import os
import requests
from typing import Dict, Any
from requests.auth import HTTPBasicAuth

def fetch_jira_ticket(ticket_url_or_id: str) -> Dict[str, Any]:
    """
    Fetches Jira Ticket metadata and description via REST.
    """
    jira_url = os.environ.get("JIRA_URL")
    if jira_url and '?' in jira_url:
        jira_url = jira_url.split('?')[0] # clean URL
        
    jira_email = os.environ.get("JIRA_EMAIL")
    jira_api_token = os.environ.get("JIRA_API_TOKEN")

    if not jira_url or not jira_email or not jira_api_token:
        raise ValueError("Missing JIRA_URL, JIRA_EMAIL, or JIRA_API_TOKEN in .env")

    # If it's a URL, extract the ID, else assume it's the ID
    ticket_id = ticket_url_or_id
    if "browse/" in ticket_url_or_id:
        ticket_id = ticket_url_or_id.split("browse/")[-1].split("?")[0]
        
    jira_url = jira_url.rstrip("/")
    api_url = f"{jira_url}/rest/api/3/issue/{ticket_id}"
    
    auth = HTTPBasicAuth(jira_email, jira_api_token)
    headers = {"Accept": "application/json"}
    
    print(f"Fetching Jira Ticket {ticket_id}...")
    response = requests.get(api_url, headers=headers, auth=auth)
    response.raise_for_status()
    
    data = response.json()
    fields = data.get("fields", {})
    description = fields.get("description", "")
    
    # Parse Atlassian Document Format (ADF)
    def extract_text_from_adf(adf_content):
        if not adf_content or not isinstance(adf_content, dict):
            return str(adf_content)
        texts = []
        if "content" in adf_content:
            for item in adf_content["content"]:
                if isinstance(item, dict):
                    if item.get("type") == "text":
                        texts.append(item.get("text", ""))
                    else:
                        texts.append(extract_text_from_adf(item))
        return " ".join(texts)
    
    if isinstance(description, dict):
        description = extract_text_from_adf(description)
        
    return {
        "key": data.get("key"),
        "title": fields.get("summary", ""),
        "description": description,
        "type": fields.get("issuetype", {}).get("name", "")
    }
