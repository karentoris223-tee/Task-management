"""
Task utilities module for task management system.
Provides functions for managing tasks including adding, completing, viewing, and progress tracking.
"""

from datetime import datetime
from .validation import validate_task_title, validate_task_description, validate_due_date


def add_task(tasks, title, description, due_date):
    """
    Add a new task to the tasks list after validating input.
    
    Args:
        tasks (list): List of tasks
        title (str): Task title
        description (str): Task description
        due_date (str): Task due date in format 'YYYY-MM-DD'
        
    Returns:
        bool: True if task was added successfully, False otherwise
    """
    try:
        # Validate inputs
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
        
        # Create task dictionary
        task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }
        
        # Add task to list
        tasks.append(task)
        print(f"Task '{title}' added successfully!")
        return True
        
    except ValueError as e:
        print(f"Error adding task: {e}")
        return False


def mark_task_as_complete(tasks, task_index):
    """
    Mark a task as complete by its index.
    
    Args:
        tasks (list): List of tasks
        task_index (int): Index of the task to mark as complete
        
    Returns:
        bool: True if task was marked complete, False otherwise
    """
    try:
        if task_index < 0 or task_index >= len(tasks):
            print("Invalid task index.")
            return False
        
        if tasks[task_index]["completed"]:
            print("Task is already completed.")
            return False
        
        tasks[task_index]["completed"] = True
        print(f"Task '{tasks[task_index]['title']}' marked as complete!")
        return True
        
    except (TypeError, IndexError) as e:
        print(f"Error marking task as complete: {e}")
        return False


def view_pending_tasks(tasks):
    """
    Display all pending (incomplete) tasks.
    
    Args:
        tasks (list): List of tasks
        
    Returns:
        int: Number of pending tasks
    """
    pending_tasks = [task for task in tasks if not task["completed"]]
    
    if not pending_tasks:
        print("No pending tasks.")
        return 0
    
    print("\n" + "="*60)
    print("PENDING TASKS".center(60))
    print("="*60)
    
    for idx, task in enumerate(pending_tasks, 1):
        print(f"\n{idx}. Title: {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due Date: {task['due_date']}")
        print(f"   Status: Pending")
    
    print("\n" + "="*60)
    return len(pending_tasks)


def calculate_progress(tasks):
    """
    Calculate and display the progress of task completion.
    
    Args:
        tasks (list): List of tasks
        
    Returns:
        dict: Dictionary containing progress information
    """
    if not tasks:
        print("No tasks available.")
        return {
            "total_tasks": 0,
            "completed_tasks": 0,
            "pending_tasks": 0,
            "progress_percentage": 0.0
        }
    
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    pending_tasks = total_tasks - completed_tasks
    progress_percentage = (completed_tasks / total_tasks) * 100
    
    print("\n" + "="*60)
    print("PROGRESS TRACKING".center(60))
    print("="*60)
    print(f"Total Tasks: {total_tasks}")
    print(f"Completed Tasks: {completed_tasks}")
    print(f"Pending Tasks: {pending_tasks}")
    print(f"Progress: {progress_percentage:.2f}%")
    print("="*60 + "\n")
    
    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "progress_percentage": progress_percentage
    }
