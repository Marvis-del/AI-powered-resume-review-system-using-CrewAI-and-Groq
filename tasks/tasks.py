from crewai import Task


def create_tasks(parser, reviewer, coach, resume_text: str, job_description: str):

    parse_task = Task(
        description=(
            f"Parse the following resume thoroughly and extract all key information.\n\n"
            f"RESUME:\n{resume_text}\n\n"
            f"Return a structured summary covering:\n"
            f"- Full name and contact details\n"
            f"- Technical and soft skills (list all)\n"
            f"- Work experience (company, role, duration, key responsibilities)\n"
            f"- Education (degree, institution, year)\n"
            f"- Certifications and projects (if any)\n"
            f"- Overall resume length and formatting quality"
        ),
        agent=parser,
        expected_output=(
            "A clearly structured breakdown of the resume with all sections filled out. "
            "Use bullet points and headers for readability."
        ),
    )

    review_task = Task(
        description=(
            f"Using the parsed resume summary from the previous task, evaluate how well "
            f"the candidate fits the following job description.\n\n"
            f"JOB DESCRIPTION:\n{job_description}\n\n"
            f"Score the resume across these 4 dimensions (each out of 25):\n"
            f"1. Skills Match\n"
            f"2. Experience Relevance\n"
            f"3. Education Fit\n"
            f"4. Presentation Quality\n\n"
            f"Add all scores for a total out of 100. Justify every score with specific evidence."
        ),
        agent=reviewer,
        expected_output=(
            "A scored evaluation with a total fit score out of 100, individual dimension scores, "
            "and clear justification for each score based on the resume and job description."
        ),
    )

    coach_task = Task(
        description=(
            "Using the resume analysis and fit scores from the previous tasks, "
            "generate exactly 5 specific, actionable improvement suggestions for the candidate.\n\n"
            "Rules for each suggestion:\n"
            "- Reference a specific part of the resume\n"
            "- Explain WHY it's a problem for this particular job\n"
            "- Give a concrete example of how to rewrite or fix it\n\n"
            "Do NOT give generic advice without a specific example."
        ),
        agent=coach,
        expected_output=(
            "5 numbered, specific coaching tips — each with: what the issue is, "
            "why it matters for this job, and an example fix."
        ),
    )

    return [parse_task, review_task, coach_task]