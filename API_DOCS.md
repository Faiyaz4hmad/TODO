# Todo List API Documentation

This guide covers the RESTful API endpoints for the Task Manager application. All responses are returned in JSON format, and we use standard HTTP methods for all operations.

**Base URL**: `http://localhost:8000/api/tasks/`

---

## Available Endpoints

### 1. Fetch All Tasks
Returns a comprehensive list of every task currently in the system.

- **Endpoint**: `GET /api/tasks/`
- **Authentication**: None required.
- **Success Response**: 
  - Status: `200 OK`
  - Body: A JSON object containing a `tasks` array.

```json
{
    "tasks": [
        {
            "id": 1,
            "title": "Finish the documentation",
            "description": "Ensure the API guide is easy to follow.",
            "due_date": "2024-12-31",
            "status": "in_progress"
        }
    ]
}
```

---

### 2. Create a New Task
Adds a new entry to our task list.

- **Endpoint**: `POST /api/tasks/`
- **Headers**: `Content-Type: application/json`
- **Required Fields**: `title`
- **Optional Fields**: `description`, `due_date` (YYYY-MM-DD), `status` (pending, in_progress, completed)

```json
{
    "title": "Review PRs",
    "description": "Check the latest submissions.",
    "status": "pending"
}
```

**Status Codes**:
- `201 Created`: Everything worked, and the task is saved.
- `400 Bad Request`: Usually means the title is missing or the status value is invalid.

---

### 3. Get Details for a Specific Task
Retrieve all information for a single task using its unique ID.

- **Endpoint**: `GET /api/tasks/{id}/`
- **Success Response**: `200 OK`
- **Error Response**: `404 Not Found` if the ID doesn't exist.

---

### 4. Update an Existing Task
Modify one or more fields of a specific task.

- **Endpoint**: `PUT /api/tasks/{id}/`
- **Request Body**: Send only the fields you want to change (title, description, due_date, status).

```json
{
    "status": "completed"
}
```

---

### 5. Delete a Task
Permanently remove a task from the database.

- **Endpoint**: `DELETE /api/tasks/{id}/`
- **Success Response**: `200 OK` with a confirmation message.

---

## Helpful Tips

### Status Values
We support three status types:
1. `pending`: Initial state.
2. `in_progress`: Task is currently being handled.
3. `completed`: Work is finished.

### Error Messages
If something goes wrong (like a 400 or 404 error), the API will return a descriptive error message to help you troubleshoot:

```json
{
    "error": "Task not found"
}
```

### Date Formats
Please ensure all dates are provided in the `YYYY-MM-DD` format to avoid processing errors.

