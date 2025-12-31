# AI Resume Analyzer

Analyzes resumes to extract skills, experience, identify gaps, and match against job descriptions using OpenAI.

## Features

- 📄 **Resume Parsing** - Upload PDF or paste text
- 🔍 **Skill Extraction** - Identifies technical, soft, language, and tool skills
- 💼 **Experience Analysis** - Extracts work history with highlights
- 🎓 **Education Parsing** - Captures degrees and institutions
- 💪 **Strengths Identification** - Highlights candidate strengths
- ⚠️ **Gap Analysis** - Identifies areas for improvement
- 💡 **Suggestions** - Actionable improvement recommendations
- 🎯 **Job Matching** - Score resume against job descriptions
- ✓ **Skill Matching** - See matching and missing skills for a role

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

4. Run the server:
```bash
uvicorn app.main:app --reload
```

5. Open `http://localhost:8000` in your browser

## API Endpoints

### POST `/api/v1/analyze`
Full resume analysis with optional job matching.

**Request:**
```json
{
  "resume_text": "John Doe\nSoftware Engineer...",
  "job_description": "Looking for a Python developer..." // optional
}
```

### POST `/api/v1/analyze-file`
Upload resume file (PDF/TXT) for analysis.

**Form Data:**
- `file`: Resume file (PDF or TXT)
- `job_description`: Optional job description text

### POST `/api/v1/quick-score`
Quick job fit scoring without full analysis.

**Request:**
```json
{
  "resume_text": "...",
  "job_description": "..." // required
}
```

## Tech Stack

- **Backend:** Python, FastAPI
- **AI:** OpenAI GPT-4o-mini
- **PDF Parsing:** PyPDF2
- **Frontend:** HTML, CSS, JavaScript

## Project Structure

```
AI-Resume-Analyzer/
├── app/
│   ├── main.py          # FastAPI app
│   ├── config.py        # Settings
│   ├── models.py        # Pydantic schemas
│   ├── analyzer.py      # OpenAI analysis logic
│   └── routes.py        # API endpoints
├── static/
│   └── index.html       # Web UI
├── requirements.txt
├── .env.example
└── README.md
```

## License

MIT
