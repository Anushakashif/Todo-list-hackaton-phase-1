"""
Unit tests for the Task model.

These tests verify that the Task dataclass works correctly.
"""

import pytest
from src.task import Task


def test_task_creation_with_required_fields():
    """Test that a Task can be created with required fields."""
    task = Task(id=1, title="Test Task")
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.completed is False


def test_task_creation_with_all_fields():
    """Test that a Task can be created with all fields."""
    task = Task(id=1, title="Test Task", description="Test Description", completed=True)
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is True


def test_task_title_validation():
    """Test that a Task cannot be created with an empty title."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="")


def test_task_title_validation_with_whitespace():
    """Test that a Task cannot be created with a whitespace-only title."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="   ")


def test_task_immutability_not_applicable():
    """Test that Task fields can be modified (since we're not using frozen dataclass)."""
    task = Task(id=1, title="Original Title")

    # Since we're not using frozen=True, we should be able to modify fields
    task.title = "Modified Title"
    assert task.title == "Modified Title"


def test_task_creation_with_priority():
    """Test that a Task can be created with a priority level."""
    task = Task(id=1, title="Test Task", priority="high")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.priority == "high"
    assert task.description == ""
    assert task.completed is False
    assert task.tags == []


def test_task_creation_with_default_priority():
    """Test that a Task is created with default medium priority when not specified."""
    task = Task(id=1, title="Test Task")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.priority == "medium"
    assert task.description == ""
    assert task.completed is False
    assert task.tags == []


def test_task_priority_validation():
    """Test that a Task cannot be created with an invalid priority."""
    with pytest.raises(ValueError, match="Priority must be one of: 'high', 'medium', 'low'"):
        Task(id=1, title="Test Task", priority="invalid_priority")


def test_task_creation_with_tags():
    """Test that a Task can be created with tags."""
    tags = ["work", "important"]
    task = Task(id=1, title="Test Task", tags=tags)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.priority == "medium"  # Default priority
    assert task.description == ""
    assert task.completed is False
    assert set(task.tags) == set(tags)  # Using set to ignore order


def test_task_creation_with_duplicate_tags():
    """Test that duplicate tags are removed during Task creation."""
    tags = ["work", "work", "important", "work"]
    task = Task(id=1, title="Test Task", tags=tags)

    # Should only have unique tags
    assert len(task.tags) == 2
    assert set(task.tags) == {"work", "important"}


def test_task_creation_with_due_datetime():
    """Test that a Task can be created with a due date/time."""
    from datetime import datetime
    due_time = datetime(2026, 12, 25, 10, 30)  # Christmas morning at 10:30
    task = Task(id=1, title="Test Task", due_datetime=due_time)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.due_datetime == due_time
    assert task.description == ""
    assert task.completed is False
    assert task.priority == "medium"
    assert task.tags == []
    assert task.recurrence is None


def test_task_creation_with_recurrence():
    """Test that a Task can be created with a recurrence rule."""
    task = Task(id=1, title="Test Task", recurrence="weekly")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.recurrence == "weekly"
    assert task.description == ""
    assert task.completed is False
    assert task.priority == "medium"
    assert task.tags == []
    assert task.due_datetime is None


def test_task_creation_with_invalid_recurrence():
    """Test that a Task cannot be created with an invalid recurrence rule."""
    from datetime import datetime
    due_time = datetime(2026, 12, 25, 10, 30)

    with pytest.raises(ValueError, match="Recurrence must be one of: 'daily', 'weekly', 'monthly', 'yearly'"):
        Task(id=1, title="Test Task", recurrence="invalid_recurrence")


def test_task_creation_with_all_fields():
    """Test that a Task can be created with all fields."""
    from datetime import datetime
    due_time = datetime(2026, 12, 25, 10, 30)
    tags = ["work", "important"]

    task = Task(
        id=1,
        title="Test Task",
        description="Test Description",
        completed=True,
        priority="high",
        tags=tags,
        due_datetime=due_time,
        recurrence="daily"
    )

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is True
    assert task.priority == "high"
    assert set(task.tags) == set(tags)
    assert task.due_datetime == due_time
    assert task.recurrence == "daily"