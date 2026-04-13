# Implementation Plan: MVP Foundation and Market Intelligence Agent

This plan outlines the phases and tasks required to build the foundational CLI and the Market Intelligence Agent.

---

## Phase 1: Project Scaffolding & CLI Setup [checkpoint: 6230040]

**Goal:** Establish the basic project structure and a working CLI entry point.

- [x] **Task:** Initialize Python project using Poetry. [e8322dd]
    - [ ] `poetry init` to create `pyproject.toml`.
    - [ ] Configure `pyproject.toml` with project name, description, and dependencies (Python, Typer, Rich, genai).
    - [ ] Run `poetry install` to create lock file and virtual environment.
- [x] **Task:** Create the basic source code layout. [15ddeba]
    - [ ] Create `src/autocareer/` directory.
    - [ ] Create `src/autocareer/__main__.py` to serve as the main CLI entry point.
- [x] **Task:** Implement the basic CLI app with Typer. [e6f5ed6]
    - [ ] In `__main__.py`, create a Typer application instance.
    - [ ] Add a simple "hello" command to verify the setup.
    - [ ] Add a `scan` command placeholder.
- [x] **Task:** Configure and run initial tests. [5209be9]
    - [ ] Add `pytest` as a development dependency.
    - [ ] Create a `tests/` directory.
    - [ ] Write a simple test for the "hello" command.
    - [ ] Run `poetry run pytest` and ensure it passes.
- [x] **Task:** Conductor - User Manual Verification 'Project Scaffolding & CLI Setup' (Protocol in workflow.md) [6230040]

## Phase 2: Market Intelligence Agent Implementation [checkpoint: 0233dab]

**Goal:** Build the agent responsible for searching for jobs and extracting structured data.

- [x] **Task:** Write failing tests for the Market Intelligence Agent. [c6df48a]
    - [ ] In a new test file `tests/test_market_intelligence.py`, write a test that calls the agent function with mock inputs.
    - [ ] The test should assert that the agent returns a list of exactly 3 valid job objects conforming to a Pydantic model.
- [x] **Task:** Implement the agent logic. [89e2f07]
    - [x] Create a new file `src/autocareer/agents.py`.
    - [x] Define the agent function (e.g., `run_market_intelligence_agent`).
    - [x] The function should take `profession`, `level`, and `mode` as arguments.
    - [x] Implement the prompt engineering logic to create the search query for the Gemini API.
    - [x] Use the `genai` library to call the Gemini API and get search results.
- [x] **Task:** Implement data extraction and validation. [89e2f07]
    - [x] Process the raw output from the LLM.
    - [x] Define a Pydantic model for the `Job` object to enforce the required JSON schema.
    - [x] Parse the LLM output and instantiate a list of `Job` model objects.
    - [x] Handle potential parsing or validation errors.
- [x] **Task:** Ensure all tests for the agent pass. [89e2f07]
    - [x] Run `poetry run pytest` and confirm the agent's tests now pass. Mock the API call to avoid actual network requests in unit tests.
- [x] **Task:** Conductor - User Manual Verification 'Market Intelligence Agent Implementation' (Protocol in workflow.md) [0233dab]

## Phase 3: Integration and Final Output [checkpoint: 4400f82]

**Goal:** Integrate the agent with the CLI `scan` command and present the final output to the user.

- [x] **Task:** Write failing integration test for the `scan` command. [7624c5d]
    - [ ] Write a test that invokes the `scan` command via a CLI runner.
    - [ ] The test should mock the agent function and assert that the command's output contains the expected job titles and company names.
- [x] **Task:** Integrate the agent into the `scan` command. [6c53a4d]
    - [x] In `__main__.py`, update the `scan` command to call `run_market_intelligence_agent`.
    - [x] Pass the CLI arguments (`profession`, `level`, `mode`) to the agent.
- [x] **Task:** Format and display the output using Rich. [6c53a4d]
    - [x] Use `rich.table.Table` or `rich.pretty.Pretty` to display the list of job objects in a clean, readable format in the console.
- [x] **Task:** Ensure the integration test passes. [6c53a4d]
    - [x] Run `poetry run pytest` and confirm the `scan` command's integration test now passes.
- [x] Task: Conductor - User Manual Verification 'Integration and Final Output' (Protocol in workflow.md) [4400f82]

## Phase: Review Fixes
- [x] Task: Apply review suggestions [4b069c9]
