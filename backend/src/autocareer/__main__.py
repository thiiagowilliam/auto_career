import typer
from rich.console import Console
from rich.table import Table
from rich import print as rprint
from autocareer.agents import run_market_intelligence_agent

app = typer.Typer()
console = Console()

@app.command()
def hello():
    """
    A simple "hello" command to verify the setup.
    """
    rprint("[bold green]Hello, AutoCareer.AI is running![/bold green]")

@app.command()
def scan(
    profession: str = typer.Argument(..., help="The job title to search for"),
    level: str = typer.Argument(..., help="The experience level"),
    mode: str = typer.Argument(..., help="The work mode"),
):
    """
    Scans for jobs and returns a structured output.
    """
    rprint(f"[bold blue]Scanning for {level} {profession} positions in {mode} mode...[/bold blue]")
    
    with console.status("[bold green]Agent is searching for vacancies...[/bold green]"):
        jobs = run_market_intelligence_agent(profession, level, mode)
    
    if not jobs:
        rprint("[bold red]No jobs found or an error occurred.[/bold red]")
        return

    table = Table(title=f"Search Results: {level} {profession} ({mode})")
    
    table.add_column("Company", style="cyan", no_wrap=True)
    table.add_column("Title", style="magenta")
    table.add_column("Tech Stack", style="green")
    table.add_column("Hidden Challenges", style="yellow")
    
    for job in jobs:
        table.add_row(
            job.company,
            job.title,
            ", ".join(job.tech_stack_required),
            job.hidden_challenges
        )
    
    console.print(table)

if __name__ == "__main__":
    app()
