# Todo Application Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-01-07

## Active Technologies

- Python 3.13+
- Standard library only (no external dependencies)
- In-memory storage
- Command-line interface

## Project Structure

```text
.
├── pyproject.toml
├── README.md
├── src/
│   ├── __init__.py
│   ├── task.py             # Task model definition
│   ├── task_manager.py     # Core business logic and in-memory storage
│   └── main.py             # Console interface and application entry point
├── tests/
│   ├── __init__.py
│   ├── test_task.py        # Tests for Task model
│   └── test_task_manager.py # Tests for TaskManager operations
└── specs/
    └── 001-todo-app/
        ├── spec.md
        ├── plan.md
        ├── research.md
        ├── data-model.md
        ├── quickstart.md
        └── contracts/
            └── task-api.md
```

## Commands

- `python src/main.py` - Run the todo application
- `python -m pytest tests/` - Run unit tests
- `python -m pytest tests/ -v` - Run unit tests with verbose output

## Code Style

- Follow PEP 8 guidelines for Python code
- Use type hints for all function parameters and return values
- Use dataclasses for data models
- Write docstrings for all modules, classes, and functions
- Use meaningful variable and function names
- Keep functions focused on a single responsibility

## Recent Changes

- Todo Application (001-todo-app): Implemented core functionality for adding, viewing, updating, marking complete/incomplete, and deleting tasks with in-memory storage

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->