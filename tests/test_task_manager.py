"""
Unit tests for the TaskManager class.

These tests verify that the TaskManager operations work correctly.
"""

import pytest
from src.task_manager import TaskManager
from src.task import Task


def test_add_task_basic_functionality():
    """Test that TaskManager can add a task with basic functionality."""
    tm = TaskManager()
    
    task = tm.add_task("Test Task")
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.completed is False
    assert len(tm.list_tasks()) == 1


def test_add_task_with_description():
    """Test that TaskManager can add a task with a description."""
    tm = TaskManager()
    
    task = tm.add_task("Test Task", "Test Description")
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is False
    assert len(tm.list_tasks()) == 1


def test_add_multiple_tasks_sequential_ids():
    """Test that TaskManager assigns sequential IDs to tasks."""
    tm = TaskManager()
    
    task1 = tm.add_task("First Task")
    task2 = tm.add_task("Second Task")
    task3 = tm.add_task("Third Task")
    
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3
    assert len(tm.list_tasks()) == 3


def test_add_task_empty_title_validation():
    """Test that TaskManager validates empty task titles."""
    tm = TaskManager()
    
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        tm.add_task("")
    
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        tm.add_task("   ")


def test_add_task_preserves_order():
    """Test that tasks are stored in the order they were added."""
    tm = TaskManager()

    task1 = tm.add_task("First Task")
    task2 = tm.add_task("Second Task")
    task3 = tm.add_task("Third Task")

    tasks = tm.list_tasks()

    assert tasks[0].id == 1
    assert tasks[1].id == 2
    assert tasks[2].id == 3


def test_list_tasks_output_format():
    """Test that TaskManager.list_tasks() returns all tasks in the correct format."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("First Task", "Description 1")
    tm.add_task("Second Task", "Description 2", completed=True)

    tasks = tm.list_tasks()

    assert len(tasks) == 2

    # Check first task
    assert tasks[0].id == 1
    assert tasks[0].title == "First Task"
    assert tasks[0].description == "Description 1"
    assert tasks[0].completed is False

    # Check second task
    assert tasks[1].id == 2
    assert tasks[1].title == "Second Task"
    assert tasks[1].description == "Description 2"
    assert tasks[1].completed is True


def test_list_tasks_empty_case():
    """Test that TaskManager.list_tasks() handles the empty case correctly."""
    tm = TaskManager()

    tasks = tm.list_tasks()

    assert len(tasks) == 0
    assert tasks == []


def test_list_tasks_returns_copy():
    """Test that TaskManager.list_tasks() returns a copy of the internal list."""
    tm = TaskManager()

    # Add a task
    tm.add_task("Test Task")

    # Get the list of tasks
    tasks = tm.list_tasks()

    # Modify the returned list shouldn't affect the internal list
    original_len = len(tm.list_tasks())
    tasks.append("dummy_item")

    # Internal list should remain unchanged
    assert len(tm.list_tasks()) == original_len


def test_toggle_task_functionality():
    """Test that TaskManager.toggle_task() correctly toggles task status."""
    tm = TaskManager()

    # Add a task
    task = tm.add_task("Test Task")

    # Initially, the task should be incomplete
    assert task.completed is False

    # Toggle the task status
    toggled_task = tm.toggle_task(task.id)

    # The task should now be complete
    assert toggled_task is not None
    assert toggled_task.completed is True
    assert toggled_task.id == task.id


def test_toggle_task_twice_returns_original_state():
    """Test that toggling a task twice returns it to its original state."""
    tm = TaskManager()

    # Add a task
    task = tm.add_task("Test Task")

    # Initially, the task should be incomplete
    assert task.completed is False

    # Toggle the task status twice
    tm.toggle_task(task.id)
    toggled_task = tm.toggle_task(task.id)

    # The task should now be incomplete again
    assert toggled_task is not None
    assert toggled_task.completed is False
    assert toggled_task.id == task.id


def test_toggle_task_nonexistent_id():
    """Test that TaskManager.toggle_task() handles nonexistent task IDs."""
    tm = TaskManager()

    # Try to toggle a task with an ID that doesn't exist
    result = tm.toggle_task(999)

    # Should return None
    assert result is None


def test_toggle_task_confirmation():
    """Test that toggling a task returns the updated task object."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Test Task", completed=False)

    # Toggle the task
    updated_task = tm.toggle_task(original_task.id)

    # Verify the returned task has the updated status
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == original_task.title
    assert updated_task.description == original_task.description
    assert updated_task.completed != original_task.completed


