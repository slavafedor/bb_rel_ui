# Development Tools, Rules, and Standards

## Tooling

- Python 3.10+ with a local virtual environment
- `pip` for dependency management
- Optional: `ruff` for linting, `black` for formatting
- Local `bb_api` package installed in editable mode for development

## Coding standards

- Follow PEP 8 naming and spacing conventions
- Keep UI and backend adapters in separate modules
- Prefer explicit state models for UI screens
- Log user actions and backend errors with clear messages

## Project conventions

- UI code lives in `src/`
- Docs live in `docs/`
- Add new screens with a small, focused module per screen
- Keep external dependencies minimal and documented in `requirements.txt`
- Use `-e ../bb_api/python` in `requirements.txt` to pull the local API package

## Branching and commits

- Small, focused commits with descriptive messages
- Prefer feature branches when multiple changes are involved
