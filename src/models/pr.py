from pydantic import BaseModel
from typing import List, Optional

class GitHubPR(BaseModel):
    pr_url: str
    title: str
    description: str
    commits: List[str]
    files_changed: int
    lines_added: int
    lines_removed: int
    diff: str
    comments: List[str]
