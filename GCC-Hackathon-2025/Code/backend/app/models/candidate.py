from sqlalchemy import Column, String, DateTime, Numeric, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base


class Candidate(Base):
    __tablename__ = "candidates"
    
    candidate_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.tenant_id"), nullable=False)
    
    # Basic Info
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String)
    
    # Resume Data
    resume_url = Column(String)
    parsed_data = Column(JSONB)  # Flexible JSON storage for parsed resume
    
    # Scoring
    overall_score = Column(Numeric(5, 2))  # 0-100 score
    skill_match_score = Column(Numeric(5, 2))
    experience_score = Column(Numeric(5, 2))
    education_score = Column(Numeric(5, 2))
    
    # Status
    current_stage = Column(String, default="applied")  # applied, screening, interview, offer, hired, rejected
    source = Column(String)  # linkedin, naukri, referral, etc.
    status = Column(String, default="active")
    
    # Timestamps
    applied_date = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    tenant = relationship("Tenant", back_populates="candidates")
    interviews = relationship("Interview", back_populates="candidate")
