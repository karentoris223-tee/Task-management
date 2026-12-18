"""
Validation module for task management system.
Provides functions to validate user input for task details.
"""

from datetime import datetime


def validate_task_title(title):
    """
    Validate task title.
    
    Args:
        title (str): The task title to validate
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
        
    Raises:
        ValueError: If title is invalid
    """
    if not isinstance(title, str):
        raise ValueError("Title must be a string.")
    
    if not title.strip():
        raise ValueError("Title cannot be empty.")
    
    if len(title) > 100:
        raise ValueError("Title cannot exceed 100 characters.")
    
    return True, "Valid title"


def validate_task_description(description):
    """
    Validate task description.
    
    Args:
        description (str): The task description to validate
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
        
    Raises:
        ValueError: If description is invalid
    """
    if not isinstance(description, str):
        raise ValueError("Description must be a string.")
    
    if not description.strip():
        raise ValueError("Description cannot be empty.")
    
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    
    return True, "Valid description"


def validate_due_date(due_date):
    """
    Validate due date.
    
    Args:
        due_date (str): The due date to validate in format 'YYYY-MM-DD'
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
        
    Raises:
        ValueError: If due date is invalid
    """
    if not isinstance(due_date, str):
        raise ValueError("Due date must be a string.")
    
    try:
        parsed_date = datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in format 'YYYY-MM-DD'.")
    
    if parsed_date < datetime.now():
        raise ValueError("Due date cannot be in the past.")
    
    return True, "Valid due date"
