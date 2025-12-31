import json
from openai import OpenAI
from app.config import get_settings
from app.models import AnalysisResult


class ResumeAnalyzer:
    def __init__(self):
        settings = get_settings()
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
    
    def analyze(self, resume_text: str, job_description: str | None = None) -> AnalysisResult:
        """Analyze resume and optionally match against job description."""
        
        system_prompt = """You are an expert HR analyst and career coach. Analyze resumes thoroughly and provide actionable insights.

Your task is to:
1. Extract all relevant information from the resume
2. Identify skills (categorize as technical, soft, language, or tool)
3. Assess experience and education
4. Identify strengths and gaps
5. Provide improvement suggestions
6. If a job description is provided, calculate job fit score (0-100)

Return your analysis as valid JSON matching this exact structure:
{
    "name": "string or null",
    "email": "string or null",
    "phone": "string or null",
    "location": "string or null",
    "summary": "brief professional summary",
    "years_of_experience": number or null,
    "skills": [
        {"name": "skill name", "level": "beginner|intermediate|advanced|expert", "category": "technical|soft|language|tool"}
    ],
    "experience": [
        {"title": "job title", "company": "company name", "duration": "time period", "highlights": ["achievement 1", "achievement 2"]}
    ],
    "education": [
        {"degree": "degree name", "institution": "school name", "year": "graduation year", "field": "field of study"}
    ],
    "strengths": ["strength 1", "strength 2"],
    "gaps": ["gap 1", "gap 2"],
    "suggestions": ["suggestion 1", "suggestion 2"],
    "job_fit_score": number 0-100 or null (only if job description provided),
    "matching_skills": ["skill1", "skill2"] (only if job description provided),
    "missing_skills": ["skill1", "skill2"] (only if job description provided),
    "fit_summary": "string or null" (only if job description provided)
}

Be thorough but realistic in your assessment. Return ONLY valid JSON."""

        user_prompt = f"""Analyze this resume:

RESUME:
{resume_text}
"""
        
        if job_description:
            user_prompt += f"""

JOB DESCRIPTION TO MATCH AGAINST:
{job_description}

Please also calculate job fit score and identify matching/missing skills.
"""
        
        user_prompt += "\n\nReturn only the JSON analysis, nothing else."

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        
        result = response.choices[0].message.content
        data = json.loads(result)
        
        return AnalysisResult(**data)
    
    def quick_score(self, resume_text: str, job_description: str) -> dict:
        """Quick job fit scoring without full analysis."""
        
        system_prompt = """You are a job matching expert. Quickly assess how well a resume matches a job description.

Return JSON with:
{
    "score": 0-100,
    "matching_keywords": ["keyword1", "keyword2"],
    "missing_keywords": ["keyword1", "keyword2"],
    "recommendation": "brief recommendation"
}"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"RESUME:\n{resume_text}\n\nJOB:\n{job_description}"}
            ],
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        
        return json.loads(response.choices[0].message.content)


analyzer = ResumeAnalyzer()
