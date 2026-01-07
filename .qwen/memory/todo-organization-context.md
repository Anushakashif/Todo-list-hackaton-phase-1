# Todo Organization Features Development Guidelines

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
│   ├── task.py             # Task model definition with priority and tags
│   ├── task_manager.py     # Core business logic with search/filter/sort
│   └── main.py             # Console interface and application entry point
├── tests/
│   ├── __init__.py
│   ├── test_task.py        # Tests for Task model with priority and tags
│   └── test_task_manager.py # Tests for TaskManager operations with search/filter/sort
└── specs/
    └── 001-todo-organization/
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
- Maintain backward compatibility with existing features

## Recent Changes

- Todo Organization Features (001-todo-organization): Extended Task model with priority and tags, added search, filter, and sort functionality to TaskManager, enhanced console UI with new menu options

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->