def test_update_task_functionality():
    """Test that TaskManager.update_task() correctly updates task details."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description")

    # Update the task
    updated_task = tm.update_task(original_task.id, "New Title", "New Description")

    # Verify the task was updated
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.completed == original_task.completed  # Status should remain unchanged


def test_update_task_partial_updates():
    """Test that TaskManager.update_task() allows partial updates (title only or description only)."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description")

    # Update only the title
    updated_task = tm.update_task(original_task.id, title="New Title")

    # Verify only the title was updated
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged
    assert updated_task.completed == original_task.completed  # Status should remain unchanged

    # Update only the description
    updated_task2 = tm.update_task(original_task.id, description="New Description")

    # Verify only the description was updated
    assert updated_task2 is not None
    assert updated_task2.id == original_task.id
    assert updated_task2.title == "New Title"  # Should remain unchanged from previous update
    assert updated_task2.description == "New Description"
    assert updated_task2.completed == original_task.completed  # Status should remain unchanged


def test_update_task_nonexistent_id():
    """Test that TaskManager.update_task() handles nonexistent task IDs."""
    tm = TaskManager()

    # Try to update a task with an ID that doesn't exist
    result = tm.update_task(999, "New Title", "New Description")

    # Should return None
    assert result is None


def test_update_task_empty_values():
    """Test that TaskManager.update_task() handles empty values correctly."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description")

    # Update with empty strings (which should be treated as updates)
    updated_task = tm.update_task(original_task.id, "", "")

    # Verify the task was updated with empty strings
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == ""
    assert updated_task.description == ""


def test_delete_task_functionality():
    """Test that TaskManager.delete_task() correctly removes a task."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Test Title", "Test Description")

    # Verify the task exists
    tasks = tm.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == original_task.id

    # Delete the task
    result = tm.delete_task(original_task.id)

    # Verify the task was deleted
    assert result is True
    tasks = tm.list_tasks()
    assert len(tasks) == 0


def test_delete_task_nonexistent_id():
    """Test that TaskManager.delete_task() handles nonexistent task IDs."""
    tm = TaskManager()

    # Try to delete a task with an ID that doesn't exist
    result = tm.delete_task(999)

    # Should return False
    assert result is False


def test_delete_task_id_reuse_prevention():
    """Test that deleted task IDs are not reused."""
    tm = TaskManager()

    # Add a few tasks
    task1 = tm.add_task("First Task")
    task2 = tm.add_task("Second Task")
    task3 = tm.add_task("Third Task")

    # Verify initial state
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3
    assert len(tm.list_tasks()) == 3

    # Delete the second task
    result = tm.delete_task(2)
    assert result is True

    # Verify the task is gone
    tasks = tm.list_tasks()
    assert len(tasks) == 2
    assert not any(task.id == 2 for task in tasks)

    # Add a new task - it should get ID 4, not reuse ID 2
    new_task = tm.add_task("New Task")
    assert new_task.id == 4

    # Verify the state
    tasks = tm.list_tasks()
    task_ids = [task.id for task in tasks]
    assert 1 in task_ids
    assert 2 not in task_ids  # ID 2 should not be reused
    assert 3 in task_ids
    assert 4 in task_ids
    assert len(tasks) == 3


def test_add_task_with_priority():
    """Test that TaskManager can add a task with a specific priority."""
    tm = TaskManager()

    task = tm.add_task("Test Task", "Test Description", priority="high")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.priority == "high"
    assert task.completed is False
    assert task.tags == []
    assert len(tm.list_tasks()) == 1


