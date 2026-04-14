from typer.testing import CliRunner
from unittest.mock import patch
from autocareer.__main__ import app
from autocareer.models import Job

runner = CliRunner()

def test_hello():
    result = runner.invoke(app, ["hello"])
    assert result.exit_code == 0
    assert "Hello, AutoCareer.AI is running!" in result.stdout

@patch('autocareer.__main__.run_market_intelligence_agent')
def test_scan_integration(mock_run_agent):
    # Mock return value
    mock_run_agent.return_value = [
        Job(
            job_id="1",
            title="Senior Python Developer",
            company="Tech Corp",
            tech_stack_required=["Python", "FastAPI"],
            soft_skills_required=["Agile"],
            hidden_challenges="Scale"
        )
    ]
    
    result = runner.invoke(app, ["scan", "Python Developer", "Senior", "Remote"])
    
    assert result.exit_code == 0
    assert "Scanning for Senior Python Developer positions in Remote mode." in result.stdout
    assert "Senior Python Developer" in result.stdout
    assert "Tech Corp" in result.stdout
    
    # Verify the agent was called with correct arguments
    mock_run_agent.assert_called_once_with("Python Developer", "Senior", "Remote")
