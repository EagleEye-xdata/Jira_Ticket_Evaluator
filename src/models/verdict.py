from pydantic import BaseModel
from typing import List, Optional

class VerdictEvidence(BaseModel):
    source: str
    file: str
    lines: str
    snippet: str
    test_name: Optional[str] = None

class VerdictRequirement(BaseModel):
    id: str
    description: str
    verdict: str
    confidence: float
    summary: str
    evidence: List[VerdictEvidence] = []
    gaps: Optional[str] = None

class OverallVerdict(BaseModel):
    ticket_id: str
    pr_url: str
    overall_verdict: str
    overall_confidence: float
    executive_summary: str
    requirements: List[VerdictRequirement]
    unmapped_changes: Optional[str] = None
    recommendation: str
