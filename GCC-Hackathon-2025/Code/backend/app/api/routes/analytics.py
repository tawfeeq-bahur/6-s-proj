from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from app.core.database import get_db
from app.core.auth import get_current_active_user
from app.models.user import User
from app.models.candidate import Candidate
from app.models.job import Job
from app.models.interview import Interview
from datetime import datetime, timedelta

router = APIRouter()


@router.get("/funnel")
async def get_hiring_funnel(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get overall hiring funnel metrics across all jobs
    """
    stages = ["applied", "screening", "interview", "offer", "hired", "rejected"]
    funnel = {}
    
    for stage in stages:
        count = db.query(func.count(Candidate.candidate_id)).filter(
            Candidate.tenant_id == current_user.tenant_id,
            Candidate.current_stage == stage
        ).scalar()
        funnel[stage] = count or 0
    
    # Calculate drop-off rates
    total_applied = funnel["applied"] + funnel["screening"] + funnel["interview"] + funnel["offer"] + funnel["hired"]
    
    return {
        "funnel": funnel,
        "total_candidates": sum(funnel.values()),
        "active_candidates": total_applied,
        "drop_off_rate": (funnel["rejected"] / sum(funnel.values()) * 100) if sum(funnel.values()) > 0 else 0
    }


@router.get("/time-to-hire")
async def get_time_to_hire(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Calculate average time-to-hire
    """
    # Get hired candidates
    hired_candidates = db.query(Candidate).filter(
        Candidate.tenant_id == current_user.tenant_id,
        Candidate.current_stage == "hired"
    ).all()
    
    if not hired_candidates:
        return {
            "average_days": 0,
            "median_days": 0,
            "total_hired": 0
        }
    
    # Calculate days from application to hire (simplified)
    # In production, you'd track actual hire date
    days_list = []
    for candidate in hired_candidates:
        days = (datetime.utcnow() - candidate.applied_date).days
        days_list.append(days)
    
    avg_days = sum(days_list) / len(days_list) if days_list else 0
    median_days = sorted(days_list)[len(days_list) // 2] if days_list else 0
    
    return {
        "average_days": round(avg_days, 1),
        "median_days": median_days,
        "total_hired": len(hired_candidates)
    }


@router.get("/source-effectiveness")
async def get_source_effectiveness(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Analyze which sourcing channels are most effective
    """
    # Group candidates by source
    source_stats = db.query(
        Candidate.source,
        func.count(Candidate.candidate_id).label('total'),
        func.avg(Candidate.overall_score).label('avg_score'),
        func.sum(case((Candidate.current_stage == 'hired', 1), else_=0)).label('hired_count')
    ).filter(
        Candidate.tenant_id == current_user.tenant_id
    ).group_by(Candidate.source).all()
    
    results = []
    for stat in source_stats:
        results.append({
            "source": stat.source or "unknown",
            "total_candidates": stat.total,
            "average_score": round(float(stat.avg_score), 2) if stat.avg_score else 0,
            "hired_count": stat.hired_count,
            "conversion_rate": (stat.hired_count / stat.total * 100) if stat.total > 0 else 0
        })
    
    return {
        "sources": sorted(results, key=lambda x: x['conversion_rate'], reverse=True)
    }


@router.get("/dashboard")
async def get_dashboard_metrics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all key metrics for dashboard
    """
    # Total counts
    total_candidates = db.query(func.count(Candidate.candidate_id)).filter(
        Candidate.tenant_id == current_user.tenant_id
    ).scalar()
    
    total_jobs = db.query(func.count(Job.job_id)).filter(
        Job.tenant_id == current_user.tenant_id,
        Job.status == "active"
    ).scalar()
    
    total_interviews = db.query(func.count(Interview.interview_id)).filter(
        Interview.tenant_id == current_user.tenant_id,
        Interview.status == "scheduled"
    ).scalar()
    
    # Recent candidates (last 7 days)
    week_ago = datetime.utcnow() - timedelta(days=7)
    recent_candidates = db.query(func.count(Candidate.candidate_id)).filter(
        Candidate.tenant_id == current_user.tenant_id,
        Candidate.applied_date >= week_ago
    ).scalar()
    
    # Average candidate score
    avg_score = db.query(func.avg(Candidate.overall_score)).filter(
        Candidate.tenant_id == current_user.tenant_id,
        Candidate.overall_score.isnot(None)
    ).scalar()
    
    return {
        "total_candidates": total_candidates,
        "total_active_jobs": total_jobs,
        "upcoming_interviews": total_interviews,
        "candidates_this_week": recent_candidates,
        "average_candidate_score": round(float(avg_score), 2) if avg_score else 0
    }