def test_add_task_with_default_priority():
    """Test that TaskManager adds a task with default medium priority when not specified."""
    tm = TaskManager()

    task = tm.add_task("Test Task", "Test Description")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.priority == "medium"  # Default priority
    assert task.completed is False
    assert task.tags == []
    assert len(tm.list_tasks()) == 1


def test_add_task_with_tags():
    """Test that TaskManager can add a task with tags."""
    tm = TaskManager()

    tags = ["work", "important"]
    task = tm.add_task("Test Task", "Test Description", priority="low", tags=tags)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.priority == "low"
    assert task.completed is False
    assert set(task.tags) == set(tags)  # Using set to ignore order
    assert len(tm.list_tasks()) == 1


def test_add_task_with_duplicate_tags():
    """Test that TaskManager removes duplicate tags when adding a task."""
    tm = TaskManager()

    tags = ["work", "work", "important", "work"]
    task = tm.add_task("Test Task", "Test Description", tags=tags)

    # Should only have unique tags
    assert len(task.tags) == 2
    assert set(task.tags) == {"work", "important"}


def test_update_task_with_priority():
    """Test that TaskManager.update_task() correctly updates task priority."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description", priority="low")

    # Update the task with a new priority
    updated_task = tm.update_task(original_task.id, priority="high")

    # Verify the task was updated with the new priority
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == original_task.title
    assert updated_task.description == original_task.description
    assert updated_task.priority == "high"  # Updated priority
    assert updated_task.completed == original_task.completed


def test_update_task_with_tags():
    """Test that TaskManager.update_task() correctly updates task tags."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description", tags=["work"])

    # Update the task with new tags
    new_tags = ["personal", "important"]
    updated_task = tm.update_task(original_task.id, tags=new_tags)

    # Verify the task was updated with the new tags
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == original_task.title
    assert updated_task.description == original_task.description
    assert updated_task.priority == original_task.priority
    assert updated_task.completed == original_task.completed
    assert set(updated_task.tags) == set(new_tags)  # Using set to ignore order


def test_update_task_with_duplicate_tags():
    """Test that TaskManager.update_task() removes duplicate tags."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description", tags=["work"])

    # Update the task with duplicate tags
    new_tags = ["personal", "personal", "important", "personal"]
    updated_task = tm.update_task(original_task.id, tags=new_tags)

    # Verify the task was updated with unique tags only
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == original_task.title
    assert updated_task.description == original_task.description
    assert updated_task.priority == original_task.priority
    assert updated_task.completed == original_task.completed
    assert len(updated_task.tags) == 2  # Only unique tags
    assert set(updated_task.tags) == {"personal", "important"}


def test_update_task_priority_validation():
    """Test that TaskManager.update_task() validates priority values."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description", priority="medium")

    # Try to update with an invalid priority
    with pytest.raises(ValueError, match="Priority must be one of: 'high', 'medium', 'low'"):
        tm.update_task(original_task.id, priority="invalid_priority")


def test_add_task_with_due_datetime():
    """Test that TaskManager can add a task with a specific due date/time."""
    from datetime import datetime
    tm = TaskManager()

    due_time = datetime(2026, 12, 25, 10, 30)  # Christmas morning at 10:30
    task = tm.add_task("Test Task", "Test Description", priority="high", due_datetime=due_time)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.priority == "high"
    assert task.due_datetime == due_time
    assert task.completed is False
    assert task.tags == []
    assert task.recurrence is None
    assert len(tm.list_tasks()) == 1


def test_add_task_with_recurrence():
    """Test that TaskManager can add a task with a recurrence rule."""
    tm = TaskManager()

    task = tm.add_task("Test Task", "Test Description", priority="high", recurrence="weekly")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.priority == "high"
    assert task.recurrence == "weekly"
    assert task.completed is False
    assert task.tags == []
    assert task.due_datetime is None
    assert len(tm.list_tasks()) == 1


