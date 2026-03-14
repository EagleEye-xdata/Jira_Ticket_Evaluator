from src.utils.config import load_environment
from src.tools.github_fetcher import fetch_github_pr
import json

def test():
    load_environment()
    # Test with a known tiny PR from a public repo (for example, a random pr)
    pr_url = "https://github.com/fastapi/fastapi/pull/1"
    try:
        data = fetch_github_pr(pr_url)
        print("Successfully fetched PR!")
        print(f"Title: {data['title']}")
        print(f"Files Changed: {data['files_changed']}")
        print(f"Commits: {len(data['commits'])}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test()
