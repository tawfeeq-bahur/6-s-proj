"""
Sample Data Generator - Creates demo data for HireIQ platform
Run this after setting up database to populate with test data
"""

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, Base, engine
from app.models.tenant import Tenant
from app.models.user import User
from app.models.candidate import Candidate
from app.models.job import Job
from app.core.auth import get_password_hash
import uuid
from datetime import datetime, timedelta
import random

# Create all tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

print("🚀 Creating sample data for HireIQ...")

# 1. Create Tenant
print("\n1️⃣ Creating tenant...")
tenant = Tenant(
    tenant_id=uuid.uuid4(),
    company_name="Demo GCC India",
    subscription_tier="enterprise"
)
db.add(tenant)
db.commit()
print(f"✅ Created tenant: {tenant.company_name} (ID: {tenant.tenant_id})")

# 2. Create Users
print("\n2️⃣ Creating users...")
users_data = [
    {"email": "admin@demogcc.com", "role": "admin", "name": "Admin User"},
    {"email": "recruiter@demogcc.com", "role": "recruiter", "name": "Sarah Recruiter"},
    {"email": "manager@demogcc.com", "role": "hiring_manager", "name": "Priya Manager"},
    {"email": "interviewer@demogcc.com", "role": "interviewer", "name": "Tech Lead"},
]

users = []
for user_data in users_data:
    user = User(
        user_id=uuid.uuid4(),
        tenant_id=tenant.tenant_id,
        email=user_data["email"],
        hashed_password=get_password_hash("password123"),
        full_name=user_data["name"],
        role=user_data["role"]
    )
    db.add(user)
    users.append(user)

db.commit()
print(f"✅ Created {len(users)} users")
for u in users:
    print(f"   - {u.email} ({u.role}) - Password: password123")

# 3. Create Jobs
print("\n3️⃣ Creating jobs...")
jobs_data = [
    {
        "title": "Senior Backend Engineer",
        "department": "Engineering",
        "description": "Build scalable microservices with Python and Django",
        "required_skills": ["Python", "Django", "PostgreSQL", "AWS", "Docker"],
        "experience_min": 4,
        "experience_max": 7,
        "salary_min": 1800000,
        "salary_max": 2500000,
        "positions": 2
    },
    {
        "title": "React Frontend Developer",
        "department": "Engineering",
        "description": "Create amazing user interfaces with React and TypeScript",
        "required_skills": ["React", "TypeScript", "JavaScript", "CSS", "REST APIs"],
        "experience_min": 3,
        "experience_max": 6,
        "salary_min": 1500000,
        "salary_max": 2200000,
        "positions": 3
    },
    {
        "title": "Data Scientist",
        "department": "Analytics",
        "description": "Machine learning and predictive analytics",
        "required_skills": ["Python", "Machine Learning", "TensorFlow", "SQL", "Statistics"],
        "experience_min": 5,
        "experience_max": 8,
        "salary_min": 2000000,
        "salary_max": 3000000,
        "positions": 1
    }
]

jobs = []
manager = [u for u in users if u.role == "hiring_manager"][0]

for job_data in jobs_data:
    job = Job(
        job_id=uuid.uuid4(),
        tenant_id=tenant.tenant_id,
        title=job_data["title"],
        department=job_data["department"],
        description=job_data["description"],
        hiring_manager_id=manager.user_id,
        required_skills=job_data["required_skills"],
        experience_min=job_data["experience_min"],
        experience_max=job_data["experience_max"],
        salary_min=job_data["salary_min"],
        salary_max=job_data["salary_max"],
        positions=job_data["positions"],
        status="active",
        priority="high"
    )
    db.add(job)
    jobs.append(job)

db.commit()
print(f"✅ Created {len(jobs)} jobs")
for j in jobs:
    print(f"   - {j.title} ({j.positions} positions)")

