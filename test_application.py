"""
Simple test to verify that the todo application works as expected.
"""

from src.task_manager import TaskManager
from src.task import Task


def test_full_workflow():
    """Test the complete workflow of the todo application."""
    # Create a task manager
    tm = TaskManager()
    
    # Test adding tasks
    print("Testing adding tasks...")
    task1 = tm.add_task("First Task", "Description for first task")
    task2 = tm.add_task("Second Task", "Description for second task")
    
    # Verify tasks were added with correct IDs
    assert task1.id == 1
    assert task2.id == 2
    print(f"OK Added tasks with IDs {task1.id} and {task2.id}")

    # Test listing tasks
    print("Testing listing tasks...")
    tasks = tm.list_tasks()
    assert len(tasks) == 2
    print(f"OK Listed {len(tasks)} tasks")

    # Test updating a task
    print("Testing updating a task...")
    updated_task = tm.update_task(1, "Updated First Task", "Updated description")
    assert updated_task is not None
    assert updated_task.title == "Updated First Task"
    print(f"OK Updated task 1: {updated_task.title}")

    # Test toggling task status
    print("Testing toggling task status...")
    toggled_task = tm.toggle_task(1)
    assert toggled_task is not None
    assert toggled_task.completed is True  # Should now be complete
    print(f"OK Toggled task 1 status to: {'complete' if toggled_task.completed else 'incomplete'}")

    # Toggle again to make sure it works both ways
    toggled_back = tm.toggle_task(1)
    assert toggled_back is not None
    assert toggled_back.completed is False  # Should now be incomplete
    print(f"OK Toggled task 1 status back to: {'complete' if toggled_back.completed else 'incomplete'}")

    # Test deleting a task
    print("Testing deleting a task...")
    delete_result = tm.delete_task(2)
    assert delete_result is True
    print("OK Deleted task 2")

    # Verify task was deleted
    remaining_tasks = tm.list_tasks()
    assert len(remaining_tasks) == 1
    assert remaining_tasks[0].id == 1
    print(f"OK Confirmed {len(remaining_tasks)} task remains")

    print("\nAll tests passed! The todo application works correctly.")


if __name__ == "__main__":
    test_full_workflow()