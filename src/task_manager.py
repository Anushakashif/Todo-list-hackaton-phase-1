"""
Task manager for the todo application.

This module manages the collection of tasks in memory and provides methods
for adding, listing, updating, toggling, and deleting tasks.
"""

from typing import List, Optional
from datetime import datetime
try:
    from .task import Task
except ImportError:
    from task import Task


class TaskManager:
    """
    Manages the collection of tasks in memory.

    Attributes:
        tasks (List[Task]): In-memory collection of Task instances
        next_id (int): Counter for assigning the next available ID, starts at 1
    """

    def __init__(self):
        """Initialize the TaskManager with an empty task list and ID counter."""
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "", priority: str = "medium", tags: List[str] = None,
                 due_datetime: Optional[datetime] = None, recurrence: Optional[str] = None) -> Task:
        """
        Create a new task with the next available ID.

        Args:
            title (str): The task title
            description (str): The task description (optional)
            priority (str): The task priority (high, medium, low), default is medium
            tags (List[str]): List of tags for the task (optional)
            due_datetime (datetime | None): Optional due date and time for the task (None if not set)
            recurrence (str | None): Recurrence rule for recurring tasks (daily, weekly, monthly, yearly) or None if not recurring

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If the title is empty, priority is invalid, or recurrence is invalid
        """
        # Validate input
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        # Set default empty list for tags if None
        if tags is None:
            tags = []

        # Create the task with the next available ID
        task = Task(
            id=self.next_id,
            title=title.strip(),
            description=description.strip(),
            priority=priority,
            tags=tags,
            due_datetime=due_datetime,
            recurrence=recurrence
        )

        # Add the task to the collection
        self.tasks.append(task)

        # Increment the ID counter for the next task
        self.next_id += 1

        return task
    
    def list_tasks(self) -> List[Task]:
        """
        Return all tasks in the collection.
        
        Returns:
            List[Task]: A list of all Task objects
        """
        return self.tasks.copy()  # Return a copy to prevent external modification
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                   priority: Optional[str] = None, tags: Optional[List[str]] = None,
                   due_datetime: Optional[datetime] = None, recurrence: Optional[str] = None) -> Optional[Task]:
        """
        Modify an existing task's title, description, priority, tags, due_datetime and/or recurrence.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            priority (str, optional): New priority for the task
            tags (List[str], optional): New tags for the task
            due_datetime (datetime, optional): New due date/time for the task
            recurrence (str, optional): New recurrence rule for the task

        Returns:
            Task: The updated Task object, or None if task not found
        """
        # Find the task with the given ID
        task = self._find_task_by_id(task_id)

        if task is None:
            return None

        # Update the task properties if new values are provided
        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        if priority is not None:
            if priority not in ["high", "medium", "low"]:
                raise ValueError(f"Priority must be one of: 'high', 'medium', 'low'. Got: {priority}")
            task.priority = priority
        if tags is not None:
            # Ensure no duplicate tags
            task.tags = list(set(tags))
        if due_datetime is not None:
            task.due_datetime = due_datetime
        if recurrence is not None:
            if recurrence not in ["daily", "weekly", "monthly", "yearly", None]:
                raise ValueError(f"Recurrence must be one of: 'daily', 'weekly', 'monthly', 'yearly'. Got: {recurrence}")
            task.recurrence = recurrence

        return task
    
    def toggle_task(self, task_id: int) -> Optional[Task]:
        """
        Change the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The updated Task object, or None if task not found
        """
        # Find the task with the given ID
        task = self._find_task_by_id(task_id)

        if task is None:
            return None

        # Toggle the completion status
        task.completed = not task.completed

        # If the task is now completed and has recurrence, create a new instance
        if task.completed and task.recurrence:
            self.auto_reschedule_task(task)

        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the collection.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was found and deleted, False otherwise
        """
        # Find the task with the given ID
        task = self._find_task_by_id(task_id)
        
        if task is None:
            return False
        
        # Remove the task from the collection
        self.tasks.remove(task)
        
        return True
    
    def _find_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task: The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def calculate_next_due_date(self, task: Task) -> Optional[datetime]:
        """
        Calculate the next due date based on the task's recurrence rule.

        Args:
            task (Task): The task with recurrence rule

        Returns:
            datetime: The next due date based on the recurrence rule, or None if no recurrence
        """
        if not task.recurrence or not task.due_datetime:
            return None

        import calendar
        from datetime import timedelta

        current_due = task.due_datetime

        if task.recurrence == "daily":
            return current_due + timedelta(days=1)
        elif task.recurrence == "weekly":
            return current_due + timedelta(weeks=1)
        elif task.recurrence == "monthly":
            # Calculate next month, handling month-end edge cases
            year = current_due.year
            month = current_due.month
            day = current_due.day

            # Move to next month
            if month == 12:
                year += 1
                month = 1
            else:
                month += 1

            # Handle month-end edge cases (e.g., Jan 31 -> Feb 28/29)
            max_day = calendar.monthrange(year, month)[1]
            if day > max_day:
                day = max_day

            return current_due.replace(year=year, month=month, day=day)
        elif task.recurrence == "yearly":
            # Calculate next year, handling leap year edge cases
            year = current_due.year + 1
            month = current_due.month
            day = current_due.day

            # Handle leap year edge case (Feb 29 -> Feb 28 in non-leap years)
            max_day = calendar.monthrange(year, month)[1]
            if day > max_day:
                day = max_day

            return current_due.replace(year=year, month=month, day=day)

        return None

    def auto_reschedule_task(self, task: Task) -> Optional[Task]:
        """
        Creates a new instance of a recurring task with updated due date.

        Args:
            task (Task): The recurring task to reschedule

        Returns:
            Task: The new task instance with updated due date, or None if task is not recurring
        """
        if not task.recurrence:
            return None

        # Calculate the next due date based on recurrence rule
        next_due_date = self.calculate_next_due_date(task)
        if not next_due_date:
            return None

        # Create a new task with the same properties but updated due date
        new_task = Task(
            id=self.next_id,
            title=task.title,
            description=task.description,
            completed=False,  # New instance is not completed
            priority=task.priority,
            tags=task.tags.copy(),  # Copy the tags
            due_datetime=next_due_date,
            recurrence=task.recurrence  # Keep the same recurrence rule
        )

        # Add the new task to the collection
        self.tasks.append(new_task)

        # Increment the ID counter for the next task
        self.next_id += 1

        return new_task

    def get_overdue_tasks(self) -> List[Task]:
        """
        Returns tasks that are past their due date and not completed.

        Returns:
            List[Task]: List of overdue tasks
        """
        from datetime import datetime

        now = datetime.now()
        overdue_tasks = []

        for task in self.tasks:
            if (task.due_datetime and
                not task.completed and
                task.due_datetime < now):
                overdue_tasks.append(task)

        return overdue_tasks

    def get_upcoming_tasks(self) -> List[Task]:
        """
        Returns tasks with due dates in the near future (upcoming tasks).

        Returns:
            List[Task]: List of upcoming tasks
        """
        from datetime import datetime, timedelta

        now = datetime.now()
        # Define "near future" as next 7 days
        future_limit = now + timedelta(days=7)
        upcoming_tasks = []

        for task in self.tasks:
            if (task.due_datetime and
                not task.completed and
                now <= task.due_datetime <= future_limit):
                upcoming_tasks.append(task)

        return upcoming_tasks

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Find tasks containing the keyword in title or description (case-insensitive).

        Args:
            keyword (str): The keyword to search for

        Returns:
            List[Task]: List of tasks containing the keyword
        """
        if not keyword:
            return []

        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self.tasks:
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower()):
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, criteria: dict) -> List[Task]:
        """
        Find tasks matching the specified criteria (status, priority, or tag).

        Args:
            criteria (dict): Dictionary with filter criteria
                           Possible keys: 'status', 'priority', 'tag'

        Returns:
            List[Task]: List of tasks matching the criteria
        """
        filtered_tasks = []

        for task in self.tasks:
            match = True

            # Check status if provided
            if 'status' in criteria:
                if criteria['status'] == 'complete':
                    if not task.completed:
                        match = False
                elif criteria['status'] == 'incomplete':
                    if task.completed:
                        match = False
                else:
                    match = False  # Invalid status

            # Check priority if provided
            if match and 'priority' in criteria:
                if task.priority != criteria['priority']:
                    match = False

            # Check tag if provided
            if match and 'tag' in criteria:
                if criteria['tag'] not in task.tags:
                    match = False

            if match:
                filtered_tasks.append(task)

        return filtered_tasks

    def sort_tasks(self, sort_key: str) -> List[Task]:
        """
        Return tasks sorted by the specified key (priority, title, or creation order).

        Args:
            sort_key (str): The sorting criterion ('priority', 'title', or 'creation')

        Returns:
            List[Task]: List of tasks sorted according to the specified key
        """
        if sort_key == 'priority':
            # Define priority order: high -> medium -> low
            priority_order = {'high': 0, 'medium': 1, 'low': 2}
            return sorted(self.tasks, key=lambda task: (priority_order[task.priority], task.title.lower()))
        elif sort_key == 'title':
            # Sort alphabetically by title (case-insensitive)
            return sorted(self.tasks, key=lambda task: task.title.lower())
        elif sort_key == 'creation':
            # Sort by creation order (ID)
            return sorted(self.tasks, key=lambda task: task.id)
        else:
            # Invalid sort key, return unsorted list
            return self.tasks.copy()