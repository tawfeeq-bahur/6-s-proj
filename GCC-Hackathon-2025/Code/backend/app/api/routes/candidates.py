from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.auth import get_current_active_user, require_role
from app.models.user import User
from app.models.candidate import Candidate
from app.models.job import Job
from app.schemas.candidate import (
    CandidateCreate,
    CandidateUpdate,
    CandidateResponse,
    CandidateList,
    CandidateScore
)
from app.services.resume_parser import resume_parser
from app.services.candidate_scoring import scoring_service
import uuid
import os
import shutil

router = APIRouter()


@router.post("/", response_model=CandidateResponse, status_code=status.HTTP_201_CREATED)
async def create_candidate(
    candidate_data: CandidateCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["recruiter", "admin"]))
):
    """
    Create a new candidate
    """
    new_candidate = Candidate(
        candidate_id=uuid.uuid4(),
        tenant_id=current_user.tenant_id,
        name=candidate_data.name,
        email=candidate_data.email,
        phone=candidate_data.phone,
        resume_url=candidate_data.resume_url,
        source=candidate_data.source
    )
    
    db.add(new_candidate)
    db.commit()
    db.refresh(new_candidate)
    
    return new_candidate


@router.post("/upload-resume")
async def upload_resume_and_parse(
    file: UploadFile = File(...),
    job_id: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["recruiter", "admin"]))
):
    """
    Upload resume, parse it with AI, and auto-score against job if provided
    """
    # Save uploaded file
    upload_dir = "uploads/resumes"
    os.makedirs(upload_dir, exist_ok=True)
    
    file_id = str(uuid.uuid4())
    file_ext = os.path.splitext(file.filename)[1]
    file_path = f"{upload_dir}/{file_id}{file_ext}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # Parse resume with AI
        parsed_data = resume_parser.parse_resume(file_path)
        
        # Create candidate
        new_candidate = Candidate(
            candidate_id=uuid.uuid4(),
            tenant_id=current_user.tenant_id,
            name=parsed_data.get("name", "Unknown"),
            email=parsed_data.get("email"),
            phone=parsed_data.get("phone"),
            resume_url=file_path,
            parsed_data=parsed_data
        )
        
        # If job_id provided, calculate score
        if job_id:
            job = db.query(Job).filter(Job.job_id == job_id).first()
            if job:
                job_requirements = {
                    "required_skills": job.required_skills or [],
                    "experience_min": job.experience_min,
                    "experience_max": job.experience_max,
                    "salary_max": float(job.salary_max) if job.salary_max else None
                }
                
                score_result = scoring_service.score_candidate(
                    parsed_data,
                    job_requirements
                )
                
                new_candidate.overall_score = score_result["overall_score"]
                new_candidate.skill_match_score = score_result["breakdown"]["skill_match"]["score"]
                new_candidate.experience_score = score_result["breakdown"]["experience_fit"]["score"]
                new_candidate.education_score = score_result["breakdown"]["education_match"]["score"]
        
        db.add(new_candidate)
        db.commit()
        db.refresh(new_candidate)
        
        return {
            "candidate_id": new_candidate.candidate_id,
            "name": new_candidate.name,
            "email": new_candidate.email,
            "parsed_data": parsed_data,
            "overall_score": new_candidate.overall_score,
            "message": "Resume uploaded and parsed successfully"
        }
        
    except Exception as e:
        # Clean up file on error
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Resume parsing failed: {str(e)}"
        )


@router.get("/", response_model=CandidateList)
async def get_candidates(
    skip: int = 0,
    limit: int = 50,
    stage: Optional[str] = None,
    status: Optional[str] = None,
    min_score: Optional[float] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get list of candidates with filtering and pagination
    """
    query = db.query(Candidate).filter(Candidate.tenant_id == current_user.tenant_id)
    
    # Apply filters
    if stage:
        query = query.filter(Candidate.current_stage == stage)
    if status:
        query = query.filter(Candidate.status == status)
    if min_score:
        query = query.filter(Candidate.overall_score >= min_score)
    
    # Order by score descending
    query = query.order_by(Candidate.overall_score.desc())
    
    total = query.count()
    candidates = query.offset(skip).limit(limit).all()
    
    return {
        "candidates": candidates,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/{candidate_id}", response_model=CandidateResponse)
async def get_candidate(
    candidate_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get candidate by ID
    """
    candidate = db.query(Candidate).filter(
        Candidate.candidate_id == candidate_id,
        Candidate.tenant_id == current_user.tenant_id
    ).first()
    
    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found"
        )
    
    return candidate


@router.put("/{candidate_id}", response_model=CandidateResponse)
async def update_candidate(
    candidate_id: str,
    candidate_update: CandidateUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["recruiter", "admin"]))
):
    """
    Update candidate information
    """
    candidate = db.query(Candidate).filter(
        Candidate.candidate_id == candidate_id,
        Candidate.tenant_id == current_user.tenant_id
    ).first()
    
    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found"
        )
    
    # Update fields
    update_data = candidate_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(candidate, field, value)
    
    db.commit()
    db.refresh(candidate)
    
    return candidate


@router.post("/{candidate_id}/score")
async def score_candidate_against_job(
    candidate_id: str,
    job_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Re-score candidate against a specific job
    """
    candidate = db.query(Candidate).filter(
        Candidate.candidate_id == candidate_id,
        Candidate.tenant_id == current_user.tenant_id
    ).first()
    
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    job = db.query(Job).filter(
        Job.job_id == job_id,
        Job.tenant_id == current_user.tenant_id
    ).first()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if not candidate.parsed_data:
        raise HTTPException(
            status_code=400,
            detail="Candidate resume not parsed yet. Upload resume first."
        )
    
    # Calculate score
    job_requirements = {
        "required_skills": job.required_skills or [],
        "experience_min": job.experience_min,
        "experience_max": job.experience_max,
        "salary_max": float(job.salary_max) if job.salary_max else None
    }
    
    score_result = scoring_service.score_candidate(
        candidate.parsed_data,
        job_requirements
    )
    
    # Update candidate scores
    candidate.overall_score = score_result["overall_score"]
    candidate.skill_match_score = score_result["breakdown"]["skill_match"]["score"]
    candidate.experience_score = score_result["breakdown"]["experience_fit"]["score"]
    candidate.education_score = score_result["breakdown"]["education_match"]["score"]
    
    db.commit()
    
    return {
        "candidate_id": candidate_id,
        "job_id": job_id,
        "score_result": score_result
    }


@router.delete("/{candidate_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_candidate(
    candidate_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["admin"]))
):
    """
    Delete a candidate (admin only)
    """
    candidate = db.query(Candidate).filter(
        Candidate.candidate_id == candidate_id,
        Candidate.tenant_id == current_user.tenant_id
    ).first()
    
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    db.delete(candidate)
    db.commit()
    
    return None
