import pytest
from unittest.mock import patch, MagicMock
from autocareer.models import Job
from autocareer.agents import run_market_intelligence_agent

@patch('autocareer.agents.genai.Client')
def test_run_market_intelligence_agent_success(mock_genai_client):
    # Mock the response from the Gemini API
    mock_response_text = """
    [
        {
            "job_id": "123",
            "title": "Software Engineer",
            "company": "Google",
            "tech_stack_required": ["Python", "Django"],
            "soft_skills_required": ["Communication", "Teamwork"],
            "hidden_challenges": "Scaling the system"
        },
        {
            "job_id": "456",
            "title": "Data Scientist",
            "company": "Facebook",
            "tech_stack_required": ["Python", "PyTorch"],
            "soft_skills_required": ["Problem Solving", "Statistics"],
            "hidden_challenges": "Developing new algorithms"
        },
        {
            "job_id": "789",
            "title": "Product Manager",
            "company": "Amazon",
            "tech_stack_required": ["AWS", "Agile"],
            "soft_skills_required": ["Leadership", "Prioritization"],
            "hidden_challenges": "Launching a new product"
        }
    ]
    """
    
    mock_response = MagicMock()
    mock_response.text = mock_response_text
    
    # New SDK path: client.models.generate_content
    mock_genai_client.return_value.models.generate_content.return_value = mock_response

    # Call the agent
    jobs = run_market_intelligence_agent("Software Engineer", "Senior", "Remote")

    # Assert the results
    assert len(jobs) == 3
    assert all(isinstance(job, Job) for job in jobs)
    assert jobs[0].title == "Software Engineer"