def test_add_task_with_all_new_fields():
    """Test that TaskManager can add a task with all new fields (due_datetime and recurrence)."""
    from datetime import datetime
    tm = TaskManager()

    due_time = datetime(2026, 12, 25, 10, 30)
    tags = ["work", "important"]
    task = tm.add_task(
        "Test Task",
        "Test Description",
        priority="high",
        tags=tags,
        due_datetime=due_time,
        recurrence="daily"
    )

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.priority == "high"
    assert task.due_datetime == due_time
    assert task.recurrence == "daily"
    assert task.completed is False
    assert set(task.tags) == set(tags)
    assert len(tm.list_tasks()) == 1


def test_update_task_with_due_datetime():
    """Test that TaskManager.update_task() correctly updates task due date/time."""
    from datetime import datetime
    tm = TaskManager()

    # Add a task without due date/time
    original_task = tm.add_task("Original Title", "Original Description", priority="low")

    # Update the task with a new due date/time
    new_due_time = datetime(2026, 12, 25, 10, 30)
    updated_task = tm.update_task(original_task.id, due_datetime=new_due_time)

    # Verify the task was updated with the new due date/time
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == original_task.title
    assert updated_task.description == original_task.description
    assert updated_task.priority == original_task.priority
    assert updated_task.due_datetime == new_due_time
    assert updated_task.completed == original_task.completed


def test_update_task_with_recurrence():
    """Test that TaskManager.update_task() correctly updates task recurrence."""
    tm = TaskManager()

    # Add a task without recurrence
    original_task = tm.add_task("Original Title", "Original Description", priority="low")

    # Update the task with a new recurrence
    updated_task = tm.update_task(original_task.id, recurrence="monthly")

    # Verify the task was updated with the new recurrence
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == original_task.title
    assert updated_task.description == original_task.description
    assert updated_task.priority == original_task.priority
    assert updated_task.recurrence == "monthly"
    assert updated_task.completed == original_task.completed


def test_update_task_with_invalid_recurrence():
    """Test that TaskManager.update_task() validates recurrence values."""
    tm = TaskManager()

    # Add a task
    original_task = tm.add_task("Original Title", "Original Description", priority="medium")

    # Try to update with an invalid recurrence
    with pytest.raises(ValueError, match="Recurrence must be one of: 'daily', 'weekly', 'monthly', 'yearly'"):
        tm.update_task(original_task.id, recurrence="invalid_recurrence")


def test_calculate_next_due_date_daily():
    """Test that TaskManager calculates the next due date for daily recurrence."""
    from datetime import datetime
    tm = TaskManager()

    # Create a task with daily recurrence
    due_time = datetime(2026, 1, 10, 10, 30)  # Jan 10, 2026 at 10:30
    task = tm.add_task("Daily Task", "Description", due_datetime=due_time, recurrence="daily")

    next_due = tm.calculate_next_due_date(task)
    expected_next = datetime(2026, 1, 11, 10, 30)  # Next day

    assert next_due == expected_next


def test_calculate_next_due_date_weekly():
    """Test that TaskManager calculates the next due date for weekly recurrence."""
    from datetime import datetime
    tm = TaskManager()

    # Create a task with weekly recurrence
    due_time = datetime(2026, 1, 10, 10, 30)  # Jan 10, 2026 (Saturday) at 10:30
    task = tm.add_task("Weekly Task", "Description", due_datetime=due_time, recurrence="weekly")

    next_due = tm.calculate_next_due_date(task)
    expected_next = datetime(2026, 1, 17, 10, 30)  # Next Saturday

    assert next_due == expected_next


def test_calculate_next_due_date_monthly():
    """Test that TaskManager calculates the next due date for monthly recurrence."""
    from datetime import datetime
    tm = TaskManager()

    # Create a task with monthly recurrence on Jan 31
    due_time = datetime(2026, 1, 31, 10, 30)  # Jan 31, 2026 at 10:30
    task = tm.add_task("Monthly Task", "Description", due_datetime=due_time, recurrence="monthly")

    next_due = tm.calculate_next_due_date(task)
    expected_next = datetime(2026, 2, 28, 10, 30)  # Feb 28, 2026 (since Feb doesn't have 31st)

    assert next_due == expected_next


