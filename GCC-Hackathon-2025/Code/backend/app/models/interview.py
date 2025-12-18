from sqlalchemy import Column, String, DateTime, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base


class Interview(Base):
    __tablename__ = "interviews"
    
    interview_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.tenant_id"), nullable=False)
    candidate_id = Column(UUID(as_uuid=True), ForeignKey("candidates.candidate_id"), nullable=False)
    job_id = Column(UUID(as_uuid=True), ForeignKey("jobs.job_id"), nullable=False)
    interviewer_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"), nullable=False)
    
    # Interview Details
    scheduled_time = Column(DateTime)
    round = Column(Integer)  # 1, 2, 3
    interview_type = Column(String)  # technical, hr, managerial
    meeting_link = Column(String)
    status = Column(String, default="scheduled")  # scheduled, completed, cancelled, rescheduled
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    candidate = relationship("Candidate", back_populates="interviews")
    job = relationship("Job", back_populates="interviews")
    feedback = relationship("Feedback", back_populates="interview", uselist=False)


class Feedback(Base):
    __tablename__ = "feedback"
    
    feedback_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.tenant_id"), nullable=False)
    interview_id = Column(UUID(as_uuid=True), ForeignKey("interviews.interview_id"), nullable=False)
    interviewer_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"), nullable=False)
    
    # Scores (1-10)
    technical_score = Column(Integer)
    communication_score = Column(Integer)
    problem_solving_score = Column(Integer)
    cultural_fit_score = Column(Integer)
    
    # Overall
    overall_recommendation = Column(String)  # strong_hire, hire, maybe, no_hire
    comments = Column(String)
    
    # Timestamps
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    interview = relationship("Interview", back_populates="feedback")
