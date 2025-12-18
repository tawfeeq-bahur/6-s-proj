"""
Candidate Scoring Service
Multi-factor weighted scoring algorithm
"""

from typing import Dict, Any, Optional, List
from datetime import datetime


class CandidateScoringService:
    
    def __init__(self):
        # Scoring weights (must sum to 1.0)
        self.weights = {
            "skill_match": 0.40,
            "experience_fit": 0.25,
            "education_match": 0.15,
            "availability": 0.10,
            "salary_alignment": 0.10
        }
    
    def calculate_skill_match(
        self, 
        candidate_skills: List[str], 
        required_skills: List[str],
        semantic_similarity: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Calculate skill match score
        If semantic_similarity is provided (from embedding model), use it
        Otherwise, use simple keyword matching
        """
        if semantic_similarity is not None:
            # Use semantic similarity from embedding model
            score = semantic_similarity * 100
        else:
            # Fallback: Simple keyword matching
            if not required_skills:
                score = 100.0
            else:
                candidate_skills_lower = [s.lower() for s in candidate_skills]
                required_skills_lower = [s.lower() for s in required_skills]
                
                matches = sum(1 for skill in required_skills_lower if skill in candidate_skills_lower)
                score = (matches / len(required_skills)) * 100
        
        return {
            "score": min(score, 100.0),
            "matched_skills": [s for s in required_skills if s.lower() in [cs.lower() for cs in candidate_skills]],
            "missing_skills": [s for s in required_skills if s.lower() not in [cs.lower() for cs in candidate_skills]]
        }
    
    def calculate_experience_fit(
        self,
        candidate_exp: float,
        min_required: Optional[int],
        max_required: Optional[int]
    ) -> Dict[str, Any]:
        """
        Calculate experience fit score
        Perfect fit: within range
        Under-qualified: below min
        Over-qualified: above max (flight risk)
        """
        if min_required is None or max_required is None:
            return {"score": 100.0, "note": "No experience requirement specified"}
        
        if candidate_exp < min_required:
            # Under-qualified: proportional penalty
            score = max(0, (candidate_exp / min_required) * 100)
            note = f"Under-qualified: {candidate_exp} years vs {min_required}+ required"
        elif candidate_exp > max_required:
            # Over-qualified: slight penalty for each year over
            penalty = (candidate_exp - max_required) * 5
            score = max(60, 100 - penalty)
            note = f"Over-qualified: {candidate_exp} years vs {min_required}-{max_required} range (flight risk)"
        else:
            # Perfect fit
            score = 100.0
            note = f"Excellent fit: {candidate_exp} years within {min_required}-{max_required} range"
        
        return {"score": min(score, 100.0), "note": note}
    
    def calculate_education_match(
        self,
        candidate_education: Optional[Dict[str, str]]
    ) -> Dict[str, Any]:
        """
        Calculate education match score
        Based on degree and university tier
        """
        if not candidate_education:
            return {"score": 70.0, "note": "No education data available"}
        
        degree = candidate_education.get("degree", "").upper()
        university = candidate_education.get("university", "").upper()
        
        # Degree scoring
        degree_scores = {
            "B.TECH": 100,
            "B.E": 100,
            "M.TECH": 105,
            "M.S": 105,
            "MCA": 90,
            "BCA": 80,
            "B.SC": 80
        }
        
        # Check for CS/IT field bonus
        field = candidate_education.get("field", "").upper()
        field_bonus = 10 if "COMPUTER" in field or "SOFTWARE" in field or "IT" in field else 0
        
        # University tier scoring (simplified)
        tier_scores = {
            "IIT": 100,
            "NIT": 95,
            "BITS": 95,
            "IIIT": 90
        }
        
        # Get scores
        degree_score = 85  # Default
        for deg, score in degree_scores.items():
            if deg in degree:
                degree_score = score
                break
        
        tier_score = 70  # Default
        for tier, score in tier_scores.items():
            if tier in university:
                tier_score = score
                break
        
        # Average with field bonus
        final_score = min(((degree_score + tier_score) / 2) + field_bonus, 100)
        
        return {
            "score": final_score,
            "degree_score": degree_score,
            "tier_score": tier_score,
            "note": f"{degree} from {university}"
        }
    
    def calculate_availability(
        self,
        notice_period_days: Optional[int]
    ) -> Dict[str, Any]:
        """
        Calculate availability score based on notice period
        """
        if notice_period_days is None:
            return {"score": 85.0, "note": "Notice period not specified"}
        
        # Scoring based on notice period
        if notice_period_days == 0:
            score = 100.0
            note = "Immediate joiner"
        elif notice_period_days <= 15:
            score = 95.0
            note = "15 days notice"
        elif notice_period_days <= 30:
            score = 90.0
            note = "30 days notice"
        elif notice_period_days <= 60:
            score = 75.0
            note = "60 days notice"
        elif notice_period_days <= 90:
            score = 60.0
            note = "90 days notice (long wait)"
        else:
            score = 40.0
            note = f"{notice_period_days} days notice (very long)"
        
        return {"score": score, "note": note}
    
    def calculate_salary_alignment(
        self,
        candidate_expectation: Optional[float],
        budget_max: Optional[float]
    ) -> Dict[str, Any]:
        """
        Calculate salary alignment score
        """
        if candidate_expectation is None or budget_max is None:
            return {"score": 85.0, "note": "Salary data not available"}
        
        if candidate_expectation <= budget_max:
            score = 100.0
            note = f"Within budget (₹{candidate_expectation}L vs ₹{budget_max}L max)"
        else:
            # Penalty for budget overrun
            gap_percent = ((candidate_expectation - budget_max) / budget_max) * 100
            score = max(0, 100 - (gap_percent * 2))
            note = f"Above budget: ₹{candidate_expectation}L vs ₹{budget_max}L ({gap_percent:.1f}% over)"
        
        return {"score": min(score, 100.0), "note": note}
    
    def score_candidate(
        self,
        candidate_data: Dict[str, Any],
        job_requirements: Dict[str, Any],
        semantic_similarity: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Calculate overall candidate score using all factors
        
        Args:
            candidate_data: Parsed candidate information
            job_requirements: Job requirements
            semantic_similarity: Pre-calculated semantic similarity (0-1)
        
        Returns:
            Detailed scoring breakdown
        """
        # Calculate individual scores
        skill_result = self.calculate_skill_match(
            candidate_data.get("skills", []),
            job_requirements.get("required_skills", []),
            semantic_similarity
        )
        
        experience_result = self.calculate_experience_fit(
            candidate_data.get("total_experience_years", 0),
            job_requirements.get("experience_min"),
            job_requirements.get("experience_max")
        )
        
        education_result = self.calculate_education_match(
            candidate_data.get("education", [{}])[0] if candidate_data.get("education") else None
        )
        
        availability_result = self.calculate_availability(
            candidate_data.get("notice_period_days")
        )
        
        salary_result = self.calculate_salary_alignment(
            candidate_data.get("salary_expectation"),
            job_requirements.get("salary_max")
        )
        
        # Calculate weighted overall score
        overall_score = (
            skill_result["score"] * self.weights["skill_match"] +
            experience_result["score"] * self.weights["experience_fit"] +
            education_result["score"] * self.weights["education_match"] +
            availability_result["score"] * self.weights["availability"] +
            salary_result["score"] * self.weights["salary_alignment"]
        )
        
        # Determine recommendation
        if overall_score >= 90:
            recommendation = "Exceptional fit - Top 5%"
            priority = "high"
        elif overall_score >= 80:
            recommendation = "Strong candidate - Top 15%"
            priority = "high"
        elif overall_score >= 70:
            recommendation = "Good candidate - Acceptable"
            priority = "medium"
        elif overall_score >= 60:
            recommendation = "Marginal fit - Borderline"
            priority = "low"
        else:
            recommendation = "Weak fit - Likely reject"
            priority = "low"
        
        return {
            "overall_score": round(overall_score, 2),
            "recommendation": recommendation,
            "priority": priority,
            "breakdown": {
                "skill_match": {
                    "score": round(skill_result["score"], 2),
                    "weight": self.weights["skill_match"],
                    "contribution": round(skill_result["score"] * self.weights["skill_match"], 2),
                    "details": skill_result
                },
                "experience_fit": {
                    "score": round(experience_result["score"], 2),
                    "weight": self.weights["experience_fit"],
                    "contribution": round(experience_result["score"] * self.weights["experience_fit"], 2),
                    "details": experience_result
                },
                "education_match": {
                    "score": round(education_result["score"], 2),
                    "weight": self.weights["education_match"],
                    "contribution": round(education_result["score"] * self.weights["education_match"], 2),
                    "details": education_result
                },
                "availability": {
                    "score": round(availability_result["score"], 2),
                    "weight": self.weights["availability"],
                    "contribution": round(availability_result["score"] * self.weights["availability"], 2),
                    "details": availability_result
                },
                "salary_alignment": {
                    "score": round(salary_result["score"], 2),
                    "weight": self.weights["salary_alignment"],
                    "contribution": round(salary_result["score"] * self.weights["salary_alignment"], 2),
                    "details": salary_result
                }
            }
        }


# Singleton instance
scoring_service = CandidateScoringService()
