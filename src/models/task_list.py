"""
TaskList model representing a collection of tasks stored in memory.
"""
from typing import List, Optional
from .task import Task


class TaskList:
    """
    Represents an in-memory collection of Task entities with operations for CRUD functionality.
    """
    
    def __init__(self):
        """
        Initialize an empty TaskList with an auto-incrementing ID counter.
        """
        self.tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the list with auto-generated ID and default completion status.
        
        Args:
            title (str): Task title (required, non-empty)
            description (str): Task description (optional)
            
        Returns:
            Task: The newly created Task instance
        """
        new_task = Task(
            task_id=self._next_id,
            title=title,
            description=description,
            completed=False
        )
        self.tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the list.
        
        Returns:
            List[Task]: List of all Task instances
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task: The Task instance if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Update an existing task by its ID with new title and/or description.
        
        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            
        Returns:
            bool: True if the task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the list by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task by its ID.
        
        Args:
            task_id (int): The ID of the task to toggle
            
        Returns:
            bool: True if the task status was toggled, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.
        
        Returns:
            int: The next available task ID
        """
        return self._next_id