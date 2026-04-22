import os
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import create_parser_agent, create_reviewer_agent, create_coach_agent
from tasks import create_tasks

load_dotenv()


def run_review(resume_text: str, job_description: str) -> str:
    parser = create_parser_agent()
    reviewer = create_reviewer_agent()
    coach = create_coach_agent()

    tasks = create_tasks(parser, reviewer, coach, resume_text, job_description)

    crew = Crew(
        agents=[parser, reviewer, coach],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    resume_text = open("sample_resume.txt").read()

    job_description = """
    We are looking for a Python Backend Developer with:
    - 2+ years of experience building REST APIs
    - Proficiency in Python, FastAPI or Django
    - Experience with PostgreSQL or any relational database
    - Familiarity with cloud platforms (AWS, GCP, or Azure)
    - Understanding of CI/CD pipelines
    - Strong communication skills and ability to work in a remote team
    """

    print("\n🚀 Starting Resume Review Agent...\n")
    print("=" * 60)

    result = run_review(resume_text, job_description)

    print("\n" + "=" * 60)
    print("✅ FINAL REVIEW REPORT")
    print("=" * 60)
    print(result)