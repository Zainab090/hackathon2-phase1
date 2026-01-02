"""
Validation functions for task fields.
"""


def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate the title field of a task.
    
    Args:
        title (str): The title to validate
        
    Returns:
        tuple[bool, str]: (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Title cannot be empty"
    
    if len(title) > 200:
        return False, "Title cannot exceed 200 characters"
    
    return True, ""


def validate_description(description: str) -> tuple[bool, str]:
    """
    Validate the description field of a task.
    
    Args:
        description (str): The description to validate
        
    Returns:
        tuple[bool, str]: (is_valid, error_message)
    """
    if description is None:
        return True, ""
    
    if len(description) > 1000:
        return False, "Description cannot exceed 1000 characters"
    
    return True, ""


def validate_task_id(task_id: int) -> tuple[bool, str]:
    """
    Validate the ID field of a task.
    
    Args:
        task_id (int): The ID to validate
        
    Returns:
        tuple[bool, str]: (is_valid, error_message)
    """
    if not isinstance(task_id, int) or task_id <= 0:
        return False, "Task ID must be a positive integer"
    
    return True, ""