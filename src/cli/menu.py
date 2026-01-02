"""
Menu interface for the console todo application.
"""
from typing import Callable
from ..models.task_list import TaskList
from ..services.task_service import add_task, get_all_tasks, update_task, delete_task, toggle_completion
from .input_handler import get_task_input, get_task_id_input, get_update_input
from .message_handler import display_success, display_error, display_tasks
from .display_formatter import format_task_list, format_menu


class Menu:
    """
    Menu interface for the console todo application.
    """
    
    def __init__(self, task_list: TaskList):
        """
        Initialize the menu with a task list.
        
        Args:
            task_list (TaskList): The task list to operate on
        """
        self.task_list = task_list
        self.running = True
        self.options = {
            "1": ("Add Task", self._add_task),
            "2": ("View All Tasks", self._view_tasks),
            "3": ("Update Task", self._update_task),
            "4": ("Delete Task", self._delete_task),
            "5": ("Toggle Completion", self._toggle_completion),
            "6": ("Exit", self._exit)
        }
    
    def run(self):
        """
        Run the main menu loop.
        """
        while self.running:
            self._display_menu()
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice in self.options:
                action_name, action_func = self.options[choice]
                try:
                    action_func()
                except Exception as e:
                    display_error(f"An error occurred: {str(e)}")
            else:
                display_error("Invalid choice. Please enter a number between 1 and 6.")
    
    def _display_menu(self):
        """
        Display the main menu options.
        """
        print(format_menu())
    
    def _add_task(self):
        """
        Handle the add task menu option.
        """
        try:
            title, description = get_task_input()
            new_task = add_task(self.task_list, title, description)
            display_success(f"Task added successfully with ID: {new_task.id}")
        except Exception as e:
            display_error(f"Failed to add task: {str(e)}")
    
    def _view_tasks(self):
        """
        Handle the view all tasks menu option.
        """
        try:
            tasks = get_all_tasks(self.task_list)
            if tasks:
                formatted_tasks = format_task_list(tasks)
                display_tasks(formatted_tasks)
            else:
                display_success("No tasks found.")
        except Exception as e:
            display_error(f"Failed to retrieve tasks: {str(e)}")
    
    def _update_task(self):
        """
        Handle the update task menu option.
        """
        try:
            task_id = get_task_id_input("Enter the task ID to update: ")
            task = self.task_list.get_task_by_id(task_id)
            if not task:
                display_error(f"Task with ID {task_id} not found.")
                return
            
            new_title, new_description = get_update_input(task)
            if update_task(self.task_list, task_id, new_title, new_description):
                display_success(f"Task {task_id} updated successfully.")
            else:
                display_error(f"Failed to update task {task_id}.")
        except Exception as e:
            display_error(f"Failed to update task: {str(e)}")
    
    def _delete_task(self):
        """
        Handle the delete task menu option.
        """
        try:
            task_id = get_task_id_input("Enter the task ID to delete: ")
            if delete_task(self.task_list, task_id):
                display_success(f"Task {task_id} deleted successfully.")
            else:
                display_error(f"Task with ID {task_id} not found.")
        except Exception as e:
            display_error(f"Failed to delete task: {str(e)}")
    
    def _toggle_completion(self):
        """
        Handle the toggle completion menu option.
        """
        try:
            task_id = get_task_id_input("Enter the task ID to toggle completion: ")
            if toggle_completion(self.task_list, task_id):
                task = self.task_list.get_task_by_id(task_id)
                status = "completed" if task.completed else "incomplete"
                display_success(f"Task {task_id} marked as {status}.")
            else:
                display_error(f"Task with ID {task_id} not found.")
        except Exception as e:
            display_error(f"Failed to toggle task completion: {str(e)}")
    
    def _exit(self):
        """
        Handle the exit menu option.
        """
        print("\nThank you for using the Console Todo Application!")
        print("Goodbye!")
        self.running = False