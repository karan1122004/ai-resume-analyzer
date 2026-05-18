from pydantic import BaseModel
from typing import List, Optional

class ResumeUploadResponse(BaseModel):
    id: str
    filename: str
    extracted_text: str

class SkillMatch(BaseModel):
    skill: str
    matched: bool

class ATSScoreResponse(BaseModel):
    score: float
    matched_skills: List[str]
    missing_skills: List[str]

class JobResponse(BaseModel):
    id: str
    title: str
    company: str
    description: str
    similarity_score: float
