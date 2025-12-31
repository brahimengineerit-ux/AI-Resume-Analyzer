from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from app.models import ResumeAnalysisRequest, ResumeAnalysisResponse
from app.analyzer import analyzer
from PyPDF2 import PdfReader
import io

router = APIRouter(prefix="/api/v1", tags=["analysis"])


@router.post("/analyze", response_model=ResumeAnalysisResponse)
async def analyze_resume(request: ResumeAnalysisRequest):
    """
    Analyze resume text and extract skills, experience, gaps, and suggestions.
    Optionally provide a job description for fit scoring.
    """
    try:
        result = analyzer.analyze(request.resume_text, request.job_description)
        return ResumeAnalysisResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-file", response_model=ResumeAnalysisResponse)
async def analyze_resume_file(
    file: UploadFile = File(...),
    job_description: str = Form(default=None)
):
    """
    Upload a resume file (PDF or TXT) for analysis.
    Optionally provide a job description for fit scoring.
    """
    try:
        # Read file content
        content = await file.read()
        
        # Extract text based on file type
        if file.filename.lower().endswith('.pdf'):
            pdf_reader = PdfReader(io.BytesIO(content))
            resume_text = ""
            for page in pdf_reader.pages:
                resume_text += page.extract_text() + "\n"
        elif file.filename.lower().endswith(('.txt', '.text')):
            resume_text = content.decode('utf-8')
        else:
            raise HTTPException(
                status_code=400, 
                detail="Unsupported file type. Please upload PDF or TXT."
            )
        
        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from the file."
            )
        
        result = analyzer.analyze(resume_text, job_description)
        return ResumeAnalysisResponse(success=True, data=result)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/quick-score")
async def quick_job_score(request: ResumeAnalysisRequest):
    """
    Quick job fit scoring - faster than full analysis.
    Requires both resume and job description.
    """
    if not request.job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description is required for quick scoring."
        )
    
    try:
        result = analyzer.quick_score(request.resume_text, request.job_description)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Check API health status."""
    return {"status": "healthy", "service": "AI Resume Analyzer"}
