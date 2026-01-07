# Todo Intelligent Features Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-01-07

## Active Technologies

- Python 3.13+
- Standard library only (no external dependencies)
- In-memory storage
- Command-line interface
- DateTime module for time handling

## Project Structure

```text
.
├── pyproject.toml
├── README.md
├── src/
│   ├── __init__.py
│   ├── task.py             # Task model with due_datetime and recurrence
│   ├── task_manager.py     # Core logic with recurrence/overdue functionality
│   └── main.py             # Console interface with enhanced display
├── tests/
│   ├── __init__.py
│   ├── test_task.py        # Tests for Task model with time features
│   └── test_task_manager.py # Tests for recurrence/overdue methods
└── specs/
    └── 001-todo-intelligent/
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
- For time-related logic, include inline comments explaining the calculations

## Recent Changes

- Todo Intelligent Features (001-todo-intelligent): Extended Task model with due_datetime and recurrence fields, added overdue detection and auto-reschedule functionality to TaskManager, enhanced console UI with due date/time input and smart display features

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->