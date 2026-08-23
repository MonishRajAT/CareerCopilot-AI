from typing import Any
from pydantic import BaseModel

class AnalysisData(BaseModel):
    resume_skills: str
    jd_skills: str
    skill_gap: str
    match_score: str
    interview_questions: str
    roadmap: str

class AnalysisResponse(BaseModel):
    status: str
    message: str
    data: AnalysisData