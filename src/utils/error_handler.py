"""
Error handling utilities for the console todo application.
"""


class TaskNotFoundError(Exception):
    """
    Exception raised when a task with a given ID is not found.
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskDataError(Exception):
    """
    Exception raised when task data is invalid.
    """
    def __init__(self, message: str):
        super().__init__(message)


class ValidationError(Exception):
    """
    Exception raised when validation fails.
    """
    def __init__(self, field: str, message: str):
        self.field = field
        super().__init__(f"Validation error for {field}: {message}")


def handle_error(error: Exception) -> str:
    """
    Format an error message for display to the user.
    
    Args:
        error (Exception): The error to handle
        
    Returns:
        str: Formatted error message
    """
    if isinstance(error, TaskNotFoundError):
        return f"Error: {str(error)}"
    elif isinstance(error, ValidationError):
        return f"Validation Error: {str(error)}"
    elif isinstance(error, InvalidTaskDataError):
        return f"Data Error: {str(error)}"
    else:
        return f"An unexpected error occurred: {str(error)}"