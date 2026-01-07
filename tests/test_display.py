"""
Unit tests for the display functionality in main.py.

These tests verify that the display functions work correctly.
"""

import io
import sys
from contextlib import redirect_stdout
import pytest
from src.task_manager import TaskManager
from src import main


def test_status_indicators_display():
    """Test that status indicators are displayed correctly."""
    # Create a task manager and add tasks
    tm = TaskManager()
    tm.add_task("Incomplete Task", "This task is not completed")
    tm.add_task("Complete Task", "This task is completed", completed=True)
    
    # Capture the output of view_tasks_ui
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        main.view_tasks_ui(tm)
    
    output = captured_output.getvalue()
    
    # Check that the incomplete task shows [ ]
    assert "[ ]" in output
    # Check that the complete task shows [x]
    assert "[x]" in output
    
    # Verify both tasks are displayed
    assert "Incomplete Task" in output
    assert "Complete Task" in output
    assert "This task is not completed" in output
    assert "This task is completed" in output


def test_no_tasks_message():
    """Test that the correct message is displayed when no tasks exist."""
    tm = TaskManager()
    
    # Capture the output of view_tasks_ui
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        main.view_tasks_ui(tm)
    
    output = captured_output.getvalue()
    
    # Check that the no tasks message is displayed
    assert "No tasks found." in output