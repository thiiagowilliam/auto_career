from pydantic import BaseModel, Field
from typing import List

class Job(BaseModel):
    job_id: str
    title: str
    company: str
    tech_stack_required: List[str] = Field(..., alias="tech_stack_required")
    soft_skills_required: List[str] = Field(..., alias="soft_skills_required")
    hidden_challenges: str
