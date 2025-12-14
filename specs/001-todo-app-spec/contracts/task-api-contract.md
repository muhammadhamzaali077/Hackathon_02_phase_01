# API Contract: Task Management

## Overview
This contract defines the API endpoints that correspond to the CLI operations in Todo App Phase I. Though Phase I is console-only, these contracts represent how the functionality would map to API endpoints in future phases.

## Base URL
`http://localhost:8000/api/v1` (for future web phase)

## Common Headers
- `Content-Type: application/json`
- `Accept: application/json`

## Common Error Responses
All endpoints may return:
- `400 Bad Request` - Invalid input data
- `404 Not Found` - Resource not found (for ID-based operations)
- `500 Internal Server Error` - Unexpected server error

## Endpoints

### Create Task
```
POST /tasks
```

#### Request Body
```json
{
  "title": "string (1-200 chars)",
  "description": "string (0-1000 chars, optional)"
}
```

#### Response (201 Created)
```json
{
  "id": 1,
  "title": "string",
  "description": "string or null",
  "status": "pending",
  "created_at": "2025-12-05T10:30:00Z",
  "updated_at": "2025-12-05T10:30:00Z",
  "completed_at": null
}
```

#### Validation
- Title is required and 1-200 characters
- Description is optional and 0-1000 characters
- Status defaults to "pending"

### Get All Tasks
```
GET /tasks
```

#### Query Parameters
- `status` (optional): Filter by status ("pending", "complete", or "all")

#### Response (200 OK)
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "string",
      "description": "string or null",
      "status": "pending",
      "created_at": "2025-12-05T10:30:00Z",
      "updated_at": "2025-12-05T10:30:00Z",
      "completed_at": null
    }
  ],
  "total": 1
}
```

### Get Task by ID
```
GET /tasks/{id}
```

#### Path Parameters
- `id`: Task ID (integer)

#### Response (200 OK)
```json
{
  "id": 1,
  "title": "string",
  "description": "string or null",
  "status": "pending",
  "created_at": "2025-12-05T10:30:00Z",
  "updated_at": "2025-12-05T10:30:00Z",
  "completed_at": null
}
```

### Update Task
```
PUT /tasks/{id}
```

#### Path Parameters
- `id`: Task ID (integer)

#### Request Body
```json
{
  "title": "string (1-200 chars, optional)",
  "description": "string (0-1000 chars, optional)"
}
```

#### Response (200 OK)
```json
{
  "id": 1,
  "title": "string",
  "description": "string or null",
  "status": "pending",
  "created_at": "2025-12-05T10:30:00Z",
  "updated_at": "2025-12-05T10:35:00Z",
  "completed_at": null
}
```

### Delete Task
```
DELETE /tasks/{id}
```

#### Path Parameters
- `id`: Task ID (integer)

#### Response (204 No Content)
No response body on successful deletion.

### Update Task Status
```
PATCH /tasks/{id}/status
```

#### Path Parameters
- `id`: Task ID (integer)

#### Request Body
```json
{
  "status": "complete"  // or "pending"
}
```

#### Response (200 OK)
```json
{
  "id": 1,
  "title": "string",
  "description": "string or null",
  "status": "complete",
  "created_at": "2025-12-05T10:30:00Z",
  "updated_at": "2025-12-05T10:40:00Z",
  "completed_at": "2025-12-05T10:40:00Z"  // or null if status is "pending"
}
```

## Data Validation Rules

### Task Creation/Update
- `title`: Required string, 1-200 characters, trimmed of whitespace
- `description`: Optional string, 0-1000 characters, trimmed of whitespace if provided
- `status`: Must be "pending" or "complete"

### ID Validation
- Task IDs must be positive integers
- Non-existent IDs return 404 Not Found

## Error Response Format
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": "Additional error details if applicable"
  }
}
```

## Example Error Responses

### Validation Error (400)
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": {
      "title": "Title must be between 1 and 200 characters"
    }
  }
}
```

### Not Found Error (404)
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Task with ID 999 not found"
  }
}
```