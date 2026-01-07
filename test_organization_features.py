"""
Simple test to verify that the todo application works with the new organization features.
"""

from src.task_manager import TaskManager
from src.task import Task


def test_new_features():
    """Test the new organization features of the todo application."""
    # Create a task manager
    tm = TaskManager()
    
    # Test adding tasks with priority and tags
    print("Testing adding tasks with priority and tags...")
    task1 = tm.add_task("First Task", "Description for first task", priority="high", tags=["work", "important"])
    task2 = tm.add_task("Second Task", "Description for second task", priority="low", tags=["personal"])
    task3 = tm.add_task("Third Task", "Description for third task", priority="medium", tags=["work"])
    
    # Verify tasks were added with correct properties
    assert task1.priority == "high"
    assert set(task1.tags) == {"work", "important"}
    assert task2.priority == "low"
    assert set(task2.tags) == {"personal"}
    assert task3.priority == "medium"
    assert set(task3.tags) == {"work"}
    print(f"OK Added tasks with priorities {task1.priority}, {task2.priority}, {task3.priority}")
    print(f"OK Added tasks with tags {task1.tags}, {task2.tags}, {task3.tags}")

    # Test updating a task with new priority and tags
    print("Testing updating a task with new priority and tags...")
    updated_task = tm.update_task(1, priority="low", tags=["updated", "revised"])
    assert updated_task.priority == "low"
    assert set(updated_task.tags) == {"updated", "revised"}
    print(f"OK Updated task 1 priority to: {updated_task.priority}")
    print(f"OK Updated task 1 tags to: {updated_task.tags}")

    # Test searching tasks
    print("Testing searching tasks...")
    search_results = tm.search_tasks("first")
    assert len(search_results) == 1
    assert search_results[0].id == 1
    print(f"OK Found {len(search_results)} task(s) matching 'first'")

    # Test filtering tasks by priority
    print("Testing filtering tasks by priority...")
    high_priority_tasks = tm.filter_tasks({"priority": "high"})
    assert len(high_priority_tasks) == 0  # We changed task 1's priority to low
    low_priority_tasks = tm.filter_tasks({"priority": "low"})
    assert len(low_priority_tasks) == 2  # task 1 (updated) and task 2
    print(f"OK Found {len(low_priority_tasks)} low priority tasks")

    # Test filtering tasks by tag
    print("Testing filtering tasks by tag...")
    work_tasks = tm.filter_tasks({"tag": "work"})
    assert len(work_tasks) == 1  # Only task 3 has "work" tag now
    print(f"OK Found {len(work_tasks)} tasks with 'work' tag")

    # Test sorting tasks by priority
    print("Testing sorting tasks by priority...")
    sorted_by_priority = tm.sort_tasks("priority")
    assert len(sorted_by_priority) == 3
    # High priority tasks first, then medium, then low
    # Since we only have low and medium, low should come after medium
    print(f"OK Sorted {len(sorted_by_priority)} tasks by priority")

    # Test sorting tasks by title
    print("Testing sorting tasks by title...")
    sorted_by_title = tm.sort_tasks("title")
    assert len(sorted_by_title) == 3
    print(f"OK Sorted {len(sorted_by_title)} tasks by title")

    # Test sorting tasks by creation order
    print("Testing sorting tasks by creation order...")
    sorted_by_creation = tm.sort_tasks("creation")
    assert len(sorted_by_creation) == 3
    assert sorted_by_creation[0].id == 1
    assert sorted_by_creation[1].id == 2
    assert sorted_by_creation[2].id == 3
    print(f"OK Sorted {len(sorted_by_creation)} tasks by creation order")

    print("\nAll new feature tests passed! The todo application works correctly with organization features.")


if __name__ == "__main__":
    test_new_features()