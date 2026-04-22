markdown# 🤖 Resume Review Multi-Agent System

An AI-powered resume review system built with **CrewAI** and **Groq** that uses three specialized agents working in sequence to analyze a resume against a job description.

## 🎯 How It Works
Resume + Job Description
↓
[Parser Agent]   → Extracts structured info from resume
↓
[Reviewer Agent]  → Scores fit against the job (0–100)
↓
[Coach Agent]    → Gives 5 specific improvement tips
↓
Final Report

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| CrewAI | Multi-agent orchestration |
| Groq (llama-3.3-70b) | Free, fast LLM |
| Streamlit | Web UI |
| PyPDF2 | PDF parsing |

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/Marvis-del/resume-review-agent.git
cd resume-review-agent
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Set up your API key
```bash
cp .env.example .env
# Add your Groq API key inside .env
# Get a free key at console.groq.com
```

### 5. Run the app
```bash
# Web UI
python -m streamlit run app.py

# CLI
python main.py
```

## 📁 Project Structure
resume-review-agent/
├── agents/
│   ├── parser_agent.py    # Extracts resume info
│   ├── reviewer_agent.py  # Scores job fit
│   └── coach_agent.py     # Gives improvement tips
├── tasks/
│   └── tasks.py           # Task definitions
├── app.py                 # Streamlit web UI
├── main.py                # CLI entry point
├── sample_resume.txt      # Test resume
└── requirements.txt

## 💡 Skills Demonstrated
- Multi-agent system design with CrewAI
- Agentic AI / LLM orchestration
- Sequential task pipelines
- REST API and LLM integration
- Full-stack AI app development

