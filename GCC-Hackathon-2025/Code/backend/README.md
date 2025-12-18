# HireIQ - AI-Powered Hiring Platform

Backend API built with FastAPI

## Setup

### Prerequisites
- Python 3.10+
- PostgreSQL
- Redis (optional, for caching)

### Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

Create `.env` file:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/hireiq
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=your-openai-key
PINECONE_API_KEY=your-pinecone-key
PINECONE_ENVIRONMENT=us-west1-gcp
```

### Run

```bash
uvicorn app.main:app --reload --port 8000
```

API will be available at: http://localhost:8000
Swagger docs at: http://localhost:8000/docs

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── api/
│   │   └── routes/          # API endpoints
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas  
│   ├── services/            # Business logic
│   └── core/                # Config, auth, database
├── requirements.txt
└── README.md
```
