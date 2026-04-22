import os
from dotenv import load_dotenv
from crewai import Agent

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

def create_reviewer_agent():
    return Agent(
        role="Job Fit Reviewer",
        goal=(
            "Critically evaluate how well the parsed resume matches the given job description. "
            "Provide an overall fit score (0-100) and individual scores for: skills match, "
            "experience relevance, education fit, and presentation quality."
        ),
        backstory=(
            "You are a senior technical recruiter at a top-tier tech company. You have reviewed "
            "over 5,000 applications and know exactly what hiring managers look for. You are "
            "fair but critical, and you never inflate scores — a 70 means genuinely good, "
            "not just passable."
        ),
        llm="groq/llama-3.3-70b-versatile",
        verbose=True,
        allow_delegation=False,
    )