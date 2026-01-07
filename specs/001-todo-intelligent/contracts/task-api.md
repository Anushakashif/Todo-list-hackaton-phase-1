# API Contracts: Todo Intelligent Features

## Task Operations (Extended)

### Add Task with Due Date and Recurrence
- **Operation**: Create a new task with due date/time and recurrence rule
- **Input**: title (string, required), description (string, optional), priority (string, optional, default "medium"), tags (list of strings, optional), due_datetime (datetime, optional), recurrence (string, optional: daily/weekly/monthly/yearly)
- **Output**: task object with id, title, description, completed status, priority, tags, due_datetime, recurrence
- **Errors**: Invalid input (empty title, invalid priority, invalid recurrence)

### Update Task with Due Date and Recurrence
- **Operation**: Modify an existing task including due date/time and recurrence rule
- **Input**: id (int, required), title (string, optional), description (string, optional), priority (string, optional), tags (list of strings, optional), due_datetime (datetime, optional), recurrence (string, optional)
- **Output**: Updated task object
- **Errors**: Task not found (invalid id)

### Get Overdue Tasks
- **Operation**: Find tasks that are past their due date and not completed
- **Input**: None
- **Output**: Array of overdue task objects
- **Errors**: None

### Calculate Next Due Date
- **Operation**: Calculate the next due date based on recurrence rule
- **Input**: task (Task object with recurrence rule)
- **Output**: datetime of next occurrence
- **Errors**: Invalid recurrence rule

### Auto-Reschedule Task
- **Operation**: Create a new instance of a recurring task with updated due date
- **Input**: task (Task object that is recurring)
- **Output**: new Task object with updated due date
- **Errors**: Task is not recurring