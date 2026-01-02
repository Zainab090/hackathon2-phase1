"""
Display formatting for the console todo application.
"""
from typing import List
from ..models.task import Task


def format_task(task: Task) -> str:
    """
    Format a single task for display.
    
    Args:
        task (Task): The task to format
        
    Returns:
        str: Formatted string representation of the task
    """
    status = "✅ Complete" if task.completed else "❌ Incomplete"
    description = task.description if task.description else "No description"
    
    return f"[{task.id}] {task.title}\n    Status: {status}\n    Description: {description}"


def format_task_list(tasks: List[Task]) -> List[str]:
    """
    Format a list of tasks for display.
    
    Args:
        tasks (List[Task]): List of tasks to format
        
    Returns:
        List[str]: List of formatted task strings
    """
    return [format_task(task) for task in tasks]


def format_menu() -> str:
    """
    Format the main menu for display.
    
    Returns:
        str: Formatted menu string
    """
    menu = """
========================================
         CONSOLE TODO APPLICATION
========================================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Completion
6. Exit
========================================
"""
    return menu