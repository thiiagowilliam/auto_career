# Technology Stack: AutoCareer.AI

Given the project's focus on data processing, AI agent orchestration, and CLI interaction, a Python-based ecosystem is recommended for its robust libraries and framework support.

## 1. Programming Language

- **Python 3.11+:** Chosen for its extensive support for data science, machine learning, and web scraping libraries. Its clear syntax is ideal for building and maintaining the complex logic of the agentic workflows.

## 2. Core Frameworks & Libraries

- **CLI Framework:**
    - **Rich + Typer:** A modern and powerful combination for creating a user-friendly and visually appealing Command-Line Interface. `Rich` will be used for progress bars, structured tables, and styled text, while `Typer` will handle command parsing and argument validation.

- **AI & Orchestration:**
    - **Google GenAI SDK (`google-genai`):** The modern Python library for interacting with the Gemini API, enabling features like structured outputs and context caching.
    - **Conductor (self-managed):** The core of the project, orchestrating the calls between different AI agents and processing steps.

- **Data Handling & RAG:**
    - **Pandas:** For structured data manipulation, especially for handling the JSON outputs from the scraper and analysis agents.
    - **LangChain / LlamaIndex (or similar):** To implement the Retrieval-Augmented Generation (RAG) strategy, allowing the system to ingest the candidate's personal documents and use them as context.

- **Web Scraping & Rendering:**
    - **Beautiful Soup 4 / Scrapy:** For parsing HTML/XML from job boards if direct API access is not available.
    - **Puppeteer (`pyppeteer`):** For the "Semantic PDF Rendering" phase. It allows for precise control over the final PDF output by rendering from a structured HTML/CSS template.

## 3. Data Storage

- **Local File System:** For storing configuration (`profile.yaml`), generated artifacts (`optimized_resume.md`, PDFs), and temporary strategy files (`strategy.json`). No formal database is required for the initial MVP, simplifying the architecture.

## 4. Development & Tooling

- **Dependency Management:** `Poetry` or `pip` with `requirements.txt` for managing project dependencies.
- **Code Formatting & Linting:** `Black` for code formatting and `Ruff` or `Flake8` for linting to ensure code quality and consistency.
- **Testing:** `pytest` for unit and integration testing of the agent functions and pipeline steps.
