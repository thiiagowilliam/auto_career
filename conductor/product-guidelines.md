# Product Guidelines: AutoCareer.AI

## 1. Core Principles

- **Precision:** Every output, from analysis to generated text, must be accurate, data-driven, and tailored.
- **Efficiency:** The user experience should be streamlined and fast. The system should feel like an extension of the user's own capabilities, not a cumbersome process.
- **Empowerment:** The tool should empower users by giving them a significant competitive advantage in the job market. It should provide insights and automation that they cannot achieve on their own.
- **Trust:** As an AI-driven system handling personal career data, trust is paramount. All operations must be transparent, and the system's reasoning should be explainable.

## 2. Prose & Communication Style

- **Tone:** Professional, confident, and slightly formal. The voice of an expert consultant.
- **Clarity:** Use clear, concise language. Avoid jargon where possible, but when technical terms are necessary (e.g., "RAG", "ATS"), they should be used correctly.
- **Action-Oriented:** Communications, especially in generated outreach materials, should be direct and focused on impact and results. Use strong action verbs.
- **Example:**
    - *Instead of:* "This is a resume that was generated for you."
    - *Use:* "This optimized resume is designed to highlight your impact and navigate modern ATS."

## 3. Branding & Visual Identity

- **Name:** AutoCareer.AI
- **Logo (Placeholder):** A clean, modern wordmark.
- **Color Palette (Suggestion):**
    - **Primary:** Dark Blue (#0A2E5D) - Evokes professionalism, trust.
    - **Secondary:** Teal (#008080) - Represents intelligence, technology.
    - **Accent:** Gold (#FFD700) - Signifies value, premium quality.
    - **Neutrals:** Light Gray (#F5F5F5), White (#FFFFFF).
- **Typography:** A clean, sans-serif font like 'Inter' or 'Roboto' for all UI and generated documents to ensure readability and a modern feel.

## 4. UX/UI Principles (for CLI)

- **Clarity and Guidance:** The CLI should provide clear, actionable feedback at every step. Use progress bars (`tqdm`, `rich`) to show the status of long-running operations.
- **Feedback Loop:**
    - **Success:** Use checkmarks (✓) and concise success messages.
    - **In Progress:** Use spinners or rotating icons (↻).
    - **Error:** Use clear error messages (✗) that explain what went wrong and how to fix it, if possible.
- **Minimalism:** Keep the interface clean. Only show the information that is necessary for the user at that moment. Detailed logs should be available via a `--verbose` flag.
- **Consistency:** Commands, flags, and outputs should follow a consistent and predictable pattern. For example, all commands that generate a file should have an optional `--output` flag.
