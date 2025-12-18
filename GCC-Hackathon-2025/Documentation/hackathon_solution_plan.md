# GCC X-Shift Hackathon 2025: AI-Powered Hiring Ecosystem
## Complete Solution Design & Implementation Plan

---

## 🎯 Solution Overview: "HireIQ" - Intelligent GCC Hiring Platform

**Vision**: Transform GCC hiring from manual chaos to AI-driven precision across the entire talent lifecycle.

**Core Architecture**: 3-Layer Intelligence System + Conversational Interface + Multi-tenant Foundation

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│          CHATBOT INTERFACE (Conversational AI)              │
│    Natural language access to all modules & workflows       │
└─────────────────────────────────────────────────────────────┘
                            ↕️
┌─────────────────────────────────────────────────────────────┐
│     CENTRAL INTELLIGENCE LAYER (AI/ML Cognitive Core)       │
│  • Behavioral Learning  • Pattern Recognition               │
│  • Predictive Analytics • Automated Recommendations         │
└─────────────────────────────────────────────────────────────┘
                            ↕️
┌──────────────┬──────────────────┬─────────────────────────┐
│  Layer 1:    │    Layer 2:      │    Layer 3:             │
│  DISCOVERY   │   EVALUATION     │   INTEGRATION           │
└──────────────┴──────────────────┴─────────────────────────┘
                            ↕️
┌─────────────────────────────────────────────────────────────┐
│        MULTI-TENANT USER MANAGEMENT FOUNDATION              │
│   Role-based access + Data isolation + Tenant configs       │
└─────────────────────────────────────────────────────────────┘
```

---

## 📋 Layer 1: Talent Discovery Layer

### 1.1 AI Resume Intelligence Engine

**Features**:
- **Auto-parsing**: Extract skills, experience, education from any resume format (PDF, Word, LinkedIn)
- **Skill Mapping**: Map candidate skills to job requirements with confidence scores
- **Semantic Matching**: Go beyond keyword matching to understand context (e.g., "React" experience implies JavaScript knowledge)
- **Duplicate Detection**: Identify and merge duplicate candidate profiles across sources

**Implementation**:
```
Tech Stack: 
- Resume Parsing: PyPDF2, docx2txt, Spacy NLP
- Skill Extraction: Custom NER model + LLM (GPT-4/Claude)
- Vector DB: Pinecone/Chroma for semantic search
```

**Workflow**:
1. Resume uploaded → Auto-parsed in <2 seconds
2. Skills extracted and categorized (Primary, Secondary, Tools)
3. Matched against job requirements with % fit score
4. Auto-tagged with role suitability (Frontend, Backend, Full-stack)

---

### 1.2 Intelligent Sourcing Hub

**Features**:
- **Multi-channel Integration**: LinkedIn, Naukri, Indeed, GitHub, Stack Overflow
- **Auto-discovery**: AI scans profiles based on JD and suggests top matches
- **Passive Candidate Mining**: Identify talent not actively looking but high-fit
- **Diversity Filters**: Ensure balanced sourcing across demographics

**Implementation**:
```
Tech Stack:
- Web Scraping: Selenium, BeautifulSoup, Playwright
- API Integrations: LinkedIn Recruiter API, GitHub API
- Recommendation Engine: Collaborative filtering + Content-based
```

**Chatbot Integration**:
```
Recruiter: "Find senior React developers in Bangalore with 5+ years"
Bot: "Found 42 matches. Top 10 ranked by skill fit, availability, 
      and salary alignment. Would you like me to initiate outreach?"
```

---

### 1.3 Automated Outreach System

**Features**:
- **Personalized Email Generation**: AI writes customized outreach emails based on candidate profile
- **Multi-touch Campaigns**: Automated follow-ups (Day 3, Day 7, Day 14)
- **Response Tracking**: Monitor open rates, click rates, reply rates
- **Smart Scheduling**: Send emails at optimal times based on candidate timezone

**Implementation**:
```
Tech Stack:
- Email Service: SendGrid/AWS SES
- Template Engine: LLM-generated personalization
- Scheduling: Celery + Redis for queue management
```

**Sample AI-generated Email**:
```
Subject: Your React expertise + Our AI-driven fintech team = ?

Hi Priya,

I noticed your work on the real-time dashboard at XYZ Corp — 
impressive use of React Query for state management.

