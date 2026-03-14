from pydantic import BaseModel
from typing import Optional

class Criterion(BaseModel):
    id: str
    description: str
    criterion_type: str
    implicit: bool
    testable: bool
    notes: Optional[str] = None
