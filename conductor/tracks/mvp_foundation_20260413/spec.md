# Specification: MVP Foundation and Market Intelligence Agent

## 1. Overview

This track covers the initial scaffolding of the AutoCareer.AI CLI application and the implementation of the first core component: the **Market Intelligence Agent (Phase 1)**. The goal is to establish a solid foundation for the project and deliver the first piece of tangible value.

## 2. Key Deliverables

- A functional CLI application built with Python, Typer, and Rich.
- A main entry point (`autocareer`) with a `scan` command.
- Implementation of the "Market Intelligence Agent" that can search for jobs based on user input.
- Structured, validated JSON output of job search results.
- Unit tests for the core components.

## 3. Functional Requirements

### FR1: CLI Scaffolding
- The project structure must be initialized with a `pyproject.toml` (using Poetry) and a `src` directory.
- A main `__main__.py` file should be created to act as the CLI entry point.
- The CLI must be runnable as a Python module (e.g., `python -m src.autocareer`).

### FR2: The `scan` Command
- The CLI must have a `scan` command that accepts the following arguments:
    - `profession`: The job title to search for (e.g., "Software Engineer").
    - `level`: The experience level (e.g., "Senior").
    - `mode`: The work mode (e.g., "Remote").
- The command should orchestrate the execution of the Market Intelligence Agent.

### FR3: Market Intelligence Agent
- The agent must use the Google Search API (via Gemini) to find relevant job listings.
- It must formulate a precise search query based on the inputs from the `scan` command.
- It must process the search results and extract the key information for the top 3 most relevant jobs.
- The agent MUST produce a list of JSON objects, each conforming to the schema defined in the project's Product Requirements.

### FR4: Output & Validation
- The `scan` command should print the final, validated JSON output to the console in a readable format (using `rich`).
- A Pydantic model or similar validation mechanism must be used to ensure the agent's output strictly adheres to the required schema.

## 4. Out of Scope for this Track

- Any phases beyond Phase 1 (Gap Analysis, Resume Optimization, etc.).
- Persistence of results (all operations are in-memory).
- Complex error handling and retry logic.
- User configuration via a `.yaml` file (all input will be via CLI arguments for this track).
