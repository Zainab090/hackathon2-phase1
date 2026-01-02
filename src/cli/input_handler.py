"""
Input handling for the console todo application.
"""
from typing import Tuple, Optional
from ..models.task import Task


def get_task_input() -> Tuple[str, str]:
    """
    Get task input from the user.
    
    Returns:
        Tuple[str, str]: (title, description)
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    
    description_input = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else ""
    
    return title, description


def get_task_id_input(prompt: str) -> int:
    """
    Get a task ID input from the user.
    
    Args:
        prompt (str): The prompt to display to the user
        
    Returns:
        int: The task ID entered by the user
    """
    while True:
        try:
            task_id_str = input(prompt).strip()
            task_id = int(task_id_str)
            if task_id <= 0:
                print("Task ID must be a positive integer. Please try again.")
                continue
            return task_id
        except ValueError:
            print("Invalid input. Please enter a valid integer for the task ID.")


def get_update_input(task: Task) -> Tuple[Optional[str], Optional[str]]:
    """
    Get update input from the user for a specific task.
    
    Args:
        task (Task): The task being updated
        
    Returns:
        Tuple[Optional[str], Optional[str]]: (new_title, new_description) - None if not updating that field
    """
    print(f"\n--- Update Task {task.id} ---")
    print(f"Current title: {task.title}")
    print(f"Current description: {task.description}")
    print(f"Current status: {'Complete' if task.completed else 'Incomplete'}")
    
    new_title_input = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
    new_title = new_title_input if new_title_input else None  # None means don't update
    
    new_description_input = input(f"Enter new description (or press Enter to keep '{task.description}'): ").strip()
    new_description = new_description_input if new_description_input != task.description else None  # None means don't update
    
    # Special case: if user enters empty string explicitly, we want to update to empty
    if new_description_input == "":
        new_description = ""
    
    return new_title, new_description


def get_menu_choice() -> str:
    """
    Get a menu choice from the user.
    
    Returns:
        str: The menu choice entered by the user
    """
    return input("Enter your choice (1-6): ").strip()