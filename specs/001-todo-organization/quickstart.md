# Quickstart Guide: Todo Organization Features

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

1. **Add Task**: Prompts for a title, description, priority (high/medium/low, default medium), and tags
2. **View Tasks**: Displays all tasks with their ID, title, description, priority, tags, and completion status ([ ] for incomplete, [x] for complete)
3. **Update Task**: Prompts for a task ID and allows you to modify the title, description, priority, and/or tags
4. **Mark Complete/Incomplete**: Prompts for a task ID and toggles its completion status
5. **Delete Task**: Prompts for a task ID and removes the task from the list
6. **Search Tasks**: Prompts for a keyword and displays matching tasks
7. **Filter Tasks**: Prompts for a filter criterion (status, priority, or tag) and displays matching tasks
8. **Sort Tasks**: Prompts for a sorting criterion (priority, title, or creation order) and displays sorted tasks
9. **Exit**: Exits the application

## Example Workflow

1. Select "Add Task" and enter a title like "Buy groceries", description "Milk, bread, eggs", priority "high", and tags like "shopping,home"
2. Select "View Tasks" to see your task with ID 1, priority, tags, and status [ ]
3. Select "Search Tasks" and enter "groceries" to find the task
4. Select "Filter Tasks" and choose "priority" then "high" to see all high priority tasks
5. Select "Sort Tasks" and choose "priority" to sort all tasks by priority level
6. Select "Mark Complete/Incomplete" and enter ID 1 to mark it as complete [x]
7. Select "Delete Task" when the task is finished and no longer needed

## Testing

To run the unit tests:

```bash
python -m pytest tests/
```