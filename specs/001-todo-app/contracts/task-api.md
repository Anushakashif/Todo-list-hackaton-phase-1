# API Contracts: Todo Application

## Task Operations

### Add Task
- **Operation**: Create a new task
- **Input**: title (string, required), description (string, optional)
- **Output**: task object with id, title, description, completed status
- **Errors**: Invalid input (empty title)

### List Tasks
- **Operation**: Retrieve all tasks
- **Input**: None
- **Output**: Array of task objects
- **Errors**: None

### Update Task
- **Operation**: Modify an existing task
- **Input**: id (int, required), title (string, optional), description (string, optional)
- **Output**: Updated task object
- **Errors**: Task not found (invalid id)

### Toggle Task Status
- **Operation**: Change completion status of a task
- **Input**: id (int, required)
- **Output**: Updated task object
- **Errors**: Task not found (invalid id)

### Delete Task
- **Operation**: Remove a task
- **Input**: id (int, required)
- **Output**: Success confirmation
- **Errors**: Task not found (invalid id)