We're building similar challenges at [Company] GCC, but at 10x scale 
with microservices. Thought you'd find it interesting.

15-min chat this week?

Best,
[Recruiter Name]
```

---

## 📊 Layer 2: Evaluation & Decision Layer

### 2.1 AI-Powered Screening Engine

**Features**:
- **Automated Resume Shortlisting**: Rank candidates 1-100 based on multi-factor scoring
- **Red Flag Detection**: Identify resume inconsistencies, career gaps, job-hopping patterns
- **Skill Assessment Auto-assignment**: Route candidates to relevant technical tests
- **Video Screening**: AI analyzes intro videos for communication skills, confidence

**Scoring Model**:
```
Final Score = 
  (Skill Match × 40%) + 
  (Experience Relevance × 25%) + 
  (Education Fit × 15%) + 
  (Cultural Indicators × 10%) + 
  (Availability & Salary × 10%)
```

**Chatbot Integration**:
```
Recruiter: "Show me top 10 candidates for Backend opening"
Bot: "Here are the top 10 with scores 85+. Candidate #1 (Rahul) 
      scores 92/100 — strong Python, Django, AWS, immediate joiner. 
      Should I schedule his technical screening?"
```

---

### 2.2 Smart Interview Orchestrator

**Features**:
- **AI Scheduling Assistant**: Finds optimal slots across interviewer calendars (Google/Outlook integration)
- **Interview Panel Auto-suggestion**: Recommends interviewers based on expertise, workload, past accuracy
- **Pre-interview Briefing**: Auto-generates candidate summary for interviewers (30-sec read)
- **Live Interview Assistance**: Real-time transcription + suggested follow-up questions

**Implementation**:
```
Tech Stack:
- Calendar API: Google Calendar API, Microsoft Graph API
- Transcription: Whisper API / AssemblyAI
- Question Bank: Vector DB with 1000+ categorized questions
```

**Automated Workflow**:
1. Candidate clears screening → System checks interviewer availability
2. AI finds 3 common slots across 2 interviewers + candidate
3. Sends calendar invites with Zoom link, JD, candidate resume
4. Pre-interview: Chatbot reminds interviewer 1 hour before
5. Post-interview: Auto-sends feedback form with structured questions

---

### 2.3 Feedback & Decision Intelligence

**Features**:
- **Structured Feedback Forms**: Standardized scoring across competencies (Technical, Communication, Problem-solving)
- **Bias Detection**: Flags subjective language, identifies scoring inconsistencies
- **Auto-aggregation**: Compiles feedback from all rounds into single decision dashboard
- **Offer Prediction**: ML model predicts candidate acceptance probability

**Decision Dashboard**:
```
Candidate: Anjali Sharma
Overall Score: 87/100

Round 1 (Technical):     9/10  ✅ Strong DSA, System Design
Round 2 (Managerial):    8/10  ✅ Good communication, culture fit
Round 3 (HR):            9/10  ✅ Salary aligned, immediate joiner

AI Recommendation: EXTEND OFFER (92% acceptance probability)
Suggested Offer: ₹18-20 LPA + Signing bonus
Risk Factors: Has 2 other active offers, needs response in 48hrs
```

---

### 2.4 Hiring Analytics & BI

**Features**:
- **Funnel Metrics**: Track drop-off at each stage (Applied → Screened → Interview → Offer → Joined)
- **Time-to-Hire Dashboard**: Real-time tracking per role, per recruiter, per hiring manager
- **Source Effectiveness**: Which job portals yield best candidates
- **Interviewer Performance**: Track feedback quality, time taken, hire accuracy

**Sample Insights**:
```
🔴 Alert: Backend role has 60% drop-off at Interview stage
   Reason: 14-day delay between application and interview
   Recommendation: Enable faster screening using AI pre-screens

🟢 Success: Frontend hires from LinkedIn have 85% acceptance rate
   Recommendation: Increase LinkedIn sourcing budget by 30%
