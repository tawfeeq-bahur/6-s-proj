# Part 4: System Architecture
## Hackathon-Feasible AI-Powered Hiring Platform

---

## 🏗️ High-Level Architecture Overview

```mermaid
graph TB
    subgraph "Frontend Layer"
        A[Web Dashboard - Next.js]
        B[Chatbot Interface - React]
    end
    
    subgraph "API Gateway Layer"
        C[FastAPI REST APIs]
        D[WebSocket Server]
    end
    
    subgraph "Business Logic Layer"
        E[Recruitment Service]
        F[Interview Service]
        G[Onboarding Service]
        H[Analytics Service]
    end
    
    subgraph "AI Intelligence Layer"
        I[Resume Parser - NLP]
        J[Candidate Scoring - ML]
        K[Recommendation Engine]
        L[Attrition Predictor]
        M[LLM Integration - GPT-4]
    end
    
    subgraph "Data Layer"
        N[(PostgreSQL Multi-tenant DB)]
        O[(Redis Cache)]
        P[(Vector DB - Pinecone)]
    end
    
    A --> C
    B --> D
    C --> E
    C --> F
    C --> G
    C --> H
    D --> M
    E --> I
    E --> J
    F --> K
    G --> L
    I --> M
    J --> P
    K --> P
    L --> N
    E --> N
    F --> N
    G --> N
    H --> N
    E --> O
    F --> O
```

**Simple Explanation**:
- Users interact via Web Dashboard or Chatbot
- API Gateway routes requests to business services
- AI Layer provides intelligence (parsing, scoring, predictions)
- All data stored securely in multi-tenant database

---

## 💻 Frontend Architecture

### 1. Web Dashboard (Next.js + React)

**Purpose**: Main interface for recruiters, hiring managers, and admins

**Key Pages**:
```
/dashboard              → Overview metrics
/candidates            → Candidate pipeline view
/candidates/:id        → Individual candidate details
/jobs                  → Active job postings
/jobs/:id/pipeline     → Job-specific funnel
/interviews            → Interview scheduling
/analytics             → Hiring metrics & reports
/onboarding            → New hire tracking
/settings              → Tenant & user management
```

**Technology Stack**:
- **Framework**: Next.js 14 (React with Server Components)
- **UI Library**: Shadcn/ui + Tailwind CSS
- **State Management**: Zustand (lightweight, simple)
- **Data Fetching**: TanStack Query (React Query)
- **Real-time**: Socket.io client for notifications
- **Charts**: Recharts for analytics dashboards

**Key Features**:
- ✅ Responsive design (mobile + desktop)
- ✅ Dark mode support
- ✅ Real-time candidate status updates
- ✅ Drag-and-drop kanban boards for pipeline
- ✅ Interactive analytics charts

---

### 2. Chatbot Interface (Conversational AI)

**Purpose**: Natural language access to all platform features

**Implementation**:
```javascript
// Chatbot Component Structure
<ChatWidget>
  <ChatHistory />        // Previous conversations
  <MessageList />        // Current conversation
  <InputBox />           // User input with autocomplete
  <QuickActions />       // Suggested actions
</ChatWidget>
```

**Technology Stack**:
- **UI**: React + Tailwind (floating widget)
- **Communication**: WebSocket for real-time chat
- **NLP**: OpenAI GPT-4 API via LangChain
- **Context**: RAG (Retrieval-Augmented Generation) with Pinecone

**Chatbot Capabilities**:
- ✅ Query candidate status
- ✅ Schedule interviews
- ✅ Get hiring analytics
- ✅ Update candidate pipeline
- ✅ Send bulk emails
- ✅ Generate reports

---

## 🔧 Backend Architecture

### API Gateway Layer (FastAPI)

**Why FastAPI?**
- Fast development (Python)
- Auto-generated API docs (Swagger)
- Async support for high performance
- Easy integration with AI/ML libraries

