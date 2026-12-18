from datetime import datetime


def validate_task_title(title: str) -> str:
    """Validate and return a normalized task title, or raise ValueError."""
    if not isinstance(title, str) or len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) > 100:
        raise ValueError("Title must be 100 characters or fewer.")
    return title.strip()


def validate_task_description(description: str) -> str:
    """Validate and return a normalized task description, or raise ValueError."""
    if not isinstance(description, str) or len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) > 500:
        raise ValueError("Description must be 500 characters or fewer.")
    return description.strip()


def validate_due_date(due_date: str) -> str:
    """Validate YYYY-MM-DD due date and return normalized string, or raise ValueError."""
    if not isinstance(due_date, str) or len(due_date.strip()) == 0:
        raise ValueError("Due date cannot be empty.")
    if len(due_date.strip()) != 10:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Due date must be in YYYY-MM-DD format.") from exc
    return due_date.strip()
