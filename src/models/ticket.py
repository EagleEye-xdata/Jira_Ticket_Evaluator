from pydantic import BaseModel
from typing import List, Optional

class JiraTicket(BaseModel):
    key: str
    title: str
    description: str
    acceptance_criteria: List[str]
    ticket_type: str
    priority: str
    status: str