**API Structure**:
```
/api/v1/
├── /auth
│   ├── POST /login          # User authentication
│   ├── POST /register       # New user signup
│   └── POST /refresh        # Refresh JWT token
├── /candidates
│   ├── GET  /               # List candidates (filtered, paginated)
│   ├── POST /               # Create candidate (upload resume)
│   ├── GET  /:id            # Get candidate details
│   ├── PUT  /:id            # Update candidate
│   └── POST /:id/score      # Re-score candidate
├── /jobs
│   ├── GET  /               # List jobs
│   ├── POST /               # Create job posting
│   ├── GET  /:id            # Get job details
│   └── GET  /:id/pipeline   # Get job funnel metrics
├── /interviews
│   ├── GET  /               # List interviews
│   ├── POST /schedule       # Auto-schedule interview
│   ├── PUT  /:id            # Update interview
│   └── POST /:id/feedback   # Submit feedback
├── /onboarding
│   ├── GET  /candidates     # List onboarding candidates
│   ├── GET  /:id/progress   # Get onboarding checklist
│   └── PUT  /:id/complete   # Mark task complete
├── /analytics
│   ├── GET  /funnel         # Hiring funnel metrics
│   ├── GET  /time-to-hire   # Average TTH
│   └── GET  /source-effectiveness
└── /chat
    └── POST /message        # Chatbot query endpoint
```

---

### Business Logic Layer (Service Architecture)

**1. Recruitment Service**
```python
class RecruitmentService:
    - upload_resume()          # Parse + store resume
    - screen_candidates()      # AI-powered screening
    - rank_candidates()        # Multi-factor scoring
    - move_stage()             # Update pipeline status
    - send_bulk_email()        # Email campaigns
```

**2. Interview Service**
```python
class InterviewService:
    - find_available_slots()   # Check calendars
    - schedule_interview()     # Auto-schedule + send invites
    - collect_feedback()       # Structured feedback forms
    - aggregate_scores()       # Decision dashboard
```

**3. Onboarding Service**
```python
class OnboardingService:
    - create_checklist()       # Auto-generate tasks
    - track_progress()         # Monitor completion
    - trigger_provisioning()   # IT account creation
    - assess_skills()          # Skill gap analysis
```

**4. Analytics Service**
```python
class AnalyticsService:
    - calculate_funnel()       # Drop-off rates
    - time_to_hire()           # Average TTH
    - source_roi()             # Best job portals
    - interviewer_stats()      # Feedback quality
```

---

## 🧠 Central AI Intelligence Layer

### AI/ML Components

**1. Resume Parser (NLP)**

**Technology**: Spacy + GPT-4

**Process**:
```
PDF/Word Resume → Text Extraction → NER → Structured JSON
```

**Output**:
```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "skills": ["Python", "Django", "AWS", "Docker"],
  "experience": [
    {
      "company": "Tech Corp",
      "role": "Backend Engineer",
      "duration": "2019-2024",
      "years": 5.0
    }
  ],
  "education": [
    {"degree": "B.Tech", "field": "Computer Science", "year": 2019}
  ]
}
```

---

**2. Candidate Scoring Engine (ML)**

**Algorithm**: Multi-factor weighted scoring

**Factors**:
```python
score = (
    skill_match * 0.40 +        # Semantic similarity to JD
    experience_fit * 0.25 +     # Years + relevance
    education_match * 0.15 +    # Degree + college tier
    availability * 0.10 +       # Notice period
    salary_alignment * 0.10     # Budget fit
)
```

**Technology**:
- Skill matching: Sentence Transformers (semantic embeddings)
- Vector similarity: Cosine similarity via Pinecone
- Model: Custom scoring logic + XGBoost for refinement

---

**3. Recommendation Engine**

**Use Cases**:
- Suggest interview panel members
- Recommend learning paths for new hires
- Predict optimal offer range

**Technology**: Collaborative filtering + Content-based

**Example - Interview Panel Recommendation**:
```python
# Factors considered:
- Interviewer expertise match
- Current workload
- Past feedback quality
- Interview outcome success rate
```

---

**4. Attrition Predictor**