def test_calculate_next_due_date_yearly():
    """Test that TaskManager calculates the next due date for yearly recurrence."""
    from datetime import datetime
    tm = TaskManager()

    # Create a task with yearly recurrence on Feb 29, 2024 (leap year)
    due_time = datetime(2024, 2, 29, 10, 30)  # Feb 29, 2024 at 10:30
    task = tm.add_task("Yearly Task", "Description", due_datetime=due_time, recurrence="yearly")

    next_due = tm.calculate_next_due_date(task)
    expected_next = datetime(2025, 2, 28, 10, 30)  # Feb 28, 2025 (since 2025 is not a leap year)

    assert next_due == expected_next


def test_auto_reschedule_task():
    """Test that TaskManager.auto_reschedule_task() creates a new instance with updated due date."""
    from datetime import datetime
    tm = TaskManager()

    # Create a recurring task
    original_due = datetime(2026, 1, 10, 10, 30)
    original_task = tm.add_task(
        "Recurring Task",
        "Description",
        priority="high",
        tags=["work"],
        due_datetime=original_due,
        recurrence="daily"
    )

    # Auto-reschedule the task
    new_task = tm.auto_reschedule_task(original_task)

    # Verify a new task was created
    assert new_task is not None
    assert new_task.id == 2  # Next available ID
    assert new_task.title == original_task.title
    assert new_task.description == original_task.description
    assert new_task.priority == original_task.priority
    assert new_task.tags == original_task.tags
    assert new_task.recurrence == original_task.recurrence
    assert new_task.completed is False  # New instance should not be completed
    assert new_task.due_datetime == datetime(2026, 1, 11, 10, 30)  # Next day


def test_auto_reschedule_non_recurring_task():
    """Test that TaskManager.auto_reschedule_task() returns None for non-recurring tasks."""
    from datetime import datetime
    tm = TaskManager()

    # Create a non-recurring task
    due_time = datetime(2026, 1, 10, 10, 30)
    original_task = tm.add_task("Non-Recurring Task", "Description", due_datetime=due_time)

    # Try to auto-reschedule the task
    new_task = tm.auto_reschedule_task(original_task)

    # Verify no new task was created
    assert new_task is None


def test_recurrence_chain_creation():
    """Test that completing a recurring task creates a chain of future instances."""
    from datetime import datetime
    tm = TaskManager()

    # Create a recurring task
    original_due = datetime(2026, 1, 10, 10, 30)
    original_task = tm.add_task(
        "Recurring Task",
        "Description",
        priority="high",
        tags=["work"],
        due_datetime=original_due,
        recurrence="daily"
    )

    # Verify initial state
    tasks = tm.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1

    # Auto-reschedule the task (simulating completion)
    new_task = tm.auto_reschedule_task(original_task)

    # Verify the new task was created
    tasks = tm.list_tasks()
    assert len(tasks) == 2
    assert any(task.id == 1 for task in tasks)  # Original task still exists
    assert any(task.id == 2 for task in tasks)  # New task created


def test_get_overdue_tasks():
    """Test that TaskManager.get_overdue_tasks() returns only overdue tasks."""
    from datetime import datetime, timedelta
    tm = TaskManager()

    # Create an overdue task (due yesterday, not completed)
    yesterday = datetime.now() - timedelta(days=1)
    overdue_task = tm.add_task(
        "Overdue Task",
        "This task is overdue",
        due_datetime=yesterday
    )

    # Create a future task (due tomorrow, not completed)
    tomorrow = datetime.now() + timedelta(days=1)
    future_task = tm.add_task(
        "Future Task",
        "This task is due tomorrow",
        due_datetime=tomorrow
    )

    # Create a completed task that was due yesterday
    completed_task = tm.add_task(
        "Completed Task",
        "This task was due yesterday but is completed",
        due_datetime=yesterday
    )
    tm.toggle_task(completed_task.id)  # Mark as completed

    # Get overdue tasks
    overdue_tasks = tm.get_overdue_tasks()

    # Verify only the incomplete overdue task is returned
    assert len(overdue_tasks) == 1
    assert overdue_tasks[0].id == overdue_task.id
    assert overdue_tasks[0].title == "Overdue Task"


