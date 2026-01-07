# Quickstart Guide: Todo Intelligent Features

## Setup

1. Ensure you have Python 3.13+ installed
2. Clone or download the repository
3. Navigate to the project directory
4. Install dependencies (if any) using UV:
   ```bash
   uv sync
   ```
   Or if using pip:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To start the todo application:

```bash
cd src
python main.py
```

## Using the Application

Once the application starts, you'll see an enhanced menu with the following options:

1. **Add Task**: Prompts for title, description, priority (high/medium/low, default medium), tags, due date (YYYY-MM-DD), due time (HH:MM), and recurrence (daily/weekly/monthly/yearly)
2. **View Tasks**: Displays all tasks with their ID, title, description, priority, tags, due date/time, overdue status, and recurrence indicators
3. **Update Task**: Prompts for a task ID and allows you to modify all properties including due date/time and recurrence
4. **Mark Complete/Incomplete**: Prompts for a task ID and toggles its completion status (for recurring tasks, this creates a new instance with the next due date)
5. **Delete Task**: Prompts for a task ID and removes the task from the list
6. **Search Tasks**: Prompts for a keyword and displays matching tasks
7. **Filter Tasks**: Prompts for a filter criterion (status, priority, tag, due status) and displays matching tasks
8. **Sort Tasks**: Prompts for a sorting criterion (priority, title, or creation order) and displays sorted tasks
9. **Exit**: Exits the application

## Example Workflow

1. Select "Add Task" and enter a title like "Weekly team meeting", description "Team sync and updates", priority "high", tags like "work,meeting", due date "2026-01-14", due time "10:00", and recurrence "weekly"
2. Select "View Tasks" to see your task with ID 1, priority, tags, due date/time, and recurrence marker [↻ weekly]
3. When the due date arrives, notice the task shows as [OVERDUE] if past due or with relative time if upcoming
4. Select "Mark Complete/Incomplete" and enter ID 1 to mark it as complete - this will automatically create a new instance with the next due date (January 21, 2026)
5. Select "Filter Tasks" and choose "due status" then "overdue" to see all overdue tasks
6. Select "Sort Tasks" and choose "due date" to sort all tasks by their due dates
7. Select "Delete Task" when the task is no longer needed

## Testing

To run the unit tests:

```bash
python -m pytest tests/
```