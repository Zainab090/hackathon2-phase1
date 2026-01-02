# Console Interface Contract: Todo App

## Overview
This document defines the interface contract for the console-based todo application, specifying the user interactions, input/output formats, and behavior expectations.

## Main Menu Interface

### Input Format
- Single numeric character (1-6) followed by Enter key
- Any other input results in error message and menu re-display

### Output Format
- Clear, readable menu options displayed with numeric prefixes
- Consistent formatting with blank lines separating sections

### Menu Options
1. "Add Task" - Prompts for task details
2. "View All Tasks" - Displays all tasks in the system
3. "Update Task" - Prompts for task ID and new details
4. "Delete Task" - Prompts for task ID to delete
5. "Toggle Completion" - Prompts for task ID to toggle
6. "Exit" - Terminates the application

## Operation Contracts

### Add Task
- **Input**: Title (required), Description (optional)
- **Success Output**: Confirmation message with task ID
- **Error Output**: Error message if title is empty
- **Validation**: Title must be non-empty, max 200 chars; description max 1000 chars

### View All Tasks
- **Input**: None
- **Success Output**: List of all tasks with ID, title, description, and completion status
- **Error Output**: "No tasks found" if list is empty

### Update Task
- **Input**: Task ID, new title (optional), new description (optional)
- **Success Output**: Confirmation message
- **Error Output**: Error message if task ID doesn't exist or title is empty
- **Validation**: Task ID must exist; if title provided, must be non-empty

### Delete Task
- **Input**: Task ID
- **Success Output**: Confirmation message
- **Error Output**: Error message if task ID doesn't exist
- **Validation**: Task ID must exist

### Toggle Completion
- **Input**: Task ID
- **Success Output**: Confirmation message
- **Error Output**: Error message if task ID doesn't exist
- **Validation**: Task ID must exist

### Exit
- **Input**: None
- **Success Output**: Goodbye message
- **Behavior**: Application terminates gracefully

## Error Handling Contract
- All error messages are clear and actionable
- Errors do not crash the application
- After error, user returns to main menu
- Invalid menu selections result in error message and menu re-display

## Data Format Contract
- Task ID: Integer, auto-incremented
- Title: String, 1-200 characters, required
- Description: String, 0-1000 characters, optional
- Completion: Boolean, displayed as "Complete" or "Incomplete"