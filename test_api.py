import requests

url = "http://127.0.0.1:8000/api/evaluate"
payload = {
    "ticket": "SCRUM-5",
    "pr": "https://github.com/EagleEye-xdata/jira_testing/pull/1"
}
try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
