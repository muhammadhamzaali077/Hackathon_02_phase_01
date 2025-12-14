# Quickstart Guide: Todo App Phase I

## Overview
This guide provides instructions for setting up, running, and using the Todo App Phase I console application.

## Prerequisites
- Python 3.13 or higher
- UV package manager (if external dependencies are needed, though Phase I uses standard library only)

## Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Verify Python Version
```bash
python --version
# Should show Python 3.13 or higher
```

### 3. Install Dependencies (if any)
```bash
# For Phase I, only standard library is used, but if dependencies are added:
uv sync  # or uv pip install -r requirements.txt
```

## Running the Application

### Direct Execution
```bash
cd <repository-root>
python -m src.cli.app
```

### Alternative Execution
```bash
cd <repository-root>
python src/cli/app.py
```

## Using the Application

### Main Menu Options
Once the application starts, you'll see the main menu:

```
========================================
        TODO APP - Phase I
========================================

Current Tasks: [X]

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter choice (1-6): _
```

### Available Operations

#### 1. Add Task
- Select option 1 from the main menu
- Enter task title (1-200 characters)
- Optionally enter task description (0-1000 characters) or press Enter to skip
- Task will be created with unique ID and "pending" status

#### 2. View All Tasks
- Select option 2 from the main menu
- See formatted list of all tasks with ID, title, status, and timestamps
- Completed tasks will show completion time

#### 3. Update Task
- Select option 3 from the main menu
- Enter the ID of the task you want to update
- Choose whether to update title and/or description
- Updated fields must meet validation requirements

#### 4. Delete Task
- Select option 4 from the main menu
- Enter the ID of the task you want to delete
- Confirm deletion when prompted
- Task will be permanently removed

#### 5. Mark Complete/Incomplete
- Select option 5 from the main menu
- Enter the ID of the task you want to toggle
- Task status will switch between "pending" and "complete"
- Completion timestamp will be recorded when marked complete

#### 6. Exit
- Select option 6 from the main menu
- Application will terminate cleanly
- Note: All data is stored in memory and will be lost on exit

## Example Workflow

### Adding a New Task
```
Enter choice (1-6): 1
Enter task title: Buy groceries
Enter description (or press Enter to skip): Milk, eggs, bread
✓ Task created successfully! (ID: 1)
```

### Viewing Tasks
```
Enter choice (1-6): 2

ID: 1 | ☐ | Buy groceries
   Created: 2025-12-05 10:30 AM
   Description: Milk, eggs, bread
```

### Marking a Task Complete
```
Enter choice (1-6): 5
Enter task ID: 1
✓ Task marked as complete!
```

### Updating a Task
```
Enter choice (1-6): 3
Enter task ID: 1
Update title? (Y/N): N
Update description? (Y/N): Y
Enter new description: Milk, eggs, bread, fruits
✓ Task updated successfully!
```

## Error Handling

### Common Error Messages
- `✗ Error: Title cannot be empty` - Task title must be 1-200 characters
- `✗ Error: Task ID not found` - The specified task ID does not exist
- `✗ Error: Invalid input. Please try again.` - Input did not match expected format
- `✗ Error: Title too long (max 200 characters)` - Title exceeds length limit

### Input Validation
- Task titles: 1-200 characters (after whitespace trimming)
- Task descriptions: 0-1000 characters (after whitespace trimming)
- Task IDs: Must correspond to existing tasks
- Menu choices: Must be integers 1-6

## Data Persistence Note
⚠️ **Important**: This is an in-memory application. All data is lost when the application exits. This is intentional for Phase I and will be addressed in Phase II with persistent storage.

## Troubleshooting

### Application Won't Start
- Verify Python 3.13+ is installed
- Check that all required files are present in the src directory
- Ensure you're running from the repository root directory

### Unexpected Errors
- If you encounter any crashes or unexpected behavior, please report them
- The application should handle all user input gracefully without crashing
- Invalid inputs should result in error messages, not application termination