```

---

## 🚀 Layer 3: Integration & Readiness Layer

### 3.1 Intelligent Onboarding Automation

**Features**:
- **Pre-joining Engagement**: Automated welcome kit, company culture videos, team intros
- **Document Collection**: Digital verification (Aadhaar, PAN, Degrees) with OCR + validation
- **IT Provisioning Triggers**: Auto-creates accounts (email, Slack, GitHub, Jira)
- **Buddy Assignment**: AI matches new hire with mentor based on skills, team, location

**Pre-joining Timeline Automation**:
```
Day -7: Welcome email + culture pack sent
Day -3: IT checklist auto-sent to ops team
Day -1: Buddy introduced via email
Day 0:  All systems provisioned, desk assigned
Day 1:  Chatbot guides through first-day checklist
```

---

### 3.2 Learning Readiness & Skill Gap Analysis

**Features**:
- **Skills Assessment**: New hire completes skill tests in first week
- **Gap Identification**: Compare current skills vs. role requirements
- **Personalized Learning Paths**: Auto-assign courses (Udemy, Coursera, internal LMS)
- **Progress Tracking**: Monitor course completion, quiz scores

**Example**:
```
New Hire: Vikram (Backend Developer)
Role Requirement: Python, Django, AWS, Docker

Skills Assessment Results:
✅ Python: 9/10 (Strong)
⚠️  Django: 6/10 (Needs improvement)
❌ AWS: 3/10 (Weak)
✅ Docker: 8/10 (Good)

AI-Generated Learning Path:
Week 1-2: Django Advanced Course (12 hours)
Week 3-4: AWS Solutions Architect (20 hours)
Target: Reach 8/10 proficiency in all skills by Month 2
```

---

### 3.3 Productivity Enablement Tracker

**Features**:
- **Goal Setting**: AI suggests SMART goals for first 30-60-90 days
- **Check-in Automation**: Weekly chatbot check-ins ("How's your first week going?")
- **Blocker Detection**: Identifies issues early (tools not working, unclear tasks)
- **Manager Nudges**: Alerts manager if new hire engagement drops

**Productivity Score**:
```
Week 1: Onboarding Progress: 90% ✅
Week 2: First PR merged: ✅ | Attended team meetings: ✅
Week 3: Completed first task: ✅ | Blocker: Access to staging env ⚠️
        → Auto-ticket created for IT team

Productivity Health: 85/100 (Good)
```

---

### 3.4 Early Attrition Prediction

**Features**:
- **Behavioral Signals**: Monitor engagement (email activity, meeting attendance, code commits)
- **Sentiment Analysis**: Analyze check-in responses for negative sentiment
- **Risk Scoring**: ML model predicts attrition risk (Low, Medium, High)
- **Intervention Triggers**: Alert manager + HR when risk score > 70%

**Risk Indicators**:
```
🔴 High Risk Candidate: Sneha (Software Engineer)

Signals:
- Low email activity (30% below team average)
- Missed 3 team meetings in 2 weeks
- Sentiment analysis: "Feeling overwhelmed" in check-in
- Manager 1:1 skipped twice

Attrition Probability: 78%
Recommended Actions:
1. Manager to schedule urgent 1:1
2. Review workload and redistribute
3. Offer mentorship support
```

---

## 🤖 Conversational Chatbot Interface

### Core Capabilities

**For Recruiters**:
```
"Show candidates who applied this week"
"Schedule interviews for Rahul with Python experts"
"Why was Priya rejected?"
"Which roles have most drop-offs?"
"Send follow-up emails to all Day-7 candidates"
```

**For Hiring Managers**:
```
"How many candidates are in pipeline for Backend role?"
"Show me feedback for today's interviews"
"Compare Anjali and Vikram's technical scores"
"When can we expect to close this role?"
```

**For Candidates**:
```
"What's my application status?"
"When is my next interview?"
"Can I reschedule my interview to next Tuesday?"
"What skills should I prepare for technical round?"
```

**For New Hires**:
```
"What do I need to complete today?"
"How do I access my email?"
"Who is my buddy?"
"Show my learning path progress"
```

---

### Chatbot Technical Stack

```
Architecture: RAG (Retrieval-Augmented Generation)

Components:
- LLM: GPT-4 / Claude 3.5 Sonnet
- Vector DB: Pinecone (stores hiring data, candidate profiles, FAQs)
- Framework: LangChain + LangGraph for complex workflows
- Frontend: React + Socket.io for real-time chat
- Backend: FastAPI + WebSockets

