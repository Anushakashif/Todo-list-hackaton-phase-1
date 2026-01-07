# Todo Application

A simple in-memory command-line todo list application built with Python.

## Features

- Add tasks with title and description
- View all tasks with status indicators
- Update task details
- Mark tasks as complete/incomplete
- Delete tasks by ID

## Requirements

- Python 3.13+

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync  # or pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
cd src
python main.py
```

Follow the on-screen menu to interact with your todo list:

1. **Add Task**: Enter a title and optional description for a new task
2. **View Tasks**: See all tasks with their ID, title, description, and completion status ([ ] for incomplete, [x] for complete)
3. **Update Task**: Select a task by ID and modify its title or description
4. **Mark Complete/Incomplete**: Toggle the completion status of a task by ID
5. **Delete Task**: Remove a task by ID
6. **Exit**: Quit the application

## Development

### Running Tests

To run the unit tests:
```bash
python -m pytest tests/
```

### Project Structure

- `src/task.py`: Task data model
- `src/task_manager.py`: Core business logic and in-memory storage
- `src/main.py`: Console interface and application entry point
- `tests/`: Unit tests for all components

## New Features in This Release

### Organization Features
- **Priority Levels**: Assign high, medium, or low priority to tasks (default: medium)
- **Tags**: Add multiple tags to categorize tasks (e.g., work, home, personal)
- **Search**: Find tasks by keyword in title or description
- **Filter**: View tasks by status, priority, or specific tag
- **Sort**: Arrange tasks by priority, title alphabetically, or creation order

### Time-Aware Features
- **Due Dates & Times**: Optionally set due dates (YYYY-MM-DD) and times (HH:MM) for tasks
- **Overdue Detection**: Visual highlighting of tasks past their due date
- **Recurring Tasks**: Mark tasks as recurring (daily, weekly, monthly, yearly)
- **Auto-Reschedule**: When completing a recurring task, automatically create the next instance
- **Smart Display**: Shows relative time indicators (today, tomorrow, in X days)