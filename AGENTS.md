# Repository Guidelines

## Project Structure & Module Organization
This repository is a FastAPI-based web API with a small, flat layout:
- `main.py` bootstraps the app, middleware, and exception handlers.
- `routers/` holds API routes (e.g., `routers/leech.py`, `routers/health.py`).
- `schemas/` contains Pydantic request/response models.
- `services/` contains service-layer logic (queueing, parsing, idempotency).
- `core/` includes settings, security helpers, and error types.
- `config/` and `config.yaml` provide configuration loading and defaults.

## Build, Test, and Development Commands
- `python -m venv venv && source venv/bin/activate` sets up a local virtualenv.
- `pip install -r requirements.txt` installs runtime dependencies.
- `uvicorn main:app --reload --port 8000` runs the API locally.
- `python -m fastapi --help` can be used to inspect FastAPI CLI options (optional).

## Coding Style & Naming Conventions
- Indentation is 4 spaces (PEP 8 style); keep line length reasonable.
- Use `snake_case` for functions/vars and `PascalCase` for classes.
- Keep route handlers slim; push business logic into `services/`.
- There is no formatter configured; if you add one, align it with existing style.

## Testing Guidelines
No test suite is present in this checkout. If you add tests, prefer:
- `tests/` as the root test folder with `test_*.py` filenames.
- `pytest` conventions for fixtures and assertions.
- Clear API/behavior coverage for `routers/` and `services/`.

## Commit & Pull Request Guidelines
This working tree has no Git history, so commit conventions cannot be inferred.
- Use short, imperative commit subjects (e.g., “Add idempotency cache”).
- PRs should include a concise description, linked issues (if any), and API
  screenshots or curl examples for behavior changes.

## Security & Configuration Tips
- `config.yaml` stores Redis/Mongo defaults; prefer environment variables
  (`REDIS_HOST`, `MONGO_HOST`, etc.) for real credentials.
- Avoid committing real secrets; use local overrides or CI-managed env vars.
