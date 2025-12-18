from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.auth import get_current_active_user, require_role
from app.models.user import User
from app.models.interview import Interview, Feedback
from app.models.candidate import Candidate
from datetime import datetime
import uuid

router = APIRouter()


@router.post("/schedule")
async def schedule_interview(
    candidate_id: str,
    job_id: str,
    interviewer_id: str,
    scheduled_time: datetime,
    round: int = 1,
    interview_type: str = "technical",
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["recruiter", "hiring_manager", "admin"]))
):
    """
    Schedule an interview
    In production, this would integrate with Google Calendar API
    """
    new_interview = Interview(
        interview_id=uuid.uuid4(),
        tenant_id=current_user.tenant_id,
        candidate_id=candidate_id,
        job_id=job_id,
        interviewer_id=interviewer_id,
        scheduled_time=scheduled_time,
        round=round,
        interview_type=interview_type,
        meeting_link=f"https://meet.google.com/{uuid.uuid4().hex[:12]}",  # Mock link
        status="scheduled"
    )
    
    db.add(new_interview)
    db.commit()
    db.refresh(new_interview)
    
    return {
        "interview_id": new_interview.interview_id,
        "candidate_id": candidate_id,
        "scheduled_time": scheduled_time,
        "meeting_link": new_interview.meeting_link,
        "message": "Interview scheduled successfully"
    }


@router.get("/")
async def get_interviews(
    status: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get list of interviews
    """
    query = db.query(Interview).filter(Interview.tenant_id == current_user.tenant_id)
    
    if status:
        query = query.filter(Interview.status == status)
    
    # If interviewer, show only their interviews
    if current_user.role == "interviewer":
        query = query.filter(Interview.interviewer_id == current_user.user_id)
    
    interviews = query.order_by(Interview.scheduled_time.desc()).all()
    
    return {"interviews": interviews, "total": len(interviews)}


@router.post("/{interview_id}/feedback")
async def submit_feedback(
    interview_id: str,
    technical_score: int,
    communication_score: int,
    problem_solving_score: int,
    cultural_fit_score: int,
    overall_recommendation: str,
    comments: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["interviewer", "hiring_manager", "admin"]))
):
    """
    Submit interview feedback
    """
    interview = db.query(Interview).filter(
        Interview.interview_id == interview_id,
        Interview.tenant_id == current_user.tenant_id
    ).first()
    
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    # Create feedback
    new_feedback = Feedback(
        feedback_id=uuid.uuid4(),
        tenant_id=current_user.tenant_id,
        interview_id=interview_id,
        interviewer_id=current_user.user_id,
        technical_score=technical_score,
        communication_score=communication_score,
        problem_solving_score=problem_solving_score,
        cultural_fit_score=cultural_fit_score,
        overall_recommendation=overall_recommendation,
        comments=comments
    )
    
    db.add(new_feedback)
    
    # Update interview status
    interview.status = "completed"
    
    db.commit()
    
    return {
        "feedback_id": new_feedback.feedback_id,
        "message": "Feedback submitted successfully"
    }


@router.get("/{interview_id}/feedback")
async def get_feedback(
    interview_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get feedback for an interview
    """
    feedback = db.query(Feedback).filter(
        Feedback.interview_id == interview_id,
        Feedback.tenant_id == current_user.tenant_id
    ).first()
    
    if not feedback:
        raise HTTPException(status_code=404, detail="Feedback not found")
    
    return feedback
