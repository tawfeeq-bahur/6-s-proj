from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.core.auth import get_current_active_user
from app.models.user import User
from app.models.candidate import Candidate
from app.models.job import Job

router = APIRouter()


class ChatMessage(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    data: dict = None


@router.post("/message", response_model=ChatResponse)
async def chat_message(
    chat_msg: ChatMessage,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Chatbot endpoint - processes natural language queries
    
    NOTE: This is a simplified version for demo.
    Full implementation would use LangChain + GPT-4 with function calling.
    
    For hackathon demo, we'll handle basic queries with pattern matching.
    """
    message = chat_msg.message.lower()
    
    # Pattern matching for common queries
    if "top" in message and "candidate" in message:
        # "Show me top 5 candidates"
        limit = 5
        if "10" in message:
            limit = 10
        
        candidates = db.query(Candidate).filter(
            Candidate.tenant_id == current_user.tenant_id,
            Candidate.overall_score.isnot(None)
        ).order_by(Candidate.overall_score.desc()).limit(limit).all()
        
        candidate_list = [
            {
                "name": c.name,
                "score": float(c.overall_score) if c.overall_score else 0,
                "stage": c.current_stage,
                "email": c.email
            }
            for c in candidates
        ]
        
        response = f"Here are the top {len(candidate_list)} candidates:\n\n"
        for i, c in enumerate(candidate_list, 1):
            response += f"{i}. {c['name']} - Score: {c['score']}/100 (Stage: {c['stage']})\n"
        
        return {
            "response": response,
            "data": {"candidates": candidate_list}
        }
    
    elif "how many" in message and ("candidate" in message or "application" in message):
        # "How many candidates do we have?"
        total = db.query(Candidate).filter(
            Candidate.tenant_id == current_user.tenant_id
        ).count()
        
        return {
            "response": f"You have {total} total candidates in your system.",
            "data": {"total_candidates": total}
        }
    
    elif "active job" in message or "open position" in message:
        # "How many active jobs?"
        active_jobs = db.query(Job).filter(
            Job.tenant_id == current_user.tenant_id,
            Job.status == "active"
        ).count()
        
        return {
            "response": f"You have {active_jobs} active job postings.",
            "data": {"active_jobs": active_jobs}
        }
    
    elif "status" in message and "role" in message:
        # "What's the status of Backend role?"
        # Simple pattern match - in production would use NER
        jobs = db.query(Job).filter(
            Job.tenant_id == current_user.tenant_id,
            Job.status == "active"
        ).limit(5).all()
        
        if jobs:
            job_info = []
            for job in jobs:
                # Count candidates for this job (simplified)
                candidate_count = db.query(Candidate).filter(
                    Candidate.tenant_id == current_user.tenant_id
                ).count()  # In production, filter by job_id
                
                job_info.append({
                    "title": job.title,
                    "candidates": candidate_count,
                    "status": job.status
                })
            
            response = "Here are your active roles:\n\n"
            for job in job_info:
                response += f"• {job['title']}: {job['candidates']} candidates, Status: {job['status']}\n"
            
            return {
                "response": response,
                "data": {"jobs": job_info}
            }
    
    # Default response if no pattern matches
    return {
        "response": """I can help you with:
        
• "Show me top 5 candidates" - View highest-scoring candidates
• "How many candidates do we have?" - Get total candidate count
• "How many active jobs?" - View open positions
• "What's the status of roles?" - See all active roles

For full AI capabilities, please configure OpenAI API key in .env file.
        """,
        "data": None
    }


@router.get("/suggestions")
async def get_chat_suggestions(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get suggested chat queries based on user role
    """
    suggestions = {
        "recruiter": [
            "Show me top 10 candidates for Backend role",
            "How many candidates applied this week?",
            "Schedule interviews for shortlisted candidates",
            "Send rejection emails to candidates below 70 score"
        ],
        "hiring_manager": [
            "Show pipeline for my open roles",
            "Compare top 3 candidates",
            "What's the average time-to-hire?",
            "Show feedback for recent interviews"
        ],
        "admin": [
            "Show overall hiring metrics",
            "Which sourcing channel is most effective?",
            "How many offers were rejected this month?",
            "Show attrition risk candidates"
        ]
    }
    
    return {
        "suggestions": suggestions.get(current_user.role, suggestions["recruiter"])
    }
