# Todo App Phase I

An in-memory Python console application for task management with basic CRUD functionality.

## Features

- Add, view, update, and delete tasks
- Mark tasks as complete/incomplete
- Console-based user interface
- In-memory storage (data is lost on exit)
- Input validation and error handling

## Requirements

- Python 3.13 or higher
- pip (for dependency management)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies:
   ```bash
   pip install -e .
   # Or if using uv:
   uv sync
   ```

## Usage

Run the application:
```bash
python -m src.cli.app
```

Or directly:
```bash
python src/cli/app.py
```

## User Interface

The application presents a menu with the following options:

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

### Adding a Task
- Enter a title (1-200 characters)
- Optionally enter a description (up to 1000 characters)

### Viewing Tasks
- Displays all tasks with ID, status, title, creation date, and description
- Shows completion date for completed tasks

### Updating a Task
- Enter the task ID
- Choose whether to update the title and/or description
- Enter new values when prompted

### Deleting a Task
- Enter the task ID
- Confirm deletion when prompted

### Marking Complete/Incomplete
- Enter the task ID
- Toggles the task's completion status

## Architecture

### Project Structure
```
src/
├── models/
│   └── task.py          # Task data model
├── services/
│   └── task_service.py  # Business logic
├── cli/
│   ├── __init__.py
│   ├── menu.py          # CLI interface
│   └── app.py           # Application entry point
└── lib/
    └── validators.py    # Validation utilities
tests/
├── unit/
│   ├── models/
│   ├── services/
│   └── lib/
├── integration/
└── contract/
```

### Data Model
- **Task**: Represents a single todo item with attributes:
  - `id`: Unique identifier
  - `title`: Task title (required, 1-200 chars)
  - `description`: Task description (optional, 0-1000 chars)
  - `status`: "pending" or "complete"
  - `created_at`: Creation timestamp
  - `updated_at`: Last modification timestamp
  - `completed_at`: Completion timestamp (when status is "complete")

## Testing

Run all tests:
```bash
pytest
```

Run specific test files:
```bash
pytest tests/unit/
pytest tests/integration/
```

## Development

This project follows a spec-driven development approach:

1. Specifications are defined in `specs/`
2. Code is generated based on specifications
3. All functionality is validated against original requirements

## Constraints

- **In-Memory Only**: Data is stored in memory and lost when the application exits
- **Single User**: Console application for individual use
- **Synchronous Operations**: All operations are synchronous
- **Standard Library**: Prefer built-in Python libraries over external dependencies

## Future Phases

This is Phase I of a 5-phase evolution:
1. Phase I: In-Memory Python Console App (current)
2. Phase II: Full-Stack Web Application
3. Phase III: AI Chatbot Integration
4. Phase IV: Local Kubernetes Deployment
5. Phase V: Cloud Deployment

The architecture is designed to facilitate evolution to future phases.

## License

[License information would go here]