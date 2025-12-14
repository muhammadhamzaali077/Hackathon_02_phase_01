"""
Unit tests for the Task model in the Todo App Phase I.
"""

import pytest
from datetime import datetime
from src.models.task import Task


class TestTask:
    """Test cases for the Task data model."""

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(id=1, title="Test task", description="Test description")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == "pending"
        assert task.created_at is not None
        assert task.updated_at is not None
        assert task.completed_at is None

    def test_create_task_minimal_data(self):
        """Test creating a task with minimal required data."""
        task = Task(id=1, title="Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description is None
        assert task.status == "pending"
        assert task.created_at is not None
        assert task.updated_at is not None
        assert task.completed_at is None

    def test_create_task_auto_timestamps(self):
        """Test that timestamps are automatically set."""
        task = Task(id=1, title="Test task")

        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)
        assert task.created_at == task.updated_at

    def test_title_validation_min_length(self):
        """Test that title must be at least 1 character after trimming."""
        with pytest.raises(ValueError, match="Title cannot be empty after trimming"):
            Task(id=1, title="")

        with pytest.raises(ValueError, match="Title cannot be empty after trimming"):
            Task(id=1, title="   ")

    def test_title_validation_max_length(self):
        """Test that title cannot exceed 200 characters."""
        long_title = "x" * 201
        with pytest.raises(ValueError, match="Title cannot exceed 200 characters"):
            Task(id=1, title=long_title)

    def test_description_validation_max_length(self):
        """Test that description cannot exceed 1000 characters."""
        long_description = "x" * 1001
        with pytest.raises(ValueError, match="Description cannot exceed 1000 characters"):
            Task(id=1, title="Test", description=long_description)

    def test_status_validation(self):
        """Test that status must be either 'pending' or 'complete'."""
        with pytest.raises(ValueError, match="Status must be 'pending' or 'complete'"):
            Task(id=1, title="Test", status="invalid")

        # Valid statuses should work
        task_pending = Task(id=1, title="Test", status="pending")
        assert task_pending.status == "pending"

        task_complete = Task(id=2, title="Test", status="complete")
        assert task_complete.status == "complete"

    def test_whitespace_trimming(self):
        """Test that title and description are automatically trimmed."""
        task = Task(id=1, title="  Test Title  ", description="  Test Description  ")

        assert task.title == "Test Title"
        assert task.description == "Test Description"

    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = Task(id=1, title="Test task")

        # Initially should be pending with no completion time
        assert task.status == "pending"
        assert task.completed_at is None

        # Mark as complete
        task.mark_complete()

        # Should be complete with completion time set
        assert task.status == "complete"
        assert task.completed_at is not None
        assert task.updated_at >= task.created_at

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(id=1, title="Test task", status="complete")
        task.mark_complete()  # First mark as complete to set completed_at

        # Initially should be complete
        assert task.status == "complete"
        assert task.completed_at is not None

        # Mark as incomplete
        task.mark_incomplete()

        # Should be pending with completion time cleared
        assert task.status == "pending"
        assert task.completed_at is None
        assert task.updated_at >= task.created_at

    def test_update_method(self):
        """Test updating task attributes."""
        task = Task(id=1, title="Original", description="Original description")
        original_updated_at = task.updated_at

        # Update both title and description
        task.update(title="Updated", description="Updated description")

        assert task.title == "Updated"
        assert task.description == "Updated description"
        assert task.updated_at > original_updated_at

    def test_update_partial(self):
        """Test updating only one attribute."""
        task = Task(id=1, title="Original", description="Original description")
        original_description = task.description

        # Update only title
        task.update(title="Updated")

        assert task.title == "Updated"
        assert task.description == original_description  # Should remain unchanged

    def test_update_with_validation(self):
        """Test that updates are validated."""
        task = Task(id=1, title="Original", description="Original description")

        # Should raise error for empty title
        with pytest.raises(ValueError, match="Title cannot be empty after trimming"):
            task.update(title="   ")

        # Should raise error for too-long title
        with pytest.raises(ValueError, match="Title cannot exceed 200 characters"):
            task.update(title="x" * 201)

        # Should raise error for too-long description
        with pytest.raises(ValueError, match="Description cannot exceed 1000 characters"):
            task.update(description="x" * 1001)