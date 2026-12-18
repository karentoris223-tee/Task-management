from datetime import datetime


def validate_task_title(title: str) -> str:
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) > 100:
        raise ValueError("Title must be 100 characters or fewer.")
    return title.strip()


def validate_task_description(description: str) -> str:
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) > 500:
        raise ValueError("Description must be 500 characters or fewer.")
    return description.strip()


def validate_due_date(due_date: str) -> str:
    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Due date must be in YYYY-MM-DD format (YYYY-MM-DD).") from exc
    return due_date.strip()
