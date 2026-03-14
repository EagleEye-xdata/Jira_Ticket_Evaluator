import requests
import os
from dotenv import load_dotenv

load_dotenv()

jira_url = os.environ.get("JIRA_URL")
jira_email = os.environ.get("JIRA_EMAIL")
jira_api_token = os.environ.get("JIRA_API_TOKEN")

# Clean the URL if it has query parameters
if "?" in jira_url:
    jira_url = jira_url.split("?")[0]

issue_key = "SCRUM-5"
url = f"{jira_url}/rest/api/3/issue/{issue_key}"

print(f"Connecting to: {url}")
print(f"Email: {jira_email}")
print(f"Token length: {len(jira_api_token) if jira_api_token else 0}")

auth = (jira_email, jira_api_token)
headers = {
    "Accept": "application/json"
}

try:
    response = requests.get(url, headers=headers, auth=auth)
    print(f"Status Code: {response.status_code}")
    if response.status_code != 200:
        print(f"Response: {response.text}")
    else:
        print("Success! We connected.")
except Exception as e:
    print(f"Exception: {e}")
