# Data Model: Todo Organization Features

## Task Entity (Extended)

### Fields
- **id** (int): Unique sequential identifier starting from 1
- **title** (str): Brief description of the task (required)
- **description** (str): Detailed explanation of the task (optional, can be empty)
- **completed** (bool): Status indicator (false = incomplete, true = complete)
- **priority** (str): Priority level (high, medium, low) with default of medium
- **tags** (List[str]): List of tags/categories for the task (optional, can be empty)

### Relationships
- The Task entity is managed by the TaskManager class which maintains a collection of Task instances in memory.

### Validation Rules
- Title must not be empty or None
- ID must be a positive integer
- Each ID must be unique within the application session
- Priority must be one of: "high", "medium", "low" (default: "medium")
- Tags must be a list of strings (can be empty)
- No duplicate tags per task

### State Transitions
- A Task can transition from incomplete (completed=False) to complete (completed=True) via the toggle operation
- A Task can transition from complete (completed=True) back to incomplete (completed=False) via the toggle operation
- A Task can be removed from the collection via the delete operation
- A Task's priority can be updated via the update operation
- A Task's tags can be updated via the update operation

## TaskManager Entity (Enhanced)

### Fields
- **tasks** (List[Task]): In-memory collection of Task instances
- **next_id** (int): Counter for assigning the next available ID, starts at 1

### Operations
- **add_task(title: str, description: str, priority: str = "medium", tags: List[str] = [])**: Creates a new Task with the next available ID
- **list_tasks()**: Returns all tasks in the collection
- **update_task(id: int, title: str, description: str, priority: str, tags: List[str])**: Modifies an existing Task's properties
- **toggle_task(id: int)**: Changes the completion status of a Task
- **delete_task(id: int)**: Removes a Task from the collection
- **search_tasks(keyword: str)**: Returns tasks containing the keyword in title or description
- **filter_tasks(criteria: dict)**: Returns tasks matching the specified criteria (status, priority, or tag)
- **sort_tasks(sort_key: str)**: Returns tasks sorted by the specified key (priority, title, or creation order)