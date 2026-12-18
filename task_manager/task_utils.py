from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)


def add_task(
    tasks: list[dict],
    title: str,
    description: str,
    due_date: str,
) -> dict:
    """Validate inputs, append a new task dictionary to tasks, and return it."""
    clean_title = validate_task_title(title)
    clean_description = validate_task_description(description)
    clean_due_date = validate_due_date(due_date)

    task = {
        "title": clean_title,
        "description": clean_description,
        "due_date": clean_due_date,
        "completed": False,
    }
    tasks.append(task)
    return task


def mark_task_as_complete(tasks: list[dict], task_index: int) -> bool:
    """Mark the task at 1-based task_index as completed."""
    if not isinstance(task_index, int) or task_index < 1 or task_index > len(tasks):
        raise IndexError("Invalid task number.")

    task = tasks[task_index - 1]
    task["completed"] = True
    return True


def view_pending_tasks(tasks: list[dict]) -> list[dict]:
    """Return a list of tasks that are not yet completed."""
    return [task for task in tasks if not task.get("completed", False)]


def calculate_progress(tasks: list[dict]) -> float:
    """Return completion percentage (0.0 to 100.0)."""
    if not tasks:
        return 0.0
    completed_count = sum(1 for task in tasks if task.get("completed", False))
    return (completed_count / len(tasks)) * 100.0