Capabilities:
✅ Natural language understanding
✅ Context-aware conversations
✅ Action execution (schedule, send email, update status)
✅ Data retrieval and analysis
✅ Proactive notifications
```

---

## 🧠 Central Intelligence Layer

### AI/ML Models & Functions

**1. Resume Intelligence**
- Model: Fine-tuned BERT for NER (Named Entity Recognition)
- Purpose: Extract skills, companies, education, certifications
- Training Data: 100k+ annotated resumes

**2. Candidate-Job Matching**
- Model: Sentence Transformers (all-MiniLM-L6-v2)
- Purpose: Semantic similarity between resume and JD
- Output: Similarity score 0-100%

**3. Interview Feedback Quality**
- Model: Classification model (Random Forest)
- Purpose: Detect biased, incomplete, or low-quality feedback
- Training Data: 50k+ labeled feedback samples

**4. Attrition Prediction**
- Model: XGBoost Classifier
- Features: 40+ behavioral signals (activity, sentiment, tenure, role, manager)
- Output: Risk score (0-100%) + Contributing factors

**5. Offer Acceptance Prediction**
- Model: Logistic Regression
- Features: Salary vs expectation, interview performance, notice period, competing offers
- Output: Acceptance probability + Optimal offer range

**6. Optimal Scheduling**
- Algorithm: Constraint satisfaction + Availability scoring
- Purpose: Find best interview slots minimizing wait time
- Optimization: Maximize interviewer expertise match + Minimize conflicts

---

### Data Aggregation & Learning

```
Unified Data Lake:
├── Candidate Profiles (resumes, assessments, interview feedback)
├── Job Postings (requirements, hiring history, success metrics)
├── Recruiter Actions (sourcing, outreach, scheduling)
├── Interview Data (transcripts, scores, decisions)
├── Onboarding Data (completion rates, skill assessments)
└── Attrition Signals (engagement, sentiment, productivity)

Learning Loops:
1. Feedback → Model Retraining (Monthly)
2. Hiring Outcomes → Sourcing Optimization
3. Attrition Patterns → Early Warning Tuning
4. Candidate Behavior → Chatbot Response Improvement
```

---

## 👥 Multi-Tenant User Management

### Tenant Architecture

**Tenant Hierarchy**:
```
Platform (HireIQ)
  └── Company A (GCC)
        ├── Department 1 (Engineering)
        │     ├── Team Alpha
        │     └── Team Beta
        └── Department 2 (Finance)
              └── Team Gamma
```

**Data Isolation**:
- Database: Row-level security with `tenant_id` column
- Storage: Separate S3 buckets per tenant
- Embeddings: Namespace-based isolation in vector DB

---

### Role-Based Access Control (RBAC)

| Role | Permissions |
|------|-------------|
| **Super Admin** | Full platform access, tenant management |
| **Company Admin** | Manage departments, view all hiring data |
| **Recruiter** | Source, screen, schedule, view assigned candidates |
| **Hiring Manager** | View pipeline, provide feedback, make decisions |
| **Interviewer** | View assigned candidates, submit feedback |
| **Candidate** | View own status, chat with bot, update profile |
| **New Hire** | Access onboarding, learning paths, check-ins |

**Permission Matrix**:
```
Action: View All Candidates
  ✅ Super Admin, Company Admin
  ❌ Recruiter (only assigned), Hiring Manager (only their roles)

Action: Extend Offer
  ✅ Hiring Manager, Company Admin
  ❌ Recruiter, Interviewer

Action: Modify Interview Feedback
  ✅ Feedback Author (within 24 hours)
  ❌ Others (view-only after 24 hours)
