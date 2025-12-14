"""
Task service for the Todo App Phase I.

This module implements the business logic for task operations
using in-memory storage as specified in the requirements.
"""

from datetime import datetime
from typing import Dict, List, Optional

from src.lib.validators import validate_title, validate_description, validate_status
from src.models.task import Task


class TaskService:
    """
    Service class for managing tasks with in-memory storage.

    Implements all required task operations: create, read, update, delete,
    and status toggling according to the specification.
    """

    def __init__(self):
        """Initialize the task service with empty storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create a new task with the given title and optional description.

        Args:
            title: The title for the new task
            description: The description for the new task (optional)

        Returns:
            The created Task object with assigned ID and default status

        Raises:
            ValueError: If title or description don't meet validation requirements
        """
        # Validate inputs using our validators
        validated_title = validate_title(title)
        validated_description = validate_description(description)

        # Create task with auto-generated ID
        task_id = self._next_id
        self._next_id += 1

        task = Task(
            id=task_id,
            title=validated_title,
            description=validated_description,
            status="pending"
        )

        # Store the task
        self._tasks[task_id] = task
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List of all Task objects, or empty list if no tasks exist
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)

        Returns:
            The updated Task object if successful, None if task doesn't exist

        Raises:
            ValueError: If new title or description don't meet validation requirements
        """
        task = self._tasks.get(task_id)
        if task is None:
            return None

        # Validate new values if provided
        if title is not None:
            validated_title = validate_title(title)
            task.title = validated_title

        if description is not None:
            validated_description = validate_description(description)
            task.description = validated_description

        task.updated_at = datetime.now()
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was successfully deleted, False if task didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle a task's completion status between pending and complete.

        Args:
            task_id: The ID of the task to update

        Returns:
            The updated Task object if successful, None if task doesn't exist
        """
        task = self._tasks.get(task_id)
        if task is None:
            return None

        if task.status == "pending":
            task.mark_complete()
        else:
            task.mark_incomplete()

        return task

    def get_task_count(self) -> int:
        """
        Get the total number of tasks in the system.

        Returns:
            The number of tasks currently stored
        """
        return len(self._tasks)

    def clear_all_tasks(self) -> int:
        """
        Clear all tasks from the system.

        Returns:
            The number of tasks that were cleared
        """
        count = len(self._tasks)
        self._tasks.clear()
        self._next_id = 1
        return count