def test_get_upcoming_tasks():
    """Test that TaskManager.get_upcoming_tasks() returns only upcoming tasks."""
    from datetime import datetime, timedelta
    tm = TaskManager()

    # Create a task due in 2 days (upcoming)
    future_date = datetime.now() + timedelta(days=2)
    upcoming_task = tm.add_task(
        "Upcoming Task",
        "This task is due in 2 days",
        due_datetime=future_date
    )

    # Create a task due yesterday (not upcoming)
    past_date = datetime.now() - timedelta(days=1)
    past_task = tm.add_task(
        "Past Task",
        "This task was due yesterday",
        due_datetime=past_date
    )

    # Create a task due in 10 days (not within default 7-day window)
    far_future_date = datetime.now() + timedelta(days=10)
    far_future_task = tm.add_task(
        "Far Future Task",
        "This task is due in 10 days",
        due_datetime=far_future_date
    )

    # Get upcoming tasks (default is next 7 days)
    upcoming_tasks = tm.get_upcoming_tasks()

    # Verify only the task due in 2 days is returned
    assert len(upcoming_tasks) == 1
    assert upcoming_tasks[0].id == upcoming_task.id
    assert upcoming_tasks[0].title == "Upcoming Task"


def test_get_upcoming_tasks_custom_window():
    """Test that TaskManager.get_upcoming_tasks() respects custom time windows."""
    from datetime import datetime, timedelta
    tm = TaskManager()

    # Create a task due in 9 days
    future_date = datetime.now() + timedelta(days=9)
    future_task = tm.add_task(
        "Future Task",
        "This task is due in 9 days",
        due_datetime=future_date
    )

    # Get upcoming tasks within 10-day window
    upcoming_tasks = tm.get_upcoming_tasks(days_ahead=10)

    # Verify the task due in 9 days is returned
    assert len(upcoming_tasks) == 1
    assert upcoming_tasks[0].id == future_task.id

    # Get upcoming tasks within 5-day window
    upcoming_tasks = tm.get_upcoming_tasks(days_ahead=5)

    # Verify no tasks are returned (since task is due in 9 days)
    assert len(upcoming_tasks) == 0


def test_search_tasks_by_title():
    """Test that TaskManager.search_tasks() finds tasks by keyword in title."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Buy groceries", "Milk, bread, eggs")
    tm.add_task("Walk the dog", "Daily exercise")
    tm.add_task("Work project", "Finish report")

    # Search for "groceries"
    results = tm.search_tasks("groceries")

    assert len(results) == 1
    assert results[0].title == "Buy groceries"


def test_search_tasks_by_description():
    """Test that TaskManager.search_tasks() finds tasks by keyword in description."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Buy groceries", "Milk, bread, eggs")
    tm.add_task("Walk the dog", "Daily exercise")
    tm.add_task("Work project", "Finish report")

    # Search for "daily"
    results = tm.search_tasks("daily")

    assert len(results) == 1
    assert results[0].title == "Walk the dog"


def test_search_tasks_case_insensitive():
    """Test that TaskManager.search_tasks() performs case-insensitive search."""
    tm = TaskManager()

    # Add a task
    tm.add_task("Buy Groceries", "MILK, bread, EGGS")

    # Search with different cases
    results1 = tm.search_tasks("groceries")
    results2 = tm.search_tasks("GROCERIES")
    results3 = tm.search_tasks("milk")
    results4 = tm.search_tasks("MILK")

    assert len(results1) == 1
    assert len(results2) == 1
    assert len(results3) == 1
    assert len(results4) == 1


