from sqlalchemy import Column, String, DateTime, Integer, Numeric, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base


class Job(Base):
    __tablename__ = "jobs"
    
    job_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.tenant_id"), nullable=False)
    
    # Job Details
    title = Column(String, nullable=False)
    department = Column(String)
    description = Column(String)
    hiring_manager_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"))
    
    # Requirements
    required_skills = Column(JSONB)  # ["Python", "Django", "AWS"]
    experience_min = Column(Integer)  # in years
    experience_max = Column(Integer)
    
    # Compensation
    salary_min = Column(Numeric(12, 2))
    salary_max = Column(Numeric(12, 2))
    
    # Status
    positions = Column(Integer, default=1)
    status = Column(String, default="active")  # active, closed, on_hold
    priority = Column(String, default="normal")  # urgent, high, normal, low
    
    # Timestamps
    created_date = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    tenant = relationship("Tenant", back_populates="jobs")
    interviews = relationship("Interview", back_populates="job")
