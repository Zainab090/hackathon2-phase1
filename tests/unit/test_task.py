"""
Unit tests for the Task model.
"""
import pytest
from src.models.task import Task


class TestTask:
    """
    Unit tests for the Task model.
    """
    
    def test_task_creation(self):
        """
        Test creating a Task instance with valid parameters.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=False)
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
    
    def test_task_creation_defaults(self):
        """
        Test creating a Task instance with default parameters.
        """
        task = Task(task_id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
    
    def test_task_str_representation(self):
        """
        Test the string representation of a Task instance.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=True)
        expected_str = "[1] Test Task - Complete\n    Description: Test Description"
        
        assert str(task) == expected_str
    
    def test_task_str_representation_no_description(self):
        """
        Test the string representation of a Task instance with no description.
        """
        task = Task(task_id=1, title="Test Task", completed=False)
        expected_str = "[1] Test Task - Incomplete\n    Description: None"
        
        assert str(task) == expected_str
    
    def test_task_to_dict(self):
        """
        Test converting a Task instance to a dictionary.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=True)
        expected_dict = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "completed": True
        }
        
        assert task.to_dict() == expected_dict
    
    def test_task_from_dict(self):
        """
        Test creating a Task instance from a dictionary.
        """
        data = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "completed": True
        }
        task = Task.from_dict(data)
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is True