"""
Main entry point for the todo application.

This module implements the console interface and application entry point.
It provides a menu-driven interface for users to interact with their tasks.
"""

try:
    from .task_manager import TaskManager
    from .task import Task
except ImportError:
    from task_manager import TaskManager
    from task import Task


def display_menu():
    """Display the main menu options to the user."""
    print("\n=== Todo Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Complete/Incomplete")
    print("5. Delete Task")
    print("6. Search Tasks")
    print("7. Filter Tasks")
    print("8. Sort Tasks")
    print("9. Exit")
    print("========================")


def get_user_choice():
    """Get and validate the user's menu choice."""
    while True:
        try:
            choice = input("Enter your choice (1-9): ").strip()
            if choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 9.")
        except KeyboardInterrupt:
            print("\nExiting...")
            return "9"


def add_task_ui(task_manager: TaskManager):
    """Handle the UI for adding a new task."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    description = input("Enter task description (optional): ").strip()

    # Get priority
    print("Enter priority (high/medium/low) [default: medium]: ", end="")
    priority_input = input().strip().lower()
    if not priority_input:
        priority_input = "medium"
    elif priority_input not in ["high", "medium", "low"]:
        print("Invalid priority. Using default 'medium'.")
        priority_input = "medium"

    # Get tags
    tags_input = input("Enter tags (comma-separated, optional): ").strip()
    tags = []
    if tags_input:
        # Split by comma and strip whitespace, then filter out empty strings
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    # Get due date
    due_date_input = input("Enter due date (YYYY-MM-DD, optional): ").strip()
    due_datetime = None
    if due_date_input:
        try:
            from datetime import datetime
            # Parse date part
            due_date = datetime.strptime(due_date_input, "%Y-%m-%d").date()

            # Get due time if date was provided
            due_time_input = input("Enter due time (HH:MM, optional if date provided): ").strip()
            if due_time_input:
                due_time = datetime.strptime(due_time_input, "%H:%M").time()
                due_datetime = datetime.combine(due_date, due_time)
            else:
                due_datetime = datetime.combine(due_date, datetime.min.time())
        except ValueError:
            print("Invalid date/time format. Task will be created without due date.")
            due_datetime = None

    # Get recurrence
    print("Enter recurrence (daily/weekly/monthly/yearly, optional): ", end="")
    recurrence_input = input().strip().lower()
    if recurrence_input and recurrence_input not in ["daily", "weekly", "monthly", "yearly"]:
        print("Invalid recurrence. Task will be created without recurrence.")
        recurrence_input = None

    try:
        task = task_manager.add_task(
            title,
            description,
            priority=priority_input,
            tags=tags,
            due_datetime=due_datetime,
            recurrence=recurrence_input
        )
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks_ui(task_manager: TaskManager):
    """Handle the UI for viewing all tasks."""
    print("\n--- View Tasks ---")
    tasks = task_manager.list_tasks()

    if not tasks:
        print("No tasks found.")
        return

    from datetime import datetime

    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        priority_indicator = f"({task.priority[0].upper()})"  # H for high, M for medium, L for low

        # Prepare due date/time information
        due_info = ""
        if task.due_datetime:
            # Check if task is overdue
            if not task.completed and task.due_datetime < datetime.now():
                due_info = f" [OVERDUE: {task.due_datetime.strftime('%Y-%m-%d %H:%M')}]"
            else:
                # Show relative time for upcoming tasks
                time_diff = task.due_datetime - datetime.now()
                days_diff = time_diff.days

                if days_diff == 0:
                    due_info = f" [Today: {task.due_datetime.strftime('%H:%M')}]"
                elif days_diff == 1:
                    due_info = f" [Tomorrow: {task.due_datetime.strftime('%Y-%m-%d %H:%M')}]"
                elif days_diff > 1 and days_diff <= 7:
                    due_info = f" [In {days_diff} days: {task.due_datetime.strftime('%Y-%m-%d %H:%M')}]"
                else:
                    due_info = f" [Due: {task.due_datetime.strftime('%Y-%m-%d %H:%M')}]"

        # Prepare recurrence indicator
        recurrence_info = f" [↻ {task.recurrence}]" if task.recurrence else ""

        print(f"{status} {priority_indicator} ID: {task.id} | Title: {task.title}{due_info}{recurrence_info}")
        if task.description:
            print(f"      Description: {task.description}")
        if task.tags:
            print(f"      Tags: {', '.join(task.tags)}")
        print()


def update_task_ui(task_manager: TaskManager):
    """Handle the UI for updating a task."""
    print("\n--- Update Task ---")
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid ID format. Please enter a number.")
        return

    # Check if task exists
    existing_task = None
    for task in task_manager.list_tasks():
        if task.id == task_id:
            existing_task = task
            break

    if not existing_task:
        print(f"No task found with ID: {task_id}")
        return

    print(f"Current title: {existing_task.title}")
    new_title = input("Enter new title (press Enter to keep current): ").strip()

    print(f"Current description: {existing_task.description}")
    new_description = input("Enter new description (press Enter to keep current): ").strip()

    print(f"Current priority: {existing_task.priority}")
    new_priority = input("Enter new priority (high/medium/low, press Enter to keep current): ").strip().lower()
    if new_priority and new_priority not in ["high", "medium", "low"]:
        print("Invalid priority. Keeping current priority.")
        new_priority = None

    print(f"Current tags: {', '.join(existing_task.tags) if existing_task.tags else 'None'}")
    new_tags_input = input("Enter new tags (comma-separated, press Enter to keep current): ").strip()
    new_tags = None
    if new_tags_input:
        # Split by comma and strip whitespace, then filter out empty strings
        new_tags = [tag.strip() for tag in new_tags_input.split(",") if tag.strip()]
    elif new_tags_input == "":  # User pressed Enter to clear tags
        new_tags = []  # Empty list to clear tags

    print(f"Current due date/time: {existing_task.due_datetime.strftime('%Y-%m-%d %H:%M') if existing_task.due_datetime else 'None'}")
    new_due_date_input = input("Enter new due date (YYYY-MM-DD, press Enter to keep current): ").strip()
    new_due_datetime = None
    if new_due_date_input:
        try:
            from datetime import datetime
            # Parse date part
            new_due_date = datetime.strptime(new_due_date_input, "%Y-%m-%d").date()

            # Get due time if date was provided
            new_due_time_input = input("Enter new due time (HH:MM, press Enter to keep current): ").strip()
            if new_due_time_input:
                new_due_time = datetime.strptime(new_due_time_input, "%H:%M").time()
                new_due_datetime = datetime.combine(new_due_date, new_due_time)
            else:
                new_due_datetime = datetime.combine(new_due_date, datetime.min.time())
        except ValueError:
            print("Invalid date/time format. Due date will remain unchanged.")
            new_due_datetime = existing_task.due_datetime
    elif new_due_date_input == "":  # User pressed Enter to clear due date
        new_due_datetime = None  # Clear the due date
    else:
        new_due_datetime = existing_task.due_datetime  # Keep existing due date

    print(f"Current recurrence: {existing_task.recurrence if existing_task.recurrence else 'None'}")
    new_recurrence_input = input("Enter new recurrence (daily/weekly/monthly/yearly, press Enter to keep current): ").strip().lower()
    if new_recurrence_input:
        if new_recurrence_input not in ["daily", "weekly", "monthly", "yearly"]:
            print("Invalid recurrence. Keeping current recurrence.")
            new_recurrence_input = existing_task.recurrence
    elif new_recurrence_input == "":  # User pressed Enter to clear recurrence
        new_recurrence_input = None  # Clear the recurrence
    else:
        new_recurrence_input = existing_task.recurrence  # Keep existing recurrence

    # Prepare update parameters
    title_update = new_title if new_title else None
    description_update = new_description if new_description else None
    priority_update = new_priority if new_priority else None
    tags_update = new_tags if new_tags is not None else None
    due_datetime_update = new_due_datetime if new_due_date_input else None
    recurrence_update = new_recurrence_input if new_recurrence_input is not None else None

    # Perform update if there's something to update
    if (title_update or description_update or priority_update or
        tags_update is not None or due_datetime_update is not None or
        recurrence_update is not None):
        updated_task = task_manager.update_task(
            task_id,
            title_update,
            description_update,
            priority_update,
            tags_update,
            due_datetime_update,
            recurrence_update
        )
        if updated_task:
            print(f"Task {task_id} updated successfully!")
        else:
            print(f"Failed to update task {task_id}")
    else:
        print("No changes made.")


def validate_task_id(task_manager: TaskManager, task_id: int) -> bool:
    """
    Validate if a task ID exists in the task manager.

    Args:
        task_manager: The TaskManager instance
        task_id: The ID to validate

    Returns:
        bool: True if the task exists, False otherwise
    """
    for task in task_manager.list_tasks():
        if task.id == task_id:
            return True
    return False


def search_tasks_ui(task_manager: TaskManager):
    """Handle the UI for searching tasks."""
    print("\n--- Search Tasks ---")
    keyword = input("Enter keyword to search: ").strip()

    if not keyword:
        print("Keyword cannot be empty!")
        return

    results = task_manager.search_tasks(keyword)

    if not results:
        print("No tasks found matching your search.")
        return

    print(f"\nFound {len(results)} task(s) matching '{keyword}':")
    for task in results:
        status = "[x]" if task.completed else "[ ]"
        priority_indicator = f"({task.priority[0].upper()})"  # H for high, M for medium, L for low
        print(f"{status} {priority_indicator} ID: {task.id} | Title: {task.title}")
        if task.description:
            print(f"      Description: {task.description}")
        if task.tags:
            print(f"      Tags: {', '.join(task.tags)}")
        print()


def filter_tasks_ui(task_manager: TaskManager):
    """Handle the UI for filtering tasks."""
    print("\n--- Filter Tasks ---")
    print("Filter by:")
    print("1. Status (complete/incomplete)")
    print("2. Priority (high/medium/low)")
    print("3. Tag")

    try:
        filter_choice = input("Enter your choice (1-3): ").strip()

        criteria = {}

        if filter_choice == "1":
            status = input("Enter status (complete/incomplete): ").strip().lower()
            if status in ["complete", "incomplete"]:
                criteria['status'] = status
            else:
                print("Invalid status. Please enter 'complete' or 'incomplete'.")
                return
        elif filter_choice == "2":
            priority = input("Enter priority (high/medium/low): ").strip().lower()
            if priority in ["high", "medium", "low"]:
                criteria['priority'] = priority
            else:
                print("Invalid priority. Please enter 'high', 'medium', or 'low'.")
                return
        elif filter_choice == "3":
            tag = input("Enter tag: ").strip()
            if tag:
                criteria['tag'] = tag
            else:
                print("Tag cannot be empty!")
                return
        else:
            print("Invalid choice.")
            return

        results = task_manager.filter_tasks(criteria)

        if not results:
            print("No tasks found matching your filter criteria.")
            return

        print(f"\nFound {len(results)} task(s) matching your filter:")
        for task in results:
            status = "[x]" if task.completed else "[ ]"
            priority_indicator = f"({task.priority[0].upper()})"  # H for high, M for medium, L for low
            print(f"{status} {priority_indicator} ID: {task.id} | Title: {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
            if task.tags:
                print(f"      Tags: {', '.join(task.tags)}")
            print()

    except KeyboardInterrupt:
        print("\nFilter operation cancelled.")
        return


def sort_tasks_ui(task_manager: TaskManager):
    """Handle the UI for sorting tasks."""
    print("\n--- Sort Tasks ---")
    print("Sort by:")
    print("1. Priority (high → medium → low)")
    print("2. Title (alphabetically)")
    print("3. Creation order")

    try:
        sort_choice = input("Enter your choice (1-3): ").strip()

        if sort_choice == "1":
            sort_key = "priority"
        elif sort_choice == "2":
            sort_key = "title"
        elif sort_choice == "3":
            sort_key = "creation"
        else:
            print("Invalid choice.")
            return

        sorted_tasks = task_manager.sort_tasks(sort_key)

        if not sorted_tasks:
            print("No tasks to display.")
            return

        print(f"\nTasks sorted by {sort_key}:")
        for task in sorted_tasks:
            status = "[x]" if task.completed else "[ ]"
            priority_indicator = f"({task.priority[0].upper()})"  # H for high, M for medium, L for low
            print(f"{status} {priority_indicator} ID: {task.id} | Title: {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
            if task.tags:
                print(f"      Tags: {', '.join(task.tags)}")
            print()

    except KeyboardInterrupt:
        print("\nSort operation cancelled.")
        return


def toggle_task_ui(task_manager: TaskManager):
    """Handle the UI for toggling task completion status."""
    print("\n--- Toggle Task Status ---")
    try:
        task_id = int(input("Enter task ID to toggle: "))
    except ValueError:
        print("Invalid ID format. Please enter a number.")
        return

    # Validate that the task exists before attempting to toggle
    if not validate_task_id(task_manager, task_id):
        print(f"No task found with ID: {task_id}")
        return

    result = task_manager.toggle_task(task_id)
    if result:
        # Find the updated task to display its status
        task = None
        for t in task_manager.list_tasks():
            if t.id == task_id:
                task = t
                break
        if task:
            status = "completed" if task.completed else "incomplete"
            print(f"Task {task_id} marked as {status}.")
    else:
        print(f"Failed to toggle task with ID: {task_id}")


def delete_task_ui(task_manager: TaskManager):
    """Handle the UI for deleting a task."""
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid ID format. Please enter a number.")
        return

    # Validate that the task exists before attempting to delete
    if not validate_task_id(task_manager, task_id):
        print(f"No task found with ID: {task_id}")
        return

    success = task_manager.delete_task(task_id)
    if success:
        print(f"Task {task_id} deleted successfully.")
    else:
        print(f"Failed to delete task with ID: {task_id}")


def run():
    """Run the main application loop."""
    task_manager = TaskManager()

    print("Welcome to the Todo Application!")

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            add_task_ui(task_manager)
        elif choice == "2":
            view_tasks_ui(task_manager)
        elif choice == "3":
            update_task_ui(task_manager)
        elif choice == "4":
            toggle_task_ui(task_manager)
        elif choice == "5":
            delete_task_ui(task_manager)
        elif choice == "6":
            search_tasks_ui(task_manager)
        elif choice == "7":
            filter_tasks_ui(task_manager)
        elif choice == "8":
            sort_tasks_ui(task_manager)
        elif choice == "9":
            print("Thank you for using the Todo Application. Goodbye!")
            break


if __name__ == "__main__":
    run()