**Model**: XGBoost Classifier

**Input Features** (40+ signals):
```python
features = [
    'email_activity_score',        # Email engagement
    'meeting_attendance_rate',     # Meeting participation
    'code_commit_frequency',       # Productivity
    'sentiment_scores',            # Check-in sentiment
    'tenure_days',                 # Time in company
    'manager_1on1_frequency',      # Manager engagement
    'training_completion_rate',    # Learning engagement
    ...
]
```

**Output**:
```json
{
  "attrition_probability": 0.78,
  "risk_level": "HIGH",
  "contributing_factors": [
    "Low email activity (30% below average)",
    "Negative sentiment in last 2 check-ins",
    "Missed 3 team meetings"
  ],
  "recommended_actions": [
    "Manager to schedule urgent 1:1",
    "Review workload distribution",
    "Offer mentorship support"
  ]
}
```

---

**5. LLM Integration (GPT-4 via LangChain)**

**Use Cases**:
- Chatbot conversations (RAG-powered)
- Personalized email generation
- Interview question suggestions
- Feedback analysis and summarization

**Architecture**:
```mermaid
graph LR
    A[User Query] --> B[LangChain Agent]
    B --> C{Intent Classification}
    C -->|Data Query| D[Vector DB Search]
    C -->|Action| E[API Function Call]
    C -->|General| F[GPT-4 Generation]
    D --> G[Context Retrieved]
    G --> F
    E --> H[Action Executed]
    F --> I[Response Generated]
    H --> I
    I --> J[User Response]
```

**Implementation**:
```python
from langchain.agents import initialize_agent
from langchain.tools import Tool

tools = [
    Tool(name="get_candidates", func=get_candidates_by_filter),
    Tool(name="schedule_interview", func=schedule_interview),
    Tool(name="send_email", func=send_bulk_email),
]

agent = initialize_agent(tools, llm=GPT4, agent_type="openai-functions")
response = agent.run("Schedule interviews for top 5 backend candidates")
```

---

## 💾 Data Layer Architecture

### 1. Multi-Tenant PostgreSQL Database

**Multi-Tenancy Strategy**: Row-Level Security (RLS)

**Schema Design**:

**Core Tables**:
```sql
-- Tenant table (each GCC company)
CREATE TABLE tenants (
    tenant_id UUID PRIMARY KEY,
    company_name VARCHAR(255),
    subscription_tier VARCHAR(50),
    created_at TIMESTAMP
);

-- Users table (recruiters, managers, candidates)
CREATE TABLE users (
    user_id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(tenant_id),
    email VARCHAR(255) UNIQUE,
    role VARCHAR(50),  -- admin, recruiter, hiring_manager, candidate
    created_at TIMESTAMP
);

-- Candidates table
CREATE TABLE candidates (
    candidate_id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(tenant_id),
    name VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(20),
    resume_url VARCHAR(500),
    parsed_data JSONB,  -- Flexible storage for parsed resume
    overall_score DECIMAL(5,2),
    current_stage VARCHAR(50),
    source VARCHAR(100),
    applied_date TIMESTAMP,
    status VARCHAR(50)
);

-- Jobs table
CREATE TABLE jobs (
    job_id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(tenant_id),
    title VARCHAR(255),
    department VARCHAR(100),
    hiring_manager_id UUID REFERENCES users(user_id),
    required_skills JSONB,
    experience_min INT,
    experience_max INT,
    salary_min DECIMAL(10,2),
    salary_max DECIMAL(10,2),
    status VARCHAR(50),
    created_date TIMESTAMP
);

-- Interviews table
CREATE TABLE interviews (
    interview_id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(tenant_id),
    candidate_id UUID REFERENCES candidates(candidate_id),
    job_id UUID REFERENCES jobs(job_id),
    interviewer_id UUID REFERENCES users(user_id),
    scheduled_time TIMESTAMP,
    round INT,
    meeting_link VARCHAR(500),
    status VARCHAR(50)
);

-- Feedback table
CREATE TABLE feedback (
    feedback_id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(tenant_id),
    interview_id UUID REFERENCES interviews(interview_id),
    interviewer_id UUID REFERENCES users(user_id),
    technical_score INT,
    communication_score INT,
    problem_solving_score INT,
    cultural_fit_score INT,
    overall_recommendation VARCHAR(50),
    comments TEXT,
    timestamp TIMESTAMP
);
```