def test_search_tasks_no_matches():
    """Test that TaskManager.search_tasks() returns empty list when no matches found."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Buy groceries", "Milk, bread, eggs")
    tm.add_task("Walk the dog", "Daily exercise")

    # Search for non-existent keyword
    results = tm.search_tasks("nonexistent")

    assert len(results) == 0


def test_search_tasks_empty_keyword():
    """Test that TaskManager.search_tasks() returns empty list for empty keyword."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Buy groceries", "Milk, bread, eggs")

    # Search for empty keyword
    results = tm.search_tasks("")

    assert len(results) == 0


def test_search_tasks_partial_matches():
    """Test that TaskManager.search_tasks() finds partial matches."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Buying groceries for dinner", "Milk, bread, eggs")
    tm.add_task("Walk the small dog", "Daily exercise")

    # Search for partial matches
    results = tm.search_tasks("grocer")
    assert len(results) == 1
    assert results[0].title == "Buying groceries for dinner"

    results = tm.search_tasks("dog")
    assert len(results) == 1
    assert results[0].title == "Walk the small dog"


def test_filter_tasks_by_status():
    """Test that TaskManager.filter_tasks() filters tasks by completion status."""
    tm = TaskManager()

    # Add some tasks with different statuses
    tm.add_task("Incomplete task 1", "Description 1")
    tm.add_task("Incomplete task 2", "Description 2")
    complete_task = tm.add_task("Complete task", "Description 3")

    # Mark one task as complete
    tm.toggle_task(complete_task.id)

    # Filter by incomplete status
    results = tm.filter_tasks({'status': 'incomplete'})
    assert len(results) == 2
    for task in results:
        assert not task.completed

    # Filter by complete status
    results = tm.filter_tasks({'status': 'complete'})
    assert len(results) == 1
    assert results[0].completed


def test_filter_tasks_by_priority():
    """Test that TaskManager.filter_tasks() filters tasks by priority."""
    tm = TaskManager()

    # Add some tasks with different priorities
    tm.add_task("High priority task", "Description 1", priority="high")
    tm.add_task("Medium priority task", "Description 2", priority="medium")
    tm.add_task("Another high priority task", "Description 3", priority="high")

    # Filter by high priority
    results = tm.filter_tasks({'priority': 'high'})
    assert len(results) == 2
    for task in results:
        assert task.priority == "high"

    # Filter by medium priority
    results = tm.filter_tasks({'priority': 'medium'})
    assert len(results) == 1
    assert results[0].priority == "medium"


def test_filter_tasks_by_tag():
    """Test that TaskManager.filter_tasks() filters tasks by tag."""
    tm = TaskManager()

    # Add some tasks with different tags
    tm.add_task("Task 1", "Description 1", tags=["work", "important"])
    tm.add_task("Task 2", "Description 2", tags=["personal"])
    tm.add_task("Task 3", "Description 3", tags=["work", "low-priority"])

    # Filter by 'work' tag
    results = tm.filter_tasks({'tag': 'work'})
    assert len(results) == 2
    for task in results:
        assert 'work' in task.tags


def test_filter_tasks_combined_criteria():
    """Test that TaskManager.filter_tasks() works with combined criteria."""
    tm = TaskManager()

    # Add tasks with different combinations of properties
    tm.add_task("High priority work task", "Description 1", priority="high", tags=["work"])
    tm.add_task("Low priority work task", "Description 2", priority="low", tags=["work"])
    tm.add_task("High priority personal task", "Description 3", priority="high", tags=["personal"])

    # Filter by high priority AND work tag
    results = tm.filter_tasks({'priority': 'high', 'tag': 'work'})
    assert len(results) == 1
    assert results[0].priority == "high"
    assert "work" in results[0].tags


def test_filter_tasks_no_matches():
    """Test that TaskManager.filter_tasks() returns empty list when no matches found."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Task 1", "Description 1", priority="high", tags=["work"])

    # Filter by non-existent criteria
    results = tm.filter_tasks({'priority': 'low'})
    assert len(results) == 0

    results = tm.filter_tasks({'tag': 'nonexistent'})
    assert len(results) == 0


