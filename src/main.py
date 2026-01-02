"""
Main application entry point for the console todo application.
"""
from .models.task_list import TaskList
from .cli.menu import Menu


def main():
    """
    Main function to run the console todo application.
    """
    print("Welcome to the Console Todo Application!")
    print("Loading application...")
    
    # Initialize the task list
    task_list = TaskList()
    
    # Initialize and run the menu
    menu = Menu(task_list)
    menu.run()


if __name__ == "__main__":
    main()