from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
from datetime import datetime
from uuid import UUID


# Candidate Schemas
class CandidateBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None


class CandidateCreate(CandidateBase):
    resume_url: Optional[str] = None
    source: Optional[str] = "direct"


class CandidateUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    current_stage: Optional[str] = None
    status: Optional[str] = None


class CandidateScore(BaseModel):
    overall_score: float
    skill_match_score: float
    experience_score: float
    education_score: float
    breakdown: Dict[str, Any]


class CandidateResponse(CandidateBase):
    candidate_id: UUID
    tenant_id: UUID
    resume_url: Optional[str]
    parsed_data: Optional[Dict[str, Any]]
    overall_score: Optional[float]
    skill_match_score: Optional[float]
    current_stage: str
    source: Optional[str]
    status: str
    applied_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


class CandidateList(BaseModel):
    candidates: list[CandidateResponse]
    total: int
    page: int
    page_size: int
