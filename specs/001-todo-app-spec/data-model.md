# Data Model: Todo App Phase I

## Overview
This document defines the data model for the Todo App Phase I, including entity definitions, relationships, and validation rules. The model is designed to support evolution to persistent storage in future phases.

## Task Entity

### Attributes

| Attribute | Type | Required | Constraints | Description |
|-----------|------|----------|-------------|-------------|
| `id` | Integer | Yes | Unique, auto-increment, > 0 | Task identifier |
| `title` | String | Yes | 1-200 chars, non-empty after whitespace trim | Task title |
| `description` | String | No | 0-1000 chars after whitespace trim | Task description |
| `status` | String | Yes | Must be "pending" or "complete" | Completion status |
| `created_at` | datetime | Yes | Auto-generated on creation | Creation timestamp |
| `updated_at` | datetime | Yes | Auto-updated on modification | Last modification time |
| `completed_at` | datetime or None | No | Set when status changes to "complete" | Completion timestamp |

### Implementation

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    status: str = "pending"  # "pending" or "complete"
    created_at: datetime = None
    updated_at: datetime = None
    completed_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
        if self.status not in ["pending", "complete"]:
            raise ValueError("Status must be 'pending' or 'complete'")
        if self.title is None or len(self.title.strip()) == 0:
            raise ValueError("Title is required and cannot be empty after trimming")
        if len(self.title) > 200:
            raise ValueError("Title cannot exceed 200 characters")
        if self.description and len(self.description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")

    def mark_complete(self):
        """Mark task as complete and update timestamps"""
        self.status = "complete"
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()

    def mark_incomplete(self):
        """Mark task as incomplete and update timestamps"""
        self.status = "pending"
        self.completed_at = None
        self.updated_at = datetime.now()

    def update(self, title: str = None, description: str = None):
        """Update task attributes and update timestamp"""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        self.updated_at = datetime.now()
```

## Validation Rules

### Title Validation
- Must be 1-200 characters when trimmed of whitespace
- Cannot be empty after whitespace trimming
- Leading and trailing whitespace should be automatically trimmed

### Description Validation
- Optional field, can be None or empty string
- Maximum 1000 characters when provided
- Leading and trailing whitespace should be automatically trimmed when provided

### Status Validation
- Only two valid values: "pending" or "complete"
- Case-sensitive validation
- Default value is "pending" for new tasks

### Timestamp Rules
- `created_at`: Set automatically on task creation, never modified thereafter
- `updated_at`: Set on creation and updated on any modification
- `completed_at`: Set when status changes to "complete", cleared when status changes to "pending"

## State Transitions

### Status Transitions
```
"pending" → "complete" (when task is marked complete)
"complete" → "pending" (when task is marked incomplete)
```

### Transition Rules
- When status changes to "complete", `completed_at` is set to current datetime
- When status changes to "pending", `completed_at` is set to None
- All status changes update `updated_at` to current datetime

## In-Memory Storage Model

### Storage Structure
```python
# Internal storage using dictionary for O(1) access
tasks: dict[int, Task] = {}
next_id: int = 1
```

### Storage Operations
- **Create**: Add task to dictionary with auto-generated ID, increment next_id
- **Read**: Direct lookup by ID from dictionary
- **Update**: Direct modification of task in dictionary
- **Delete**: Remove task from dictionary by ID
- **List**: Return all values from dictionary

## Evolution Considerations

### Phase II (Web) Compatibility
- Data model designed to map directly to SQLModel or similar ORM
- Field types compatible with database schema design
- Validation rules align with typical database constraints

### API Endpoint Compatibility
- Entity structure supports direct serialization to JSON
- Field names and types compatible with REST API design
- Validation logic can be reused in API layer

### Future Enhancement Readiness
- Additional fields can be added without breaking existing functionality
- Status field designed to support additional states if needed
- Timestamps provide foundation for advanced features like audit trails