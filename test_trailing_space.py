import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)

jira_url = os.environ.get("JIRA_URL")
if jira_url and '?' in jira_url:
    jira_url = jira_url.split('?')[0]
jira_url = jira_url.rstrip("/")

jira_email = os.environ.get("JIRA_EMAIL")
jira_api_token = os.environ.get("JIRA_API_TOKEN")

ticket_id = "SCRUM-5 " # Intentionally trailing space
api_url = f"{jira_url}/rest/api/3/issue/{ticket_id}"
auth = (jira_email, jira_api_token)
headers = {"Accept": "application/json"}

print(f"URL: {api_url}")
response = requests.get(api_url, headers=headers, auth=auth)
print(f"Status: {response.status_code}")
if response.status_code != 200:
    print(response.text)
