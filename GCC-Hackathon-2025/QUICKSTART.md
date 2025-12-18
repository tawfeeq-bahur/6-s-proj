# Quick Start Guide - HireIQ Platform

Follow these steps to get the backend running in ~10 minutes!

## Prerequisites

- Python 3.10 or higher
- PostgreSQL installed OR Supabase account (free)
- OpenAI API key (get $5 free credit)

## Step-by-Step Setup

### 1. Database Setup (Choose One)

#### Option A: Supabase (Easiest - Recommended) ⭐

```bash
1. Go to https://supabase.com/
2. Sign up (free)
3. Create new project
4. Wait 2 minutes for database to provision
5. Go to Settings → Database
6. Copy "URI" (starts with postgresql://)
```

#### Option B: Local PostgreSQL

```bash
# Windows: Download and install PostgreSQL
# Then create database
psql -U postgres
CREATE DATABASE hireiq;
\q
```

### 2. Backend Setup

```bash
# Navigate to backend folder
cd D:\PROJECTS\6S\GCC-Hackathon-2025\Code\backend

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies (takes 2-3 minutes)
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy example env file
copy .env.example .env

# Edit .env file with your editor
notepad .env
```

**Minimal .env configuration**:
```env
DATABASE_URL=postgresql://your-connection-string-here
SECRET_KEY=your-super-secret-key-12345
OPENAI_API_KEY=sk-your-openai-key-here
```

**Get OpenAI key**:
1. Go to https://platform.openai.com/api-keys
2. Sign up (get $5 free credit)
3. Create new API key
4. Copy and paste in .env

### 4. Create Sample Data

```bash
# This creates demo users, jobs, and candidates
python create_sample_data.py
```

You'll see:
```
✅ Created tenant: Demo GCC India
✅ Created 4 users
✅ Created 3 jobs
✅ Created 8 candidates
```

### 5. Start Server

```bash
uvicorn app.main:app --reload --port 8000
```

You should see:
```
INFO: Uvicorn running on http://127.0.0.1:8000
INFO: Application startup complete.
```

### 6. Test It!

Open browser: **http://localhost:8000/docs**

You'll see Swagger UI with all APIs!

## Quick Demo Flow

### Test 1: Login

1. Click **POST /api/v1/auth/login**
2. Click "Try it out"
3. Enter:
   - username: `recruiter@demogcc.com`
   - password: `password123`
4. Click "Execute"
5. **Copy the `access_token`** from response

### Test 2: View Candidates

1. Click **GET /api/v1/candidates**
2. Click "Try it out"
3. Click "Authorize" button (🔒 top right)
4. Paste token: `Bearer YOUR_TOKEN_HERE`
5. Click "Authorize"
6. Go back and click "Execute"
7. See list of 8 sample candidates!

### Test 3: Upload Resume (AI Parsing)

1. Click **POST /api/v1/candidates/upload-resume**
2. Click "Try it out"
3. Upload a PDF/Word resume
4. Watch AI parse it into structured JSON!
5. See auto-calculated score!

## Common Issues

**Can't connect to database**
```
Check DATABASE_URL is correct
If using Supabase, make sure you copied the URI, not just the password
```

**OpenAI error**
```
Check OPENAI_API_KEY is valid (starts with sk-)
Login to platform.openai.com to check you have credits
Free tier gives $5 credit for first 3 months
```

**Module not found**
```
Make sure venv is activated: venv\Scripts\activate
Re-run: pip install -r requirements.txt
```

## What Can You Demo?

✅ **Multi-tenant system** - Multiple companies in one platform  
✅ **AI resume parsing** - Upload PDF → Get structured data  
✅ **Intelligent scoring** - 5-factor weighted algorithm  
✅ **Role-based access** - Different permissions per role  
✅ **Complete CRUD** - Candidates, Jobs, Interviews  
✅ **Analytics** - Funnel metrics, time-to-hire, source effectiveness  
✅ **Chatbot** - Natural language queries (pattern-matching demo)

## Next Steps

1. ✅ Explore all APIs in Swagger UI
2. ✅ Test resume upload with real resumes
3. ✅ Check analytics endpoints
4. ✅ Try chatbot queries
5. 📊 Create PowerPoint from documentation
6. 🎥 Record demo video
7. 🏆 Win hackathon!

## Need Help?

Check **PROJECT_STATUS.md** for detailed info on:
- What's built vs what needs setup
- Architecture details
- API documentation
- Troubleshooting guide

---

**That's it! You're ready to demo! 🚀**

Total setup time: **~10-15 minutes**
