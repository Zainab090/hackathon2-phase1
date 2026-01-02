"""
Task model representing a single todo item.
"""

class Task:
    """
    Represents a single todo item with id, title, description, and completion status.
    """
    
    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Task title (required, non-empty)
            description (str): Task description (optional)
            completed (bool): Completion status (default False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self):
        """
        String representation of the task.
        
        Returns:
            str: Formatted string with task details
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"[{self.id}] {self.title} - {status}\n    Description: {self.description or 'None'}"

    def to_dict(self):
        """
        Convert the task to a dictionary representation.
        
        Returns:
            dict: Dictionary with task attributes
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        """
        Create a Task instance from a dictionary.
        
        Args:
            data (dict): Dictionary with task attributes
            
        Returns:
            Task: Task instance
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )