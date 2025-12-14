"""
Task data model for the Todo App Phase I.

This module defines the Task data class with all required attributes,
validation rules, and state management methods as specified in the
data model specification.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with validation and state management.

    Attributes:
        id: Task identifier (unique, auto-increment)
        title: Task title (required, 1-200 chars after trimming)
        description: Task description (optional, 0-1000 chars after trimming)
        status: Completion status ("pending" or "complete")
        created_at: Creation timestamp (auto-generated)
        updated_at: Last modification time (auto-updated)
        completed_at: Completion timestamp (set when status is "complete")
    """

    id: int
    title: str
    description: Optional[str] = None
    status: str = "pending"  # "pending" or "complete"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    def __post_init__(self):
        """Validate and set default values after initialization."""
        # Clean up whitespace first
        if self.title:
            self.title = self.title.strip()
        if self.description:
            self.description = self.description.strip()

        # Set default timestamps if not provided (use same timestamp for both)
        current_time = datetime.now()
        if self.created_at is None:
            self.created_at = current_time
        if self.updated_at is None:
            self.updated_at = current_time

        # Validate status
        if self.status not in ["pending", "complete"]:
            raise ValueError("Status must be 'pending' or 'complete'")

        # Validate title
        if self.title is None or len(self.title) == 0:
            raise ValueError("Title cannot be empty after trimming")
        if len(self.title) > 200:
            raise ValueError("Title cannot exceed 200 characters")

        # Validate description
        if self.description and len(self.description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")

    def mark_complete(self) -> None:
        """
        Mark task as complete and update timestamps.

        Sets status to "complete", records completion timestamp,
        and updates the last modification time.
        """
        self.status = "complete"
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """
        Mark task as incomplete and update timestamps.

        Sets status to "pending", clears completion timestamp,
        and updates the last modification time.
        """
        self.status = "pending"
        self.completed_at = None
        self.updated_at = datetime.now()

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """
        Update task attributes and update timestamp.

        Args:
            title: New title for the task (optional)
            description: New description for the task (optional)

        Raises:
            ValueError: If the new title or description don't meet validation requirements
        """
        if title is not None:
            # Validate new title
            if len(title.strip()) == 0:
                raise ValueError("Title cannot be empty after trimming")
            if len(title) > 200:
                raise ValueError("Title cannot exceed 200 characters")
            self.title = title.strip()

        if description is not None:
            # Validate new description
            if len(description) > 1000:
                raise ValueError("Description cannot exceed 1000 characters")
            self.description = description.strip() if description else ""

        self.updated_at = datetime.now()