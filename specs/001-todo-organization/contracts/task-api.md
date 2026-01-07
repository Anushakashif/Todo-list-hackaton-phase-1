# API Contracts: Todo Organization Features

## Task Operations (Extended)

### Add Task with Priority and Tags
- **Operation**: Create a new task with priority and tags
- **Input**: title (string, required), description (string, optional), priority (string, optional, default "medium"), tags (list of strings, optional)
- **Output**: task object with id, title, description, completed status, priority, tags
- **Errors**: Invalid input (empty title, invalid priority)

### Update Task with Priority and Tags
- **Operation**: Modify an existing task including priority and tags
- **Input**: id (int, required), title (string, optional), description (string, optional), priority (string, optional), tags (list of strings, optional)
- **Output**: Updated task object
- **Errors**: Task not found (invalid id)

### Search Tasks
- **Operation**: Find tasks by keyword in title or description
- **Input**: keyword (string, required)
- **Output**: Array of matching task objects
- **Errors**: None

### Filter Tasks
- **Operation**: Filter tasks by criteria (status, priority, or tag)
- **Input**: criteria (dict with status, priority, or tag)
- **Output**: Array of matching task objects
- **Errors**: Invalid criteria

### Sort Tasks
- **Operation**: Sort tasks by specified key
- **Input**: sort_key (string: "priority", "title", or "creation")
- **Output**: Array of task objects in sorted order
- **Errors**: Invalid sort key