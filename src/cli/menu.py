"""
CLI menu for the Todo App Phase I.

This module implements the command-line interface for the todo application,
including the main menu and all user interaction flows.
"""

from typing import Optional
from src.services.task_service import TaskService


class Menu:
    """
    Menu class for handling CLI interactions.

    Provides methods for all user-facing operations in the todo app.
    """

    def __init__(self, task_service: TaskService):
        """
        Initialize the menu with a task service.

        Args:
            task_service: The service to handle task operations
        """
        self.task_service = task_service

    def display_main_menu(self) -> None:
        """Display the main menu with all available options."""
        print("\n" + "="*40)
        print("        TODO APP - Phase I")
        print("="*40)
        print(f"\nCurrent Tasks: {self.task_service.get_task_count()}")
        print("\n1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("\nEnter choice (1-6): ", end="")

    def get_user_choice(self) -> int:
        """
        Get and validate user's menu choice.

        Returns:
            The validated menu choice (1-6), or -1 if invalid input
        """
        try:
            choice = input().strip()
            choice_num = int(choice)
            if 1 <= choice_num <= 6:
                return choice_num
            else:
                print("✗ Error: Invalid input. Please enter a number between 1 and 6.")
                return -1
        except ValueError:
            print("✗ Error: Invalid input. Please enter a number between 1 and 6.")
            return -1

    def add_task(self) -> None:
        """Handle the add task workflow."""
        print("\nEnter task title: ", end="")
        title = input()

        print("Enter description (or press Enter to skip): ", end="")
        description_input = input()
        description = description_input if description_input.strip() else None

        try:
            task = self.task_service.create_task(title, description)
            print(f"✓ Task created successfully! (ID: {task.id})")
        except ValueError as e:
            print(f"✗ Error: {str(e)}")
        except Exception as e:
            print(f"✗ Error: An unexpected error occurred: {str(e)}")

    def view_tasks(self) -> None:
        """Display all tasks in a formatted list."""
        try:
            tasks = self.task_service.get_all_tasks()

            if not tasks:
                print("\nNo tasks found.")
                return

            print()
            for task in tasks:
                status_symbol = "✓" if task.status == "complete" else "☐"
                print(f"ID: {task.id} | {status_symbol} | {task.title}")

                # Format the created date
                created_str = task.created_at.strftime("%Y-%m-%d %I:%M %p") if task.created_at else "Unknown"
                print(f"   Created: {created_str}")

                if task.description:
                    print(f"   Description: {task.description}")

                if task.completed_at:
                    completed_str = task.completed_at.strftime("%Y-%m-%d %I:%M %p") if task.completed_at else "Unknown"
                    print(f"   Completed: {completed_str}")
                print()
        except Exception as e:
            print(f"✗ Error: An unexpected error occurred while viewing tasks: {str(e)}")

    def update_task(self) -> None:
        """Handle the update task workflow."""
        print("\nEnter task ID: ", end="")
        try:
            task_id_str = input().strip()
            task_id = int(task_id_str)
        except ValueError:
            print("✗ Error: Invalid task ID. Please enter a number.")
            return

        try:
            # Check if task exists
            existing_task = self.task_service.get_task_by_id(task_id)
            if existing_task is None:
                print("✗ Error: Task ID not found")
                return

            print(f"Current task: {existing_task.title}")
            if existing_task.description:
                print(f"Current description: {existing_task.description}")

            # Ask what to update
            print("Update title? (Y/N): ", end="")
            update_title = input().strip().upper() == 'Y'

            title = None
            if update_title:
                print("Enter new title: ", end="")
                title = input()

            print("Update description? (Y/N): ", end="")
            update_description = input().strip().upper() == 'Y'

            description = None
            if update_description:
                print("Enter new description: ", end="")
                description_input = input()
                description = description_input if description_input.strip() else None

            updated_task = self.task_service.update_task(task_id, title, description)
            if updated_task:
                print("✓ Task updated successfully!")
            else:
                print("✗ Error: Task could not be updated")
        except ValueError as e:
            print(f"✗ Error: {str(e)}")
        except Exception as e:
            print(f"✗ Error: An unexpected error occurred: {str(e)}")

    def delete_task(self) -> None:
        """Handle the delete task workflow."""
        print("\nEnter task ID: ", end="")
        try:
            task_id_str = input().strip()
            task_id = int(task_id_str)
        except ValueError:
            print("✗ Error: Invalid task ID. Please enter a number.")
            return

        try:
            # Check if task exists
            existing_task = self.task_service.get_task_by_id(task_id)
            if existing_task is None:
                print("✗ Error: Task ID not found")
                return

            print(f"Task to delete: {existing_task.title}")
            if existing_task.description:
                print(f"Description: {existing_task.description}")

            print("Confirm deletion? (Y/N): ", end="")
            confirmation = input().strip().upper()

            if confirmation == 'Y':
                success = self.task_service.delete_task(task_id)
                if success:
                    print("✓ Task deleted successfully!")
                else:
                    print("✗ Error: Task could not be deleted")
            else:
                print("Deletion cancelled.")
        except Exception as e:
            print(f"✗ Error: An unexpected error occurred: {str(e)}")

    def toggle_task_status(self) -> None:
        """Handle the toggle task status workflow."""
        print("\nEnter task ID: ", end="")
        try:
            task_id_str = input().strip()
            task_id = int(task_id_str)
        except ValueError:
            print("✗ Error: Invalid task ID. Please enter a number.")
            return

        try:
            # Check if task exists
            existing_task = self.task_service.get_task_by_id(task_id)
            if existing_task is None:
                print("✗ Error: Task ID not found")
                return

            print(f"Current status: {existing_task.status}")

            toggled_task = self.task_service.toggle_task_status(task_id)
            if toggled_task:
                status_msg = "complete" if toggled_task.status == "complete" else "incomplete"
                print(f"✓ Task marked as {status_msg}!")
            else:
                print("✗ Error: Task status could not be updated")
        except Exception as e:
            print(f"✗ Error: An unexpected error occurred: {str(e)}")

    def exit_app(self) -> None:
        """Handle the exit workflow."""
        print("Goodbye! 👋")