**Row-Level Security**:
```sql
-- Only show data for user's tenant
ALTER TABLE candidates ENABLE ROW LEVEL SECURITY;

CREATE POLICY tenant_isolation ON candidates
    USING (tenant_id = current_setting('app.current_tenant')::UUID);
```

---

### 2. Redis Cache Layer

**Use Cases**:
- Session storage (JWT tokens)
- API response caching
- Real-time data (active interviews, online users)
- Task queue for async jobs (Celery)

**Example**:
```python
# Cache candidate list for faster retrieval
cache_key = f"candidates:{tenant_id}:{job_id}"
cached_data = redis.get(cache_key)

if not cached_data:
    data = db.query(Candidate).filter_by(job_id=job_id).all()
    redis.setex(cache_key, 300, json.dumps(data))  # Cache 5 min
```

---

### 3. Vector Database (Pinecone)

**Purpose**: Semantic search for candidates and jobs

**Process**:
```
Resume Text → Sentence Embeddings → Store in Pinecone
Job Description → Sentence Embeddings → Query similar resumes
```

**Implementation**:
```python
from sentence_transformers import SentenceTransformer
import pinecone

model = SentenceTransformer('all-MiniLM-L6-v2')

# Index resume
resume_text = "Python developer with 5 years Django experience..."
embedding = model.encode(resume_text)
pinecone.upsert([(candidate_id, embedding, metadata)])

# Search similar candidates
job_description = "Backend engineer needed, Python, Django, AWS"
query_embedding = model.encode(job_description)
results = pinecone.query(query_embedding, top_k=10)
```

---

## 🔐 Security Architecture

### 1. Authentication & Authorization

**Technology**: JWT (JSON Web Tokens)

**Flow**:
```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant API
    participant DB
    
    User->>Frontend: Login (email, password)
    Frontend->>API: POST /api/v1/auth/login
    API->>DB: Verify credentials
    DB-->>API: User found
    API-->>Frontend: JWT Token + Refresh Token
    Frontend->>Frontend: Store in localStorage
    User->>Frontend: Access /candidates
    Frontend->>API: GET /api/v1/candidates (with JWT)
    API->>API: Validate JWT + Check role
    API->>DB: Query candidates (with tenant filter)
    DB-->>API: Candidates data
    API-->>Frontend: JSON response
```

**JWT Payload**:
```json
{
  "user_id": "uuid",
  "tenant_id": "uuid",
  "role": "recruiter",
  "exp": 1703000000
}
```

---

### 2. Role-Based Access Control (RBAC)

**Roles & Permissions**:

| Role | Permissions |
|------|-------------|
| **Super Admin** | Manage tenants, view all data, system config |
| **Company Admin** | Manage users, departments, view all hiring data |
| **Recruiter** | Source, screen, schedule, view assigned candidates |
| **Hiring Manager** | View pipeline for their roles, provide feedback, make decisions |
| **Interviewer** | View assigned candidates, submit feedback |
| **Candidate** | View own application status, chat with bot |

**Implementation**:
```python
from functools import wraps

def require_role(allowed_roles):
    def decorator(func):
        @wraps(func)
        async def wrapper(request, *args, **kwargs):
            user_role = request.state.user.role
            if user_role not in allowed_roles:
                raise HTTPException(status_code=403, detail="Forbidden")
            return await func(request, *args, **kwargs)
        return wrapper
    return decorator

@app.get("/candidates")
@require_role(["recruiter", "hiring_manager", "admin"])
async def get_candidates(request):
    # Only accessible by recruiters, managers, admins
    ...
```

---

### 3. Data Security

