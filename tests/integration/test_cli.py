"""
Integration tests for the CLI components in the Todo App Phase I.
"""

import pytest
from unittest.mock import Mock, patch
from src.cli.menu import Menu
from src.services.task_service import TaskService


class TestCLIMenuIntegration:
    """Integration tests for CLI menu functionality."""

    def test_add_task_integration(self):
        """Test the full add task workflow through the CLI."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Verify initial state
        assert task_service.get_task_count() == 0

        # Mock user inputs for title and description
        with patch('builtins.input', side_effect=['New Task Title', 'New Task Description']):
            menu.add_task()

        # Verify task was created
        assert task_service.get_task_count() == 1
        tasks = task_service.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "New Task Title"
        assert task.description == "New Task Description"
        assert task.status == "pending"

    def test_add_task_minimal_integration(self):
        """Test adding a task with only a title through the CLI."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Verify initial state
        assert task_service.get_task_count() == 0

        # Mock user inputs for title and empty description
        with patch('builtins.input', side_effect=['New Task Title', '']):
            menu.add_task()

        # Verify task was created with minimal data
        assert task_service.get_task_count() == 1
        tasks = task_service.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "New Task Title"
        assert task.description is None  # Empty input should result in None
        assert task.status == "pending"

    def test_add_task_validation_integration(self):
        """Test that validation errors are properly handled in CLI add task."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Verify initial state
        assert task_service.get_task_count() == 0

        # Mock user input for empty title (should fail validation)
        with patch('builtins.input', side_effect=['', 'Valid Description']):
            menu.add_task()  # First attempt with empty title (will show error)

        # Should still have 0 tasks since empty title is invalid
        assert task_service.get_task_count() == 0

        # Now try with valid input
        with patch('builtins.input', side_effect=['Valid Title', 'Valid Description']):
            menu.add_task()  # Second attempt with valid title

        # Only the second task should have been created
        assert task_service.get_task_count() == 1
        tasks = task_service.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "Valid Title"

    def test_view_tasks_integration(self):
        """Test the view tasks workflow through the CLI."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Add some tasks
        task_service.create_task("Task 1", "Description 1")
        task_service.create_task("Task 2", "Description 2")

        # Capture printed output (we'll verify this works without errors)
        # In a real test, we'd capture stdout, but for now just ensure no exceptions
        menu.view_tasks()

        # Verify all tasks are still there
        assert task_service.get_task_count() == 2

    def test_view_empty_tasks_integration(self):
        """Test viewing tasks when none exist."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Should not raise an exception
        menu.view_tasks()

        # Verify no tasks were added
        assert task_service.get_task_count() == 0

    def test_update_task_integration(self):
        """Test the update task workflow through the CLI."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Create a task to update
        original_task = task_service.create_task("Original Title", "Original Description")
        original_id = original_task.id

        # Mock user inputs: task ID, yes to update title, new title,
        # yes to update description, new description
        with patch('builtins.input', side_effect=[
            str(original_id),      # task ID
            'Y',                   # update title
            'Updated Title',       # new title
            'Y',                   # update description
            'Updated Description'  # new description
        ]):
            menu.update_task()

        # Verify task was updated
        updated_task = task_service.get_task_by_id(original_id)
        assert updated_task is not None
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

    def test_delete_task_integration(self):
        """Test the delete task workflow through the CLI."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Create a task to delete
        task_to_delete = task_service.create_task("Task to Delete", "Description")
        task_id = task_to_delete.id

        # Verify task exists before deletion
        assert task_service.get_task_by_id(task_id) is not None
        assert task_service.get_task_count() == 1

        # Mock user inputs: task ID, task exists, confirm deletion (Y)
        with patch('builtins.input', side_effect=[
            str(task_id),  # task ID
            'Y'           # confirm deletion
        ]):
            menu.delete_task()

        # Verify task was deleted
        assert task_service.get_task_by_id(task_id) is None
        assert task_service.get_task_count() == 0

    def test_toggle_task_status_integration(self):
        """Test the toggle task status workflow through the CLI."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Create a task with pending status
        task = task_service.create_task("Test Task", "Description")
        task_id = task.id

        # Verify initial status
        assert task.status == "pending"

        # Mock user input for task ID
        with patch('builtins.input', side_effect=[str(task_id)]):
            menu.toggle_task_status()

        # Verify status was toggled to complete
        toggled_task = task_service.get_task_by_id(task_id)
        assert toggled_task is not None
        assert toggled_task.status == "complete"

        # Toggle again to pending
        with patch('builtins.input', side_effect=[str(task_id)]):
            menu.toggle_task_status()

        # Verify status was toggled back to pending
        final_task = task_service.get_task_by_id(task_id)
        assert final_task is not None
        assert final_task.status == "pending"

    def test_menu_choice_validation(self):
        """Test that invalid menu choices are handled properly."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Test invalid input (non-numeric)
        with patch('builtins.input', return_value='invalid'):
            choice = menu.get_user_choice()
            assert choice == -1  # Should return -1 for invalid input

        # Test out of range input
        with patch('builtins.input', return_value='99'):
            choice = menu.get_user_choice()
            assert choice == -1  # Should return -1 for out of range input

        # Test valid input
        with patch('builtins.input', return_value='1'):
            choice = menu.get_user_choice()
            assert choice == 1  # Should return the valid choice


class TestFullUserWorkflows:
    """Test complete user workflows that involve multiple operations."""

    def test_complete_task_lifecycle(self):
        """Test a complete task lifecycle: add, view, update, toggle, delete."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Step 1: Add a task
        with patch('builtins.input', side_effect=['Sample Task', 'Sample Description']):
            menu.add_task()

        assert task_service.get_task_count() == 1
        task = task_service.get_all_tasks()[0]
        assert task.title == "Sample Task"
        assert task.description == "Sample Description"
        assert task.status == "pending"

        # Step 2: Update the task
        with patch('builtins.input', side_effect=[
            str(task.id),           # task ID
            'Y',                    # update title
            'Updated Sample Task',  # new title
            'N'                     # don't update description
        ]):
            menu.update_task()

        updated_task = task_service.get_task_by_id(task.id)
        assert updated_task.title == "Updated Sample Task"

        # Step 3: Toggle status to complete
        with patch('builtins.input', side_effect=[str(task.id)]):
            menu.toggle_task_status()

        toggled_task = task_service.get_task_by_id(task.id)
        assert toggled_task.status == "complete"

        # Step 4: Toggle status back to pending
        with patch('builtins.input', side_effect=[str(task.id)]):
            menu.toggle_task_status()

        back_to_pending_task = task_service.get_task_by_id(task.id)
        assert back_to_pending_task.status == "pending"

        # Step 5: Delete the task
        with patch('builtins.input', side_effect=[str(task.id), 'Y']):
            menu.delete_task()

        # Verify task was deleted
        assert task_service.get_task_count() == 0
        assert task_service.get_task_by_id(task.id) is None

    def test_multiple_tasks_workflow(self):
        """Test workflow with multiple tasks."""
        task_service = TaskService()
        menu = Menu(task_service)

        # Add multiple tasks
        with patch('builtins.input', side_effect=['First Task', 'First Description']):
            menu.add_task()

        with patch('builtins.input', side_effect=['Second Task', 'Second Description']):
            menu.add_task()

        with patch('builtins.input', side_effect=['Third Task', 'Third Description']):
            menu.add_task()

        assert task_service.get_task_count() == 3

        # View all tasks
        menu.view_tasks()  # Should not raise an exception

        # Toggle the middle task's status
        middle_task = task_service.get_all_tasks()[1]
        with patch('builtins.input', side_effect=[str(middle_task.id)]):
            menu.toggle_task_status()

        # Verify the middle task is now complete
        updated_middle = task_service.get_task_by_id(middle_task.id)
        assert updated_middle.status == "complete"

        # Update the first task
        first_task = task_service.get_all_tasks()[0]
        with patch('builtins.input', side_effect=[
            str(first_task.id),  # task ID
            'Y',                 # update title
            'Updated First Task', # new title
            'N'                  # don't update description
        ]):
            menu.update_task()

        # Verify the first task was updated
        updated_first = task_service.get_task_by_id(first_task.id)
        assert updated_first.title == "Updated First Task"

        # Delete the third task
        third_task = task_service.get_all_tasks()[2]  # Get updated list
        with patch('builtins.input', side_effect=[str(third_task.id), 'Y']):
            menu.delete_task()

        # Verify only 2 tasks remain
        assert task_service.get_task_count() == 2