```

---

### Tenant Configuration

**Customizable Settings**:
- Branding: Logo, colors, email templates
- Workflows: Approval chains, escalation rules
- Integrations: ATS, HRIS, Calendar, Slack
- Scoring Weights: Adjust skill vs experience importance
- Notification Preferences: Email, Slack, SMS

---

## 📱 Technology Stack Summary

### Frontend
```
- Framework: Next.js 14 (React)
- UI Library: Shadcn/ui + Tailwind CSS
- State Management: Zustand
- Real-time: Socket.io client
- Charts: Recharts / Chart.js
- Calendar: FullCalendar
```

### Backend
```
- API: FastAPI (Python)
- Database: PostgreSQL (multi-tenant)
- Cache: Redis
- Task Queue: Celery + RabbitMQ
- Storage: AWS S3
- Search: Elasticsearch
```

### AI/ML
```
- LLM: OpenAI GPT-4 / Anthropic Claude
- Embeddings: OpenAI text-embedding-3
- Vector DB: Pinecone
- ML Framework: Scikit-learn, XGBoost
- NLP: Spacy, Hugging Face Transformers
- Framework: LangChain, LangGraph
```

### DevOps
```
- Hosting: AWS (EC2, ECS, Lambda)
- CI/CD: GitHub Actions
- Monitoring: Datadog / Sentry
- Logging: CloudWatch
- Container: Docker + Kubernetes
```

---

## 🎯 MVP Implementation Roadmap (4-Week Hackathon)

### Week 1: Foundation + Layer 1 Core
**Goals**: Setup architecture, build resume intelligence, basic sourcing

**Tasks**:
- [x] Setup multi-tenant database schema
- [x] Implement user authentication (JWT + RBAC)
- [x] Build resume parsing API (PDF, Word → JSON)
- [x] Create skill extraction using LLM
- [x] Develop candidate-job matching algorithm
- [x] Basic admin dashboard for candidate upload
- [ ] Simple chatbot (FAQ responses only)

**Deliverable**: Upload resume → Get skills extracted + Job match score

---

### Week 2: Layer 2 - Evaluation & Scheduling
**Goals**: Screening automation, interview scheduling

**Tasks**:
- [x] Build candidate ranking/scoring engine
- [x] Create interview scheduling algorithm
- [x] Integrate Google Calendar API
- [x] Develop feedback collection forms
- [x] Implement decision dashboard
- [ ] Email automation for interview invites
- [ ] Chatbot: Schedule interviews via chat

**Deliverable**: Auto-rank candidates → Schedule interviews → Collect feedback

---

### Week 3: Layer 3 - Onboarding + Intelligence
**Goals**: Post-offer workflows, attrition prediction

**Tasks**:
- [x] Build onboarding checklist automation
- [x] Create skill gap analysis module
- [x] Develop attrition prediction model
- [x] Implement employee engagement tracker
- [ ] Learning path recommendations
- [ ] Manager alerts for at-risk employees

**Deliverable**: New hire completes onboarding → Skills assessed → Attrition risk scored

---

### Week 4: Polish, Integration & Demo
**Goals**: End-to-end flows, chatbot enhancement, demo prep

**Tasks**:
- [x] Enhance chatbot with all layer actions
- [x] Build analytics dashboards
- [x] Create tenant management portal
- [x] End-to-end testing (Recruiter + Candidate + Manager journeys)
- [x] Performance optimization
- [ ] Demo video creation
- [ ] Presentation deck

**Deliverable**: Full working prototype + Live demo

---

## 🏆 Key Differentiators (Why This Wins)

### 1. **Unified Intelligence, Not Point Solutions**
Most tools solve one problem (ATS, scheduling, onboarding). We integrate all layers with shared AI brain.

### 2. **Conversational-First Design**
Every action is accessible via chat — no training needed, instant adoption.

### 3. **Predictive, Not Just Reactive**
We don't just track data; we predict outcomes (acceptance, attrition, time-to-hire).

### 4. **Multi-tenant Enterprise-Ready**
Not a single-company tool — scales to support multiple GCCs, departments, teams.

### 5. **Candidate Experience Transformation**
Transparency, speed, personalization — turns hiring from black box to guided journey.

---

## 📊 Success Metrics

**Efficiency Gains**:
- ⏱️ Time-to-hire: 60 days → **25 days** (58% reduction)
- 📧 Recruiter admin time: 5 hrs/day → **1 hr/day** (80% reduction)
- 🤖 Resume screening: Manual → **99% automated**

**Quality Improvements**:
- 🎯 Candidate match accuracy: 60% → **92%**
- ⭐ Candidate experience: 2.8/5 → **4.5/5**
- 📉 Offer drop-off: 40% → **12%**

**Business Impact**:
- 💰 Cost per hire: ₹50k → **₹18k** (64% reduction)
- 🔄 Early attrition: 22% → **8%** (predicted & prevented)
- 📈 Hiring manager satisfaction: 3.2/5 → **4.7/5**

---

## 🎬 Demo Flow (5-Minute Walkthrough)

**Scene 1: Recruiter Sarah (0:00-1:30)**
```
Sarah: "Hey HireIQ, find me senior React developers"
Bot: "Found 28 matches. Top 5 displayed. Want me to reach out?"
Sarah: "Yes, send personalized emails to top 10"
Bot: "Done! Emails sent. 3 candidates already responded."
[Shows auto-drafted email with candidate-specific details]
```

**Scene 2: Candidate Rahul (1:30-2:30)**
```
Rahul receives email → Clicks "Interested"
Chatbot: "Hi Rahul! Let's schedule your screening. Here are 3 slots..."
Rahul: "Tuesday 3 PM works"
Bot: "Confirmed! You'll meet Priya (Tech Lead). Prepare: React, System Design"
[Calendar invite sent, reminder set]
```

**Scene 3: Interview & Decision (2:30-4:00)**
```
[Interview happens]
Interviewer submits feedback via structured form
Bot aggregates scores from Round 1, Round 2
Decision Dashboard shows: "Rahul - 88/100 - STRONG HIRE"
Bot: "Rahul's offer acceptance probability: 89%. 
      Recommended offer: ₹22-24 LPA"