**Encryption**:
- ✅ **At Rest**: Database encryption (PostgreSQL TDE)
- ✅ **In Transit**: HTTPS/TLS for all API calls
- ✅ **Sensitive Data**: Hash passwords (bcrypt), encrypt PII

**Data Isolation**:
- ✅ **Tenant-level**: Row-level security ensures Tenant A can't see Tenant B's data
- ✅ **User-level**: Recruiters only see assigned candidates
- ✅ **API-level**: All queries filtered by `tenant_id` from JWT

**Compliance**:
- ✅ GDPR-ready (data deletion, export)
- ✅ Audit logs (who accessed what, when)
- ✅ PII protection (masked in logs)

---

## 🚀 Hackathon-Feasible MVP Architecture

### Simplified Stack for 4-Week Hackathon

**What to Build**:
```
Week 1: Backend + Database
- FastAPI basic CRUD for candidates, jobs
- PostgreSQL setup with multi-tenant schema
- Resume upload + parsing (simple PDF extraction)

Week 2: AI Layer
- Resume parsing with GPT-4 API
- Basic scoring algorithm (skill match only)
- Candidate ranking endpoint

Week 3: Frontend
- Next.js dashboard (candidates list, job list)
- Simple chatbot widget (GPT-4 API)
- Real-time updates with WebSocket

Week 4: Polish + Demo
- UI/UX improvements
- Analytics dashboard
- Demo video + presentation
```

**Technology Choices for Speed**:
- ✅ **No custom ML models**: Use GPT-4 API for everything (parsing, scoring, chatbot)
- ✅ **No complex infra**: Deploy on Vercel (frontend) + Railway/Render (backend)
- ✅ **Use SaaS**: Pinecone (vector DB), OpenAI (LLM), SendGrid (email)
- ✅ **Minimal auth**: Simple JWT, no OAuth initially
- ✅ **SQLite in demo**: Switch to PostgreSQL only if deploying

---

## 📐 Architecture Diagrams Summary

### System Flow (End-to-End)

```mermaid
graph TB
    A[Recruiter uploads resume] --> B[FastAPI receives file]
    B --> C[AI Parser extracts skills]
    C --> D[Store in PostgreSQL + Pinecone]
    D --> E[Auto-score candidate]
    E --> F[Display in dashboard]
    F --> G[Recruiter shortlists]
    G --> H[AI finds interview slots]
    H --> I[Calendar invites sent]
    I --> J[Interview conducted]
    J --> K[Feedback collected]
    K --> L[Decision dashboard]
    L --> M{Decision}
    M -->|Reject| N[Auto-email rejection]
    M -->|Hire| O[Generate offer]
    O --> P[Onboarding workflow triggered]
    P --> Q[New hire completes checklist]
```

---

## 🎯 Key Architectural Decisions

**1. Why Next.js?**
- Server-side rendering for SEO
- Fast development with React
- Easy deployment on Vercel

**2. Why FastAPI?**
- Fastest Python web framework
- Auto API docs (Swagger)
- Easy AI/ML library integration

**3. Why PostgreSQL?**
- JSONB support (flexible schema)
- Row-level security (multi-tenancy)
- Battle-tested reliability

**4. Why GPT-4 API?**
- No need to train custom models
- Handles parsing, chatbot, generation
- Faster hackathon development

**5. Why Pinecone?**
- Managed vector DB (no DevOps)
- Fast semantic search
- Easy integration

---

## ✅ Architecture Checklist

- [x] **Frontend**: Modern React dashboard + chatbot
- [x] **Backend**: Scalable FastAPI services
- [x] **AI Layer**: GPT-4 + ML for intelligence
- [x] **Database**: Multi-tenant PostgreSQL
- [x] **Security**: JWT + RBAC + encryption
- [x] **Real-time**: WebSocket for live updates
- [x] **Caching**: Redis for performance
- [x] **Search**: Pinecone for semantic matching

---

**Architecture is simple, scalable, and hackathon-ready!** 🏆
