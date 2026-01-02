"""
Unit tests for the TaskList model.
"""
from src.models.task_list import TaskList


class TestTaskList:
    """
    Unit tests for the TaskList model.
    """
    
    def test_initialization(self):
        """
        Test initializing an empty TaskList.
        """
        task_list = TaskList()
        
        assert len(task_list.get_all_tasks()) == 0
        assert task_list.get_next_id() == 1
    
    def test_add_task(self):
        """
        Test adding a task to the TaskList.
        """
        task_list = TaskList()
        task = task_list.add_task("Test Task", "Test Description")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
        assert len(task_list.get_all_tasks()) == 1
    
    def test_get_all_tasks(self):
        """
        Test retrieving all tasks from the TaskList.
        """
        task_list = TaskList()
        task_list.add_task("Task 1", "Description 1")
        task_list.add_task("Task 2", "Description 2")
        
        tasks = task_list.get_all_tasks()
        
        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
    
    def test_get_task_by_id(self):
        """
        Test retrieving a specific task by its ID.
        """
        task_list = TaskList()
        task1 = task_list.add_task("Task 1", "Description 1")
        task2 = task_list.add_task("Task 2", "Description 2")
        
        found_task = task_list.get_task_by_id(task1.id)
        assert found_task is not None
        assert found_task.id == task1.id
        assert found_task.title == "Task 1"
        
        found_task = task_list.get_task_by_id(task2.id)
        assert found_task is not None
        assert found_task.id == task2.id
        assert found_task.title == "Task 2"
        
        not_found_task = task_list.get_task_by_id(999)
        assert not_found_task is None
    
    def test_update_task(self):
        """
        Test updating an existing task in the TaskList.
        """
        task_list = TaskList()
        task = task_list.add_task("Old Title", "Old Description")
        
        result = task_list.update_task(task.id, "New Title", "New Description")
        
        assert result is True
        updated_task = task_list.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
    
    def test_update_task_partial(self):
        """
        Test updating only the title of a task.
        """
        task_list = TaskList()
        task = task_list.add_task("Old Title", "Old Description")
        
        result = task_list.update_task(task.id, title="New Title")
        
        assert result is True
        updated_task = task_list.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Old Description"  # Should remain unchanged
    
    def test_update_task_not_found(self):
        """
        Test updating a task that doesn't exist.
        """
        task_list = TaskList()
        
        result = task_list.update_task(999, "New Title", "New Description")
        
        assert result is False
    
    def test_delete_task(self):
        """
        Test deleting a task from the TaskList.
        """
        task_list = TaskList()
        task = task_list.add_task("Task to Delete", "Description")
        
        result = task_list.delete_task(task.id)
        
        assert result is True
        assert task_list.get_task_by_id(task.id) is None
        assert len(task_list.get_all_tasks()) == 0
    
    def test_delete_task_not_found(self):
        """
        Test deleting a task that doesn't exist.
        """
        task_list = TaskList()
        
        result = task_list.delete_task(999)
        
        assert result is False
    
    def test_toggle_completion(self):
        """
        Test toggling the completion status of a task.
        """
        task_list = TaskList()
        task = task_list.add_task("Test Task", "Description")
        
        # Initially should be False
        assert task.completed is False
        
        # Toggle to True
        result = task_list.toggle_completion(task.id)
        assert result is True
        assert task.completed is True
        
        # Toggle back to False
        result = task_list.toggle_completion(task.id)
        assert result is True
        assert task.completed is False
    
    def test_toggle_completion_not_found(self):
        """
        Test toggling completion for a task that doesn't exist.
        """
        task_list = TaskList()
        
        result = task_list.toggle_completion(999)
        
        assert result is False
    
    def test_auto_increment_id(self):
        """
        Test that task IDs are auto-incremented correctly.
        """
        task_list = TaskList()
        task1 = task_list.add_task("Task 1", "Description 1")
        task2 = task_list.add_task("Task 2", "Description 2")
        task3 = task_list.add_task("Task 3", "Description 3")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert task_list.get_next_id() == 4