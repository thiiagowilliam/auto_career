from typer.testing import CliRunner
from autocareer.__main__ import app

runner = CliRunner()

def test_hello():
    result = runner.invoke(app, ["hello"])
    assert result.exit_code == 0
    assert "Hello, AutoCareer.AI is running!" in result.stdout
