"""
Task model for the todo application.

This module defines the Task dataclass which represents a single todo item.
"""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id (int): Unique sequential identifier starting from 1
        title (str): Brief description of the task (required)
        description (str): Detailed explanation of the task (optional)
        completed (bool): Status indicator (False = incomplete, True = complete)
        priority (str): Priority level (high, medium, low) with default of medium
        tags (List[str]): List of tags/categories for the task (optional, can be empty)
        due_datetime (datetime | None): Optional due date and time for the task (None if not set)
        recurrence (str | None): Recurrence rule for recurring tasks (daily, weekly, monthly, yearly) or None if not recurring
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: str = "medium"
    tags: List[str] = None
    due_datetime: Optional[datetime] = None
    recurrence: Optional[str] = None

    def __post_init__(self):
        """Validate required fields after initialization."""
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")

        # Set default empty list for tags if None
        if self.tags is None:
            self.tags = []

        # Validate priority
        if self.priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of: 'high', 'medium', 'low'. Got: {self.priority}")

        # Validate recurrence if set
        if self.recurrence is not None and self.recurrence not in ["daily", "weekly", "monthly", "yearly"]:
            raise ValueError(f"Recurrence must be one of: 'daily', 'weekly', 'monthly', 'yearly'. Got: {self.recurrence}")

        # Ensure no duplicate tags
        self.tags = list(set(self.tags))