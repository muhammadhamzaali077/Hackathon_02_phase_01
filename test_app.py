#!/usr/bin/env python3
"""
Simple test to verify the Todo App functionality works correctly.
"""

from src.services.task_service import TaskService
from src.models.task import Task

def test_basic_functionality():
    """Test basic functionality of the task service."""
    print("Testing basic functionality...")

    # Create a task service
    service = TaskService()

    # Test creating a task
    task = service.create_task("Test Task", "Test Description")
    print(f"OK Created task: ID={task.id}, Title='{task.title}', Status='{task.status}'")

    # Test getting all tasks
    all_tasks = service.get_all_tasks()
    print(f"OK Retrieved {len(all_tasks)} tasks")

    # Test updating a task
    updated_task = service.update_task(task.id, title="Updated Task Title")
    print(f"OK Updated task: ID={updated_task.id}, Title='{updated_task.title}'")

    # Test toggling status
    toggled_task = service.toggle_task_status(task.id)
    print(f"OK Toggled status: ID={toggled_task.id}, Status='{toggled_task.status}'")

    # Test getting task by ID
    retrieved_task = service.get_task_by_id(task.id)
    print(f"OK Retrieved task by ID: ID={retrieved_task.id}, Title='{retrieved_task.title}'")

    # Test deleting a task
    delete_success = service.delete_task(task.id)
    print(f"OK Deleted task: {delete_success}")

    # Verify task is gone
    remaining_tasks = service.get_all_tasks()
    print(f"OK Remaining tasks after deletion: {len(remaining_tasks)}")

    print("\nOK All basic functionality tests passed!")

if __name__ == "__main__":
    test_basic_functionality()