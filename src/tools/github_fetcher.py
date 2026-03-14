import os
import requests
import re
from typing import Dict, Any

def fetch_github_pr(pr_url: str) -> Dict[str, Any]:
    """
    Fetches PR metadata and diff from GitHub via REST API.
    Expects format: https://github.com/{owner}/{repo}/pull/{pull_number}
    """
    token = os.environ.get("GITHUB_TOKEN")
    headers = {
        "Accept": "application/vnd.github.v3+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
        
    match = re.search(r"github\.com/([^/]+)/([^/]+)/pull/(\d+)", pr_url)
    if not match:
        raise ValueError("Invalid GitHub PR URL. Must be in format: https://github.com/{owner}/{repo}/pull/{number}")
        
    owner, repo, pull_number = match.groups()
    base_url = f"https://api.github.com/repos/{owner}/{repo}"
    
    print(f"Fetching GitHub PR #{pull_number} from {owner}/{repo}...")
    
    # 1. Fetch PR details
    pr_response = requests.get(f"{base_url}/pulls/{pull_number}", headers=headers)
    pr_response.raise_for_status()
    pr_data = pr_response.json()
    
    # 2. Fetch Commits
    commits_response = requests.get(f"{base_url}/pulls/{pull_number}/commits", headers=headers)
    commits_response.raise_for_status()
    commits_data = commits_response.json()
    commit_messages = [commit["commit"]["message"] for commit in commits_data]
    
    # 3. Fetch diff
    diff_headers = headers.copy()
    diff_headers["Accept"] = "application/vnd.github.v3.diff"
    diff_response = requests.get(f"{base_url}/pulls/{pull_number}", headers=diff_headers)
    diff_response.raise_for_status()
    diff_content = diff_response.text

    return {
        "pr_url": pr_url,
        "title": pr_data.get("title", ""),
        "description": pr_data.get("body", "") or "",
        "commits": commit_messages,
        "files_changed": pr_data.get("changed_files", 0),
        "lines_added": pr_data.get("additions", 0),
        "lines_removed": pr_data.get("deletions", 0),
        "diff": diff_content,
        "comments": []
    }
