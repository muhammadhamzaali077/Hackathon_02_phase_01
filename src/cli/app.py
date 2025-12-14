"""
Main application entry point for the Todo App Phase I.

This module implements the main application loop that orchestrates
the CLI interface and task service interactions.
"""

from src.cli.menu import Menu
from src.services.task_service import TaskService


class TodoApp:
    """
    Main application class for the Todo App Phase I.

    Orchestrates the CLI interface and task service interactions.
    """

    def __init__(self) -> None:
        """Initialize the application with required services."""
        self.task_service = TaskService()
        self.menu = Menu(self.task_service)

    def run(self) -> None:
        """
        Run the main application loop.

        Continuously displays the menu and processes user choices until exit.
        """
        print("Welcome to Todo App Phase I!")

        while True:
            self.menu.display_main_menu()
            choice = self.menu.get_user_choice()

            if choice == -1:
                # Invalid input, continue to next iteration
                continue

            if choice == 1:
                self.menu.add_task()
            elif choice == 2:
                self.menu.view_tasks()
            elif choice == 3:
                self.menu.update_task()
            elif choice == 4:
                self.menu.delete_task()
            elif choice == 5:
                self.menu.toggle_task_status()
            elif choice == 6:
                self.menu.exit_app()
                break

            # Add a pause to let user see the result before showing menu again
            if choice != 6:  # Don't pause on exit
                input("\nPress Enter to continue...")


def main() -> None:
    """
    Main entry point for the application.

    Creates and runs the TodoApp instance.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()