# 4. Create Sample Candidates
print("\n4️⃣ Creating sample candidates...")
candidates_data = [
    {
        "name": "Rahul Sharma",
        "email": "rahul.sharma@example.com",
        "phone": "+91-9876543210",
        "parsed_data": {
            "name": "Rahul Sharma",
            "email": "rahul.sharma@example.com",
            "skills": ["Python", "Django", "PostgreSQL", "AWS", "Docker", "Redis"],
            "total_experience_years": 5.5,
            "education": [{"degree": "B.Tech", "field": "Computer Science", "university": "IIT Delhi", "year": 2018}]
        },
        "overall_score": 94.2,
        "current_stage": "interview",
        "source": "linkedin"
    },
    {
        "name": "Priya Patel",
        "email": "priya.patel@example.com",
        "phone": "+91-9876543211",
        "parsed_data": {
            "name": "Priya Patel",
            "email": "priya.patel@example.com",
            "skills": ["React", "TypeScript", "JavaScript", "Node.js", "MongoDB"],
            "total_experience_years": 4.2,
            "education": [{"degree": "B.E", "field": "IT", "university": "NIT Trichy", "year": 2019}]
        },
        "overall_score": 91.5,
        "current_stage": "screening",
        "source": "naukri"
    },
    {
        "name": "Vikram Reddy",
        "email": "vikram.reddy@example.com",
        "phone": "+91-9876543212",
        "parsed_data": {
            "name": "Vikram Reddy",
            "email": "vikram.reddy@example.com",
            "skills": ["Python", "Machine Learning", "TensorFlow", "Pandas", "SQL"],
            "total_experience_years": 6.0,
            "education": [{"degree": "M.Tech", "field": "AI/ML", "university": "BITS Pilani", "year": 2017}]
        },
        "overall_score": 89.8,
        "current_stage": "interview",
        "source": "referral"
    },
    {
        "name": "Anjali Mehta",
        "email": "anjali.mehta@example.com",
        "phone": "+91-9876543213",
        "parsed_data": {
            "name": "Anjali Mehta",
            "email": "anjali.mehta@example.com",
            "skills": ["React", "Vue.js", "CSS", "HTML", "JavaScript"],
            "total_experience_years": 3.5,
            "education": [{"degree": "B.Tech", "field": "CS", "university": "VIT Vellore", "year": 2020}]
        },
        "overall_score": 85.3,
        "current_stage": "offer",
        "source": "linkedin"
    },
    {
        "name": "Arjun Singh",
        "email": "arjun.singh@example.com",
        "phone": "+91-9876543214",
        "parsed_data": {
            "name": "Arjun Singh",
            "email": "arjun.singh@example.com",
            "skills": ["Java", "Spring Boot", "MySQL", "Kafka"],
            "total_experience_years": 4.8,
            "education": [{"degree": "MCA", "field": "Computer Applications", "university": "Pune University", "year": 2018}]
        },
        "overall_score": 82.1,
        "current_stage": "screening",
        "source": "naukri"
    },
    {
        "name": "Sneha Gupta",
        "email": "sneha.gupta@example.com",
        "phone": "+91-9876543215",
        "parsed_data": {
            "name": "Sneha Gupta",
            "email": "sneha.gupta@example.com",
            "skills": ["Python", "Data Analysis", "Tableau", "SQL", "Excel"],
            "total_experience_years": 3.0,
            "education": [{"degree": "B.Sc", "field": "Statistics", "university": "Delhi University", "year": 2020}]
        },
        "overall_score": 78.5,
        "current_stage": "applied",
        "source": "direct"
    },
    {
        "name": "Karthik Kumar",
        "email": "karthik.kumar@example.com",
        "phone": "+91-9876543216",
        "parsed_data": {
            "name": "Karthik Kumar",
            "email": "karthik.kumar@example.com",
            "skills": ["Angular", "TypeScript", "Node.js", "Express"],
            "total_experience_years": 5.0,
            "education": [{"degree": "B.Tech", "field": "ECE", "university": "Anna University", "year": 2018}]
        },
        "overall_score": 75.2,
        "current_stage": "rejected",
        "source": "naukri"
    },
    {
        "name": "Divya Krishnan",
        "email": "divya.krishnan@example.com",
        "phone": "+91-9876543217",
        "parsed_data": {
            "name": "Divya Krishnan",
            "email": "divya.krishnan@example.com",
            "skills": ["Python", "Django", "Flask", "MongoDB", "AWS"],
            "total_experience_years": 6.5,
            "education": [{"degree": "B.Tech", "field": "CS", "university": "IIT Madras", "year": 2016}]
        },
        "overall_score": 92.7,
        "current_stage": "hired",
        "source": "referral"
    }
]

candidates = []
for cand_data in candidates_data:
    # Randomize applied date (last 30 days)
    days_ago = random.randint(1, 30)
    applied_date = datetime.utcnow() - timedelta(days=days_ago)
    
    candidate = Candidate(
        candidate_id=uuid.uuid4(),
        tenant_id=tenant.tenant_id,
        name=cand_data["name"],
        email=cand_data["email"],
        phone=cand_data["phone"],
        parsed_data=cand_data["parsed_data"],
        overall_score=cand_data["overall_score"],
        skill_match_score=cand_data["overall_score"] - random.uniform(-5, 5),
        current_stage=cand_data["current_stage"],
        source=cand_data["source"],
        status="active" if cand_data["current_stage"] != "rejected" else "rejected",
        applied_date=applied_date
    )
    db.add(candidate)
    candidates.append(candidate)

db.commit()
print(f"✅ Created {len(candidates)} candidates")
for c in candidates:
    print(f"   - {c.name} (Score: {c.overall_score}, Stage: {c.current_stage})")

print("\n" + "="*60)
print("✅ Sample data creation complete!")
print("="*60)

print("\n📝 Summary:")
print(f"   - Tenant: {tenant.company_name}")
print(f"   - Users: {len(users)}")
print(f"   - Jobs: {len(jobs)}")
print(f"   - Candidates: {len(candidates)}")

print("\n🔐 Login Credentials:")
print("   Email: admin@demogcc.com | Password: password123")
print("   Email: recruiter@demogcc.com | Password: password123")
print("   Email: manager@demogcc.com | Password: password123")

print("\n🎯 Next Steps:")
print("   1. Start server: uvicorn app.main:app --reload")
print("   2. Open Swagger: http://localhost:8000/docs")
print("   3. Login with credentials above")
print("   4. Test APIs and demo!")

print("\n🚀 Ready for hackathon demo!")

db.close()