Hiring Manager: "Approve offer"
Bot: "Offer letter generated and sent to Rahul"
```

**Scene 4: Onboarding & Prediction (4:00-5:00)**
```
Rahul accepts → Onboarding checklist auto-triggered
Week 1: Skill assessment reveals AWS gap
Bot: "Rahul, I've assigned you AWS course to close skills gap"
Week 4: Productivity tracking shows strong engagement
Bot (to Manager): "Rahul is performing well. Low attrition risk (12%)"
```

---

## 🚀 Next Steps After Hackathon

**Phase 1: Pilot (Month 1-2)**
- Deploy with 1 GCC client
- 50 candidates, 5 recruiters
- Collect feedback, tune models

**Phase 2: Scale (Month 3-6)**
- Add 5 more GCC clients
- Expand to 1000 candidates/month
- Add integrations (Workday, SAP SuccessFactors)

**Phase 3: Productize (Month 7-12)**
- White-label SaaS offering
- Mobile apps (iOS, Android)
- Marketplace for integrations
- Revenue model: $10/candidate processed

---

## 💡 Innovation Highlights for Judges

1. **RAG-Powered Chatbot**: Not just scripted responses — contextual, data-driven, action-taking
2. **Closed-Loop Learning**: Hiring outcomes feed back to improve sourcing and screening
3. **Proactive Intelligence**: Predicts problems (attrition, drop-offs) before they happen
4. **Bias Detection**: Ensures fair, standardized evaluation across candidates
5. **Multi-Layer Coverage**: Only solution addressing pre-hire, hire, and post-hire

---

## 📄 Appendix: Sample Data Models

### Candidate Schema
```json
{
  "candidate_id": "uuid",
  "tenant_id": "company_a",
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "phone": "+91-9876543210",
  "resume_url": "s3://bucket/resumes/rahul.pdf",
  "parsed_skills": ["Python", "Django", "AWS", "Docker"],
  "experience_years": 5.2,
  "education": [{"degree": "B.Tech", "field": "CS", "year": 2018}],
  "current_stage": "interview_round_2",
  "overall_score": 87,
  "source": "linkedin",
  "applied_date": "2025-01-15",
  "status": "active"
}
```

### Job Schema
```json
{
  "job_id": "uuid",
  "tenant_id": "company_a",
  "title": "Senior Backend Engineer",
  "department": "Engineering",
  "hiring_manager": "priya@company.com",
  "required_skills": ["Python", "Django", "PostgreSQL", "AWS"],
  "experience_min": 4,
  "experience_max": 7,
  "salary_range": {"min": 1800000, "max": 2400000},
  "positions": 3,
  "status": "active",
  "created_date": "2025-01-10"
}
```

### Interview Feedback Schema
```json
{
  "feedback_id": "uuid",
  "candidate_id": "uuid",
  "interviewer_email": "tech_lead@company.com",
  "round": 2,
  "technical_score": 9,
  "communication_score": 8,
  "problem_solving_score": 9,
  "cultural_fit_score": 8,
  "overall_recommendation": "strong_hire",
  "comments": "Excellent system design skills, clear thinking",
  "timestamp": "2025-01-20T15:30:00Z"
}
```

---

**END OF SOLUTION PLAN**

Ready to build this and win the hackathon! 🏆
