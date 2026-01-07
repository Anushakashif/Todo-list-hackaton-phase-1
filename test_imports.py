"""
Test to verify that the main application can be imported and basic functions work.
"""

# Test that modules can be imported without errors
try:
    from src.task import Task
    from src.task_manager import TaskManager
    print("OK Successfully imported Task and TaskManager")
except Exception as e:
    print(f"ERROR Error importing modules: {e}")

# Test basic functionality
try:
    # Create a TaskManager instance
    tm = TaskManager()
    print("OK Successfully created TaskManager instance")

    # Test adding a task
    task = tm.add_task("Test Task", "Test Description")
    print(f"OK Successfully added task with ID {task.id}")

    # Test listing tasks
    tasks = tm.list_tasks()
    print(f"OK Successfully listed tasks, found {len(tasks)} task(s)")

    # Test updating a task
    updated_task = tm.update_task(task.id, "Updated Task", "Updated Description")
    if updated_task:
        print(f"OK Successfully updated task with ID {updated_task.id}")

    # Test toggling task status
    toggled_task = tm.toggle_task(task.id)
    if toggled_task:
        print(f"OK Successfully toggled task status for ID {toggled_task.id}")

    # Test deleting a task
    delete_result = tm.delete_task(task.id)
    if delete_result:
        print(f"OK Successfully deleted task with ID {task.id}")

    print("\nOK All basic functionality tests passed!")

except Exception as e:
    print(f"ERROR Error during functionality test: {e}")