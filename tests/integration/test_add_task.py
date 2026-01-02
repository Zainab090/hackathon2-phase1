"""
Integration test for adding task functionality.
"""
from src.models.task_list import TaskList
from src.services.task_service import add_task


class TestAddTaskIntegration:
    """
    Integration test for adding task functionality.
    """
    
    def test_add_task_integration(self):
        """
        Test the complete flow of adding a task through the service layer.
        """
        # Arrange
        task_list = TaskList()
        
        # Act
        new_task = add_task(task_list, "Integration Test Task", "This is an integration test")
        
        # Assert
        assert new_task is not None
        assert new_task.id == 1
        assert new_task.title == "Integration Test Task"
        assert new_task.description == "This is an integration test"
        assert new_task.completed is False
        
        # Verify the task was added to the list
        all_tasks = task_list.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == 1
        assert all_tasks[0].title == "Integration Test Task"
    
    def test_add_task_validation_integration(self):
        """
        Test that validation works properly in the integration flow.
        """
        # Arrange
        task_list = TaskList()
        
        # Act & Assert - empty title should raise ValidationError
        try:
            add_task(task_list, "", "This should fail")
            assert False, "Expected ValidationError was not raised"
        except Exception as e:
            # Assuming ValidationError is properly raised from validation.py
            assert "title" in str(e).lower() or "empty" in str(e).lower()
        
        # Verify no task was added
        all_tasks = task_list.get_all_tasks()
        assert len(all_tasks) == 0
    
    def test_add_multiple_tasks_integration(self):
        """
        Test adding multiple tasks through the service layer.
        """
        # Arrange
        task_list = TaskList()
        
        # Act
        task1 = add_task(task_list, "First Task", "Description 1")
        task2 = add_task(task_list, "Second Task", "Description 2")
        task3 = add_task(task_list, "Third Task")
        
        # Assert
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        
        all_tasks = task_list.get_all_tasks()
        assert len(all_tasks) == 3
        
        # Verify each task has correct properties
        assert all_tasks[0].id == 1
        assert all_tasks[0].title == "First Task"
        assert all_tasks[0].description == "Description 1"
        
        assert all_tasks[1].id == 2
        assert all_tasks[1].title == "Second Task"
        assert all_tasks[1].description == "Description 2"
        
        assert all_tasks[2].id == 3
        assert all_tasks[2].title == "Third Task"
        assert all_tasks[2].description == ""