"""
Service layer for task operations.
"""
from typing import Optional
from ..models.task import Task
from ..models.task_list import TaskList
from ..models.validation import validate_title, validate_description
from ..utils.error_handler import ValidationError, InvalidTaskDataError


def add_task(task_list: TaskList, title: str, description: str = "") -> Task:
    """
    Service function to add a new task to the task list.
    
    Args:
        task_list (TaskList): The task list to add to
        title (str): Task title (required, non-empty)
        description (str): Task description (optional)
        
    Returns:
        Task: The newly created Task instance
        
    Raises:
        ValidationError: If the title or description is invalid
    """
    # Validate inputs
    is_valid, error_msg = validate_title(title)
    if not is_valid:
        raise ValidationError("title", error_msg)
    
    is_valid, error_msg = validate_description(description)
    if not is_valid:
        raise ValidationError("description", error_msg)
    
    # Add the task to the list
    return task_list.add_task(title, description)


def get_all_tasks(task_list: TaskList) -> list:
    """
    Service function to retrieve all tasks from the task list.
    
    Args:
        task_list (TaskList): The task list to retrieve from
        
    Returns:
        list: List of all Task instances
    """
    return task_list.get_all_tasks()


def get_task_by_id(task_list: TaskList, task_id: int) -> Optional[Task]:
    """
    Service function to retrieve a specific task by its ID.
    
    Args:
        task_list (TaskList): The task list to search in
        task_id (int): The ID of the task to retrieve
        
    Returns:
        Task: The Task instance if found, None otherwise
    """
    return task_list.get_task_by_id(task_id)


def update_task(task_list: TaskList, task_id: int, title: str = None, description: str = None) -> bool:
    """
    Service function to update an existing task.
    
    Args:
        task_list (TaskList): The task list containing the task
        task_id (int): The ID of the task to update
        title (str, optional): New title for the task
        description (str, optional): New description for the task
        
    Returns:
        bool: True if the task was updated, False if not found
        
    Raises:
        ValidationError: If the new title or description is invalid
    """
    # Validate inputs if provided
    if title is not None:
        is_valid, error_msg = validate_title(title)
        if not is_valid:
            raise ValidationError("title", error_msg)
    
    if description is not None:
        is_valid, error_msg = validate_description(description)
        if not is_valid:
            raise ValidationError("description", error_msg)
    
    return task_list.update_task(task_id, title, description)


def delete_task(task_list: TaskList, task_id: int) -> bool:
    """
    Service function to delete a task by its ID.
    
    Args:
        task_list (TaskList): The task list containing the task
        task_id (int): The ID of the task to delete
        
    Returns:
        bool: True if the task was deleted, False if not found
    """
    return task_list.delete_task(task_id)


def toggle_completion(task_list: TaskList, task_id: int) -> bool:
    """
    Service function to toggle the completion status of a task.
    
    Args:
        task_list (TaskList): The task list containing the task
        task_id (int): The ID of the task to toggle
        
    Returns:
        bool: True if the task status was toggled, False if not found
    """
    return task_list.toggle_completion(task_id)