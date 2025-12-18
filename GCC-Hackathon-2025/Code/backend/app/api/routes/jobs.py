from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.auth import get_current_active_user, require_role
from app.models.user import User
from app.models.job import Job
from app.schemas.job import JobCreate, JobUpdate, JobResponse, JobList
import uuid

router = APIRouter()


@router.post("/", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def create_job(
    job_data: JobCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["hiring_manager", "admin"]))
):
    """
    Create a new job posting
    """
    new_job = Job(
        job_id=uuid.uuid4(),
        tenant_id=current_user.tenant_id,
        title=job_data.title,
        department=job_data.department,
        description=job_data.description,
        hiring_manager_id=job_data.hiring_manager_id,
        required_skills=job_data.required_skills,
        experience_min=job_data.experience_min,
        experience_max=job_data.experience_max,
        salary_min=job_data.salary_min,
        salary_max=job_data.salary_max,
        positions=job_data.positions,
        priority=job_data.priority
    )
    
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    
    return new_job


@router.get("/", response_model=JobList)
async def get_jobs(
    skip: int = 0,
    limit: int = 50,
    status: Optional[str] = None,
    department: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get list of jobs with filtering and pagination
    """
    query = db.query(Job).filter(Job.tenant_id == current_user.tenant_id)
    
    if status:
        query = query.filter(Job.status == status)
    if department:
        query = query.filter(Job.department == department)
    
    query = query.order_by(Job.created_date.desc())
    
    total = query.count()
    jobs = query.offset(skip).limit(limit).all()
    
    return {
        "jobs": jobs,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(
    job_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get job by ID
    """
    job = db.query(Job).filter(
        Job.job_id == job_id,
        Job.tenant_id == current_user.tenant_id
    ).first()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return job


@router.put("/{job_id}", response_model=JobResponse)
async def update_job(
    job_id: str,
    job_update: JobUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["hiring_manager", "admin"]))
):
    """
    Update job posting
    """
    job = db.query(Job).filter(
        Job.job_id == job_id,
        Job.tenant_id == current_user.tenant_id
    ).first()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    update_data = job_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(job, field, value)
    
    db.commit()
    db.refresh(job)
    
    return job


@router.get("/{job_id}/pipeline")
async def get_job_pipeline(
    job_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get hiring funnel metrics for a specific job
    """
    from app.models.candidate import Candidate
    from sqlalchemy import func
    
    job = db.query(Job).filter(
        Job.job_id == job_id,
        Job.tenant_id == current_user.tenant_id
    ).first()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Get candidate counts by stage
    # Note: In real implementation, you'd link candidates to jobs via application table
    # For demo, we'll show sample structure
    
    stages = ["applied", "screening", "interview", "offer", "hired", "rejected"]
    pipeline = {}
    
    for stage in stages:
        count = db.query(func.count(Candidate.candidate_id)).filter(
            Candidate.tenant_id == current_user.tenant_id,
            Candidate.current_stage == stage
        ).scalar()
        pipeline[stage] = count or 0
    
    return {
        "job_id": job_id,
        "job_title": job.title,
        "pipeline": pipeline,
        "total_candidates": sum(pipeline.values())
    }
