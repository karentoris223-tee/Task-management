from datetime import datetime


def validate_task_title(title: str) -> str:
    """Validate and return a normalized task title, or raise ValueError."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be empty.")
    cleaned = title.strip()
    if len(cleaned) > 100:
        raise ValueError("Title must be 100 characters or fewer.")
    return cleaned


def validate_task_description(description: str) -> str:
    """Validate and return a normalized task description, or raise ValueError."""
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Description cannot be empty.")
    cleaned = description.strip()
    if len(cleaned) > 500:
        raise ValueError("Description must be 500 characters or fewer.")
    return cleaned


def validate_due_date(due_date: str) -> str:
    """Validate YYYY-MM-DD due date and return normalized string, or raise ValueError."""
    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date cannot be empty.")
    cleaned = due_date.strip()
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Due date must be in YYYY-MM-DD format.") from exc
    return cleaned
