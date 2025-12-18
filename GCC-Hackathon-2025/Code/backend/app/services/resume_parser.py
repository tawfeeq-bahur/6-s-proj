"""
Resume Parser Service using OpenAI GPT-4
Extracts structured data from resume PDFs/Word documents
"""

from typing import Dict, Any, Optional
import PyPDF2
import docx
from openai import OpenAI
from app.core.config import settings
import json


class ResumeParserService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            raise Exception(f"Error extracting PDF: {str(e)}")
        return text
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from Word document"""
        try:
            doc = docx.Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        except Exception as e:
            raise Exception(f"Error extracting DOCX: {str(e)}")
        return text
    
    def parse_resume(self, file_path: str) -> Dict[str, Any]:
        """
        Parse resume using GPT-4
        Returns structured JSON with extracted information
        """
        # Extract text based on file type
        if file_path.endswith('.pdf'):
            resume_text = self.extract_text_from_pdf(file_path)
        elif file_path.endswith('.docx'):
            resume_text = self.extract_text_from_docx(file_path)
        else:
            raise ValueError("Unsupported file format. Use PDF or DOCX.")
        
        # GPT-4 prompt for structured extraction
        prompt = f"""
Extract the following information from this resume and return it as a JSON object.
Be accurate and thorough. If information is not found, use null.

Required fields:
- name: Full name of candidate
- email: Email address
- phone: Phone number
- skills: Array of technical skills (programming languages, frameworks, tools)
- experience: Array of work experiences, each with:
  - company: Company name
  - role: Job title
  - start_date: Start date (YYYY-MM format if possible)
  - end_date: End date or "present"
  - duration_years: Approximate duration in years (float)
  - key_achievements: Array of notable achievements
- education: Array of education, each with:
  - degree: Degree name (B.Tech, M.S., etc.)
  - field: Field of study
  - university: University/college name
  - year: Graduation year
- certifications: Array of certifications
- total_experience_years: Total years of professional experience (float)

Resume Text:
{resume_text}

Return ONLY valid JSON, no other text.
"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a resume parsing expert. Extract information accurately and return valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,  # Low temperature for consistent extraction
                max_tokens=2000
            )
            
            # Parse GPT-4 response
            result = response.choices[0].message.content
            parsed_data = json.loads(result)
            
            return parsed_data
            
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse GPT-4 response as JSON: {str(e)}")
        except Exception as e:
            raise Exception(f"Resume parsing failed: {str(e)}")
    
    def quick_parse(self, resume_text: str) -> Dict[str, Any]:
        """
        Quick parse from resume text directly (for demo/testing)
        """
        prompt = f"""
Extract key information from this resume text and return as JSON:
{{
  "name": "...",
  "email": "...",
  "skills": ["...", "..."],
  "total_experience_years": 5.0
}}

Resume:
{resume_text[:1000]}  # Limit to first 1000 chars for speed

Return ONLY JSON.
"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",  # Faster for quick parse
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                max_tokens=500
            )
            
            result = response.choices[0].message.content
            return json.loads(result)
        except:
            # Fallback if parsing fails
            return {
                "name": "Unknown",
                "email": None,
                "skills": [],
                "total_experience_years": 0
            }


# Singleton instance
resume_parser = ResumeParserService()
