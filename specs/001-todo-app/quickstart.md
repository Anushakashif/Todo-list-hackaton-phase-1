# Quickstart Guide: Todo Application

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

Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Prompts for a title and description, then creates a new task with the next available ID
2. **View Tasks**: Displays all tasks with their ID, title, description, and completion status ([ ] for incomplete, [x] for complete)
3. **Update Task**: Prompts for a task ID and allows you to modify the title and/or description
4. **Mark Complete/Incomplete**: Prompts for a task ID and toggles its completion status
5. **Delete Task**: Prompts for a task ID and removes the task from the list
6. **Exit**: Exits the application

## Example Workflow

1. Select "Add Task" and enter a title like "Buy groceries" and description "Milk, bread, eggs"
2. Select "View Tasks" to see your task with ID 1 and status [ ]
3. Select "Mark Complete/Incomplete" and enter ID 1 to mark it as complete [x]
4. Select "Update Task" to modify the description if needed
5. Select "Delete Task" when the task is finished and no longer needed

## Testing

To run the unit tests:

```bash
python -m pytest tests/
```