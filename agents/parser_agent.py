import os
from dotenv import load_dotenv
from crewai import Agent

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

def create_parser_agent():
    return Agent(
        role="Resume Parser",
        goal=(
            "Extract and organize all key information from the resume into a clear, "
            "structured format including contact info, skills, work experience, education, "
            "certifications, and projects."
        ),
        backstory=(
            "You are a meticulous HR analyst with 10+ years of experience reading "
            "thousands of resumes across various industries. You have a sharp eye for "
            "detail and can identify both explicit and implied skills from any resume format."
        ),
        llm="groq/llama-3.3-70b-versatile",
        verbose=True,
        allow_delegation=False,
    )