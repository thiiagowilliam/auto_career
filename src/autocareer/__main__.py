import typer

app = typer.Typer()

@app.command()
def hello():
    """
    A simple "hello" command to verify the setup.
    """
    print("Hello, AutoCareer.AI is running!")

@app.command()
def scan(
    profession: str = typer.Argument(..., help="The job title to search for"),
    level: str = typer.Argument(..., help="The experience level"),
    mode: str = typer.Argument(..., help="The work mode"),
):
    """
    Scans for jobs and returns a structured output.
    """
    print(f"Scanning for {level} {profession} positions in {mode} mode.")
    # Placeholder for the agent execution
    pass

if __name__ == "__main__":
    app()
