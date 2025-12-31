from pydantic import BaseModel, Field
from typing import Any


class ResumeAnalysisRequest(BaseModel):
    resume_text: str = Field(description="The resume text content to analyze")
    job_description: str | None = Field(default=None, description="Optional job description to match against")


class Skill(BaseModel):
    name: str
    level: str = Field(description="beginner, intermediate, advanced, expert")
    category: str = Field(description="technical, soft, language, tool")


class Experience(BaseModel):
    title: str
    company: str | None = None
    duration: str | None = None
    highlights: list[str] = []


class Education(BaseModel):
    degree: str
    institution: str | None = None
    year: str | None = None
    field: str | None = None


class AnalysisResult(BaseModel):
    # Personal Info
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    location: str | None = None
    
    # Professional Summary
    summary: str | None = None
    years_of_experience: int | None = None
    
    # Extracted Data
    skills: list[Skill] = []
    experience: list[Experience] = []
    education: list[Education] = []
    
    # Analysis
    strengths: list[str] = []
    gaps: list[str] = []
    suggestions: list[str] = []
    
    # Job Fit (if job description provided)
    job_fit_score: int | None = Field(default=None, description="Score 0-100")
    matching_skills: list[str] = []
    missing_skills: list[str] = []
    fit_summary: str | None = None


class ResumeAnalysisResponse(BaseModel):
    success: bool
    data: AnalysisResult | None = None
    error: str | None = None
