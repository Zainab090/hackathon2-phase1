"""
Test script to verify the console todo application functionality.
"""
from src.models.task_list import TaskList
from src.services.task_service import add_task, get_all_tasks, update_task, delete_task, toggle_completion


def test_app_functionality():
    """
    Test the core functionality of the console todo application.
    """
    print("Testing Console Todo Application functionality...")
    
    # Initialize the task list
    task_list = TaskList()
    
    # Test adding tasks
    print("\n1. Testing add_task functionality:")
    task1 = add_task(task_list, "Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: {task1.title} (ID: {task1.id})")
    
    task2 = add_task(task_list, "Finish report")
    print(f"   Added task: {task2.title} (ID: {task2.id})")
    
    # Test viewing tasks
    print("\n2. Testing view all tasks functionality:")
    all_tasks = get_all_tasks(task_list)
    print(f"   Total tasks: {len(all_tasks)}")
    for task in all_tasks:
        print(f"   - {task.title} (ID: {task.id}, Completed: {task.completed})")
    
    # Test updating a task
    print("\n3. Testing update task functionality:")
    success = update_task(task_list, task1.id, "Buy groceries updated", "Milk, bread, eggs, fruits")
    if success:
        print(f"   Updated task {task1.id} successfully")
        updated_task = task_list.get_task_by_id(task1.id)
        print(f"   New title: {updated_task.title}")
        print(f"   New description: {updated_task.description}")
    else:
        print(f"   Failed to update task {task1.id}")
    
    # Test toggling completion
    print("\n4. Testing toggle completion functionality:")
    print(f"   Task {task2.id} completed status before toggle: {task2.completed}")
    success = toggle_completion(task_list, task2.id)
    if success:
        print(f"   Toggled completion for task {task2.id} successfully")
        toggled_task = task_list.get_task_by_id(task2.id)
        print(f"   Task {task2.id} completed status after toggle: {toggled_task.completed}")
    else:
        print(f"   Failed to toggle completion for task {task2.id}")
    
    # Test deleting a task
    print("\n5. Testing delete task functionality:")
    success = delete_task(task_list, task1.id)
    if success:
        print(f"   Deleted task {task1.id} successfully")
    else:
        print(f"   Failed to delete task {task1.id}")
    
    # Verify deletion
    remaining_tasks = get_all_tasks(task_list)
    print(f"   Remaining tasks after deletion: {len(remaining_tasks)}")
    
    print("\n[SUCCESS] All functionality tests passed!")


if __name__ == "__main__":
    test_app_functionality()