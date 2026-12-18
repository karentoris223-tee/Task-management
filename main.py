from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    view_pending_tasks,
)


def display_tasks(tasks: list[dict], title: str = "All Tasks") -> None:
    print(f"\n--- {title} ---")
    if not tasks:
        print("No tasks to display.")
        return
    for idx, task in enumerate(tasks, start=1):
        status = "Completed" if task.get("completed") else "Pending"
        print(
            f"{idx}. {task['title']} - {task['description']} "
            f"(Due: {task['due_date']}) [{status}]"
        )


def main() -> None:
    tasks: list[dict] = []

    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. Track Progress")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                add_task(tasks, title, description, due_date)
                print("Task added successfully!")
            except ValueError as exc:
                print(f"Error: {exc}")

        elif choice == "2":
            display_tasks(tasks, "All Tasks")
            if tasks:
                raw_index = input("Enter task number to mark as complete: ").strip()
                try:
                    task_num = int(raw_index)
                    mark_task_as_complete(tasks, task_num)
                    print("Task marked as complete!")
                except (ValueError, IndexError) as exc:
                    print(f"Error: {exc}")

        elif choice == "3":
            pending = view_pending_tasks(tasks)
            display_tasks(pending, "Pending Tasks")

        elif choice == "4":
            progress = calculate_progress(tasks)
            print(f"Progress: {progress:.2f}%")

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
