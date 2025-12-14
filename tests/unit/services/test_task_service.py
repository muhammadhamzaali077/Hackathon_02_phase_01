"""
Unit tests for the TaskService in the Todo App Phase I.
"""

import pytest
from datetime import datetime
from src.models.task import Task
from src.services.task_service import TaskService


class TestTaskService:
    """Test cases for the TaskService."""

    def test_create_task(self):
        """Test creating a new task."""
        service = TaskService()

        task = service.create_task("Test title", "Test description")

        assert task.id == 1
        assert task.title == "Test title"
        assert task.description == "Test description"
        assert task.status == "pending"
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_create_task_minimal(self):
        """Test creating a task with only required fields."""
        service = TaskService()

        task = service.create_task("Test title")

        assert task.id == 1
        assert task.title == "Test title"
        assert task.description is None
        assert task.status == "pending"

    def test_create_multiple_tasks_ids(self):
        """Test that multiple tasks get sequential IDs."""
        service = TaskService()

        task1 = service.create_task("Task 1")
        task2 = service.create_task("Task 2")
        task3 = service.create_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_create_task_validation_error(self):
        """Test that validation errors are properly raised during creation."""
        service = TaskService()

        # Test empty title
        with pytest.raises(ValueError, match="Title cannot be empty after trimming"):
            service.create_task("")

        # Test title too long
        with pytest.raises(ValueError, match="Title cannot exceed 200 characters"):
            service.create_task("x" * 201)

        # Test description too long
        with pytest.raises(ValueError, match="Description cannot exceed 1000 characters"):
            service.create_task("Valid title", "x" * 1001)

    def test_get_task_by_id_found(self):
        """Test getting an existing task by ID."""
        service = TaskService()
        created_task = service.create_task("Test title")

        retrieved_task = service.get_task_by_id(created_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == created_task.id
        assert retrieved_task.title == created_task.title

    def test_get_task_by_id_not_found(self):
        """Test getting a non-existing task by ID."""
        service = TaskService()

        retrieved_task = service.get_task_by_id(999)

        assert retrieved_task is None

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        service = TaskService()

        tasks = service.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks when some exist."""
        service = TaskService()
        task1 = service.create_task("Task 1")
        task2 = service.create_task("Task 2")

        tasks = service.get_all_tasks()

        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks

    def test_get_all_tasks_after_modifications(self):
        """Test that get_all_tasks reflects all modifications."""
        service = TaskService()

        # Create tasks
        task1 = service.create_task("Task 1")
        task2 = service.create_task("Task 2")

        # Update a task
        service.update_task(task1.id, title="Updated Task 1")

        # Delete a task
        service.delete_task(task2.id)

        tasks = service.get_all_tasks()

        assert len(tasks) == 1
        assert tasks[0].id == task1.id
        assert tasks[0].title == "Updated Task 1"

    def test_update_task_found(self):
        """Test updating an existing task."""
        service = TaskService()
        original_task = service.create_task("Original title", "Original description")

        updated_task = service.update_task(
            original_task.id,
            title="Updated title",
            description="Updated description"
        )

        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Updated description"
        assert updated_task.updated_at > updated_task.created_at

        # Verify the task was also updated in storage
        retrieved_task = service.get_task_by_id(original_task.id)
        assert retrieved_task is not None
        assert retrieved_task.title == "Updated title"
        assert retrieved_task.description == "Updated description"

    def test_update_task_not_found(self):
        """Test updating a non-existing task."""
        service = TaskService()

        result = service.update_task(999, title="New title")

        assert result is None

    def test_update_task_partial(self):
        """Test updating only some fields of a task."""
        service = TaskService()
        original_task = service.create_task("Original title", "Original description")

        # Update only the title
        updated_task = service.update_task(original_task.id, title="New title")

        assert updated_task is not None
        assert updated_task.title == "New title"
        assert updated_task.description == "Original description"  # Should remain unchanged

        # Update only the description
        updated_task2 = service.update_task(original_task.id, description="New description")

        assert updated_task2 is not None
        assert updated_task2.title == "New title"  # Should remain unchanged
        assert updated_task2.description == "New description"

    def test_update_task_validation_error(self):
        """Test that validation errors are properly raised during updates."""
        service = TaskService()
        original_task = service.create_task("Original title")

        # Test empty title during update
        with pytest.raises(ValueError, match="Title cannot be empty after trimming"):
            service.update_task(original_task.id, title="")

        # Test title too long during update
        with pytest.raises(ValueError, match="Title cannot exceed 200 characters"):
            service.update_task(original_task.id, title="x" * 201)

        # Test description too long during update
        with pytest.raises(ValueError, match="Description cannot exceed 1000 characters"):
            service.update_task(original_task.id, description="x" * 1001)

    def test_delete_task_found(self):
        """Test deleting an existing task."""
        service = TaskService()
        task = service.create_task("Test title")

        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task_by_id(task.id) is None

    def test_delete_task_not_found(self):
        """Test deleting a non-existing task."""
        service = TaskService()

        result = service.delete_task(999)

        assert result is False

    def test_toggle_task_status_pending_to_complete(self):
        """Test toggling task status from pending to complete."""
        service = TaskService()
        task = service.create_task("Test title")

        # Initially should be pending
        assert task.status == "pending"
        assert task.completed_at is None

        # Toggle to complete
        toggled_task = service.toggle_task_status(task.id)

        assert toggled_task is not None
        assert toggled_task.status == "complete"
        assert toggled_task.completed_at is not None

    def test_toggle_task_status_complete_to_pending(self):
        """Test toggling task status from complete to pending."""
        service = TaskService()
        task = service.create_task("Test title")
        service.toggle_task_status(task.id)  # First make it complete

        # Should be complete initially
        assert task.status == "complete"
        assert task.completed_at is not None

        # Toggle to pending
        toggled_task = service.toggle_task_status(task.id)

        assert toggled_task is not None
        assert toggled_task.status == "pending"
        assert toggled_task.completed_at is None

    def test_toggle_task_status_non_existing(self):
        """Test toggling status of a non-existing task."""
        service = TaskService()

        result = service.toggle_task_status(999)

        assert result is None

    def test_get_task_count(self):
        """Test getting the total task count."""
        service = TaskService()

        # Should start with 0
        assert service.get_task_count() == 0

        # Add some tasks
        service.create_task("Task 1")
        assert service.get_task_count() == 1

        service.create_task("Task 2")
        assert service.get_task_count() == 2

        # Delete one
        service.delete_task(1)
        assert service.get_task_count() == 1

    def test_clear_all_tasks(self):
        """Test clearing all tasks."""
        service = TaskService()
        service.create_task("Task 1")
        service.create_task("Task 2")

        count = service.clear_all_tasks()

        assert count == 2
        assert service.get_task_count() == 0
        assert service.get_task_by_id(1) is None
        assert service.get_task_by_id(2) is None