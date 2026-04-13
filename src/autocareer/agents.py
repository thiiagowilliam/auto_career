from google import genai
import json
from autocareer.models import Job

def run_market_intelligence_agent(profession: str, level: str, mode: str) -> list[Job]:
    """
    Runs the market intelligence agent to find job opportunities.

    Args:
        profession: The job title to search for.
        level: The experience level.
        mode: The work mode.

    Returns:
        A list of Job objects.
    """
    prompt = f"""
    Act as a People Analytics Analyst. Find the top 3 most recent job opportunities for a {level} {profession} in {mode} mode.
    Analyze each job description and extract data with the following schema:
    [
        {{
            "job_id": "string",
            "title": "string",
            "company": "string",
            "tech_stack_required": ["string"],
            "soft_skills_required": ["string"],
            "hidden_challenges": "string"
        }}
    ]
    Return only the JSON array.
    """

    client = genai.Client()
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': list[Job],
        }
    )

    # With response_mime_type: application/json, the response.text is already clean JSON
    try:
        jobs_data = json.loads(response.text)
        # Handle cases where response might be wrapped or differently structured if it happens
        if isinstance(jobs_data, dict) and "jobs" in jobs_data:
            jobs_data = jobs_data["jobs"]
        
        jobs = [Job(**job_data) for job_data in jobs_data]
        return jobs
    except (json.JSONDecodeError, TypeError) as e:
        print(f"Error decoding JSON: {e}")
        return []
