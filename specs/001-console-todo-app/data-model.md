# Data Model: Console Todo App

## Task Entity

**Name**: Task

**Fields**:
- `id`: Integer (auto-incremented, unique identifier)
- `title`: String (required, non-empty, max 200 characters)
- `description`: String (optional, max 1000 characters)
- `completed`: Boolean (default false)

**Validation Rules**:
- `id` must be unique and auto-incremented
- `title` must be non-empty and not exceed 200 characters
- `description` is optional and must not exceed 1000 characters if provided
- `completed` must be a boolean value (default false)

**State Transitions**:
- A task can transition from incomplete (completed = false) to complete (completed = true) via toggle completion
- A task can transition from complete (completed = true) to incomplete (completed = false) via toggle completion

## Task Collection

**Name**: TaskList

**Structure**: In-memory list/array of Task entities

**Operations**:
- Add: Append a new Task to the list
- Read: Retrieve all Tasks or a specific Task by ID
- Update: Modify an existing Task by ID
- Delete: Remove a Task from the list by ID
- Toggle: Change the completion status of a Task by ID