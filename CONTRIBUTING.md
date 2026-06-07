# Contributing to LexRAG

We welcome contributions to the LexRAG Agentic AI platform. To ensure high quality and stability, please follow these guidelines.

## Branching Strategy
- `main`: Production-ready code.
- `feat/*`: For new features (e.g., `feat/add-claude-3-support`).
- `fix/*`: For bug fixes.
- `prompt/*`: For prompt engineering and tuning.

## Prompt Engineering Guidelines
**Do NOT hardcode prompts inside Python application logic.**
All prompts must be stored in `backend/prompts/`. 

When you update a prompt:
1. Modify the `.txt` or `.json` template in `backend/prompts/`.
2. Run the evaluation suite: `make eval`.
3. Include the before/after evaluation scorecard in your Pull Request description.

## Pull Request Checklist
- [ ] Code passes all linting (`make lint`).
- [ ] Code passes all unit tests (`make test`).
- [ ] Prompt changes pass the evaluation suite (`make eval`).
- [ ] Tracing is active and debugged via LangSmith.
