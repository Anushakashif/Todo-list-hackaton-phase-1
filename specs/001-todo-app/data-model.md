# Data Model: Todo Application

## Task Entity

### Fields
- **id** (int): Unique sequential identifier starting from 1
- **title** (str): Brief description of the task (required)
- **description** (str): Detailed explanation of the task (optional, can be empty)
- **completed** (bool): Status indicator (false = incomplete, true = complete)

### Relationships
- The Task entity is managed by the TaskManager class which maintains a collection of Task instances in memory.

### Validation Rules
- Title must not be empty or None
- ID must be a positive integer
- Each ID must be unique within the application session

### State Transitions
- A Task can transition from incomplete (completed=False) to complete (completed=True) via the toggle operation
- A Task can transition from complete (completed=True) back to incomplete (completed=False) via the toggle operation
- A Task can be removed from the collection via the delete operation

## TaskManager Entity

### Fields
- **tasks** (List[Task]): In-memory collection of Task instances
- **next_id** (int): Counter for assigning the next available ID, starts at 1

### Operations
- **add_task(title: str, description: str)**: Creates a new Task with the next available ID
- **list_tasks()**: Returns all tasks in the collection
- **update_task(id: int, title: str, description: str)**: Modifies an existing Task's title and/or description
- **toggle_task(id: int)**: Changes the completion status of a Task
- **delete_task(id: int)**: Removes a Task from the collection