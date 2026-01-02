"""
Message handling for the console todo application.
"""
from typing import List
from ..models.task import Task


def display_success(message: str):
    """
    Display a success message to the user.
    
    Args:
        message (str): The success message to display
    """
    print(f"\n✅ {message}")


def display_error(message: str):
    """
    Display an error message to the user.
    
    Args:
        message (str): The error message to display
    """
    print(f"\n❌ {message}")


def display_tasks(tasks: List[str]):
    """
    Display a list of tasks to the user.
    
    Args:
        tasks (List[str]): List of formatted task strings to display
    """
    if not tasks:
        print("\nNo tasks to display.")
        return
    
    print("\n📋 Your Tasks:")
    print("-" * 50)
    for task_str in tasks:
        print(task_str)
        print("-" * 50)


def display_welcome():
    """
    Display the welcome message to the user.
    """
    print("Welcome to the Console Todo Application!")
    print("Loading application...")


def display_goodbye():
    """
    Display the goodbye message to the user.
    """
    print("\nThank you for using the Console Todo Application!")
    print("Goodbye!")