def test_filter_tasks_empty_criteria():
    """Test that TaskManager.filter_tasks() returns all tasks when no criteria provided."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Task 1", "Description 1")
    tm.add_task("Task 2", "Description 2")

    # Filter with empty criteria (should return all tasks)
    results = tm.filter_tasks({})
    assert len(results) == 2


def test_sort_tasks_by_priority():
    """Test that TaskManager.sort_tasks() sorts tasks by priority (high → medium → low)."""
    tm = TaskManager()

    # Add tasks with different priorities
    tm.add_task("Medium priority task", "Description 1", priority="medium")
    tm.add_task("Low priority task", "Description 2", priority="low")
    tm.add_task("High priority task", "Description 3", priority="high")

    # Sort by priority
    sorted_tasks = tm.sort_tasks('priority')

    # Verify order: High → Medium → Low
    assert len(sorted_tasks) == 3
    assert sorted_tasks[0].priority == "high"
    assert sorted_tasks[1].priority == "medium"
    assert sorted_tasks[2].priority == "low"


def test_sort_tasks_by_title():
    """Test that TaskManager.sort_tasks() sorts tasks alphabetically by title."""
    tm = TaskManager()

    # Add tasks with different titles
    tm.add_task("Zebra task", "Description 1")
    tm.add_task("Apple task", "Description 2")
    tm.add_task("Mango task", "Description 3")

    # Sort by title
    sorted_tasks = tm.sort_tasks('title')

    # Verify alphabetical order
    assert len(sorted_tasks) == 3
    assert sorted_tasks[0].title == "Apple task"
    assert sorted_tasks[1].title == "Mango task"
    assert sorted_tasks[2].title == "Zebra task"


def test_sort_tasks_by_creation():
    """Test that TaskManager.sort_tasks() sorts tasks by creation order (ID)."""
    tm = TaskManager()

    # Add tasks in a specific order
    tm.add_task("First task", "Description 1")
    tm.add_task("Second task", "Description 2")
    tm.add_task("Third task", "Description 3")

    # Sort by creation order
    sorted_tasks = tm.sort_tasks('creation')

    # Verify order by ID
    assert len(sorted_tasks) == 3
    assert sorted_tasks[0].id == 1
    assert sorted_tasks[1].id == 2
    assert sorted_tasks[2].id == 3


def test_sort_tasks_invalid_key():
    """Test that TaskManager.sort_tasks() returns unsorted list for invalid sort key."""
    tm = TaskManager()

    # Add some tasks
    tm.add_task("Task 1", "Description 1", priority="high")
    tm.add_task("Task 2", "Description 2", priority="low")

    # Sort with invalid key
    original_tasks = tm.list_tasks()
    sorted_tasks = tm.sort_tasks('invalid_key')

    # Should return the same tasks in the same order
    assert len(sorted_tasks) == len(original_tasks)
    for i, task in enumerate(original_tasks):
        assert sorted_tasks[i].id == task.id


def test_sort_tasks_priority_with_same_priority():
    """Test that TaskManager.sort_tasks() sorts by title when priorities are the same."""
    tm = TaskManager()

    # Add tasks with same priority but different titles
    tm.add_task("Zebra task", "Description 1", priority="medium")
    tm.add_task("Apple task", "Description 2", priority="medium")
    tm.add_task("Mango task", "Description 3", priority="medium")

    # Sort by priority (should also sort by title for same priority)
    sorted_tasks = tm.sort_tasks('priority')

    # Verify order: same priority, but alphabetical by title
    assert len(sorted_tasks) == 3
    assert sorted_tasks[0].title == "Apple task"
    assert sorted_tasks[1].title == "Mango task"
    assert sorted_tasks[2].title == "Zebra task"