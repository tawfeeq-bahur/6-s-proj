from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


# Job Schemas
class JobBase(BaseModel):
    title: str
    department: Optional[str] = None
    description: Optional[str] = None
    required_skills: Optional[List[str]] = None
    experience_min: Optional[int] = None
    experience_max: Optional[int] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None


class JobCreate(JobBase):
    hiring_manager_id: UUID
    positions: int = 1
    priority: str = "normal"


class JobUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None


class JobResponse(JobBase):
    job_id: UUID
    tenant_id: UUID
    hiring_manager_id: UUID
    positions: int
    status: str
    priority: str
    created_date: datetime
    
    class Config:
        from_attributes = True


class JobList(BaseModel):
    jobs: List[JobResponse]
    total: int
    page: int
    page_size: int
