from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class ResearchTask(BaseModel):
    objective: str
    constraints: Optional[List[str]] = Field(default_factory=list)
    context: Optional[str] = None

class IssueNode(BaseModel):
    id: str
    title: str
    description: str
    children: List['IssueNode'] = Field(default_factory=list)
    is_mece: bool = True

class Hypothesis(BaseModel):
    issue_id: str
    statement: str
    supporting_evidence_needed: List[str]
    is_validated: Optional[bool] = None

class ResearchFinding(BaseModel):
    source_url: str
    title: str
    content: str
    relevance_score: float
    key_points: List[str]

class SynthesisReport(BaseModel):
    objective: str
    key_findings: List[str]
    validated_hypotheses: List[Hypothesis]
    rejected_hypotheses: List[Hypothesis]
    recommendations: List[str]
    next_steps: List[str]
