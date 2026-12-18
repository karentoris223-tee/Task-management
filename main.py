"""
Main script for Task Management System
Provides a menu-based interface for users to interact with the task management system.
"""

from task_manager import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress


# Define tasks list (global state for the session)
tasks = []


def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("TASK MANAGEMENT SYSTEM".center(60))
    print("="*60)
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. View Progress")
    print("5. View All Tasks")
    print("6. Exit")
    print("="*60)


def add_task_menu():
    """Handle adding a new task through user input."""
    print("\n--- Add New Task ---")
    
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    
    description = input("Enter task description: ").strip()
    if not description:
        print("Task description cannot be empty.")
        return
    
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()
    if not due_date:
        print("Due date cannot be empty.")
        return
    
    add_task(tasks, title, description, due_date)


def mark_task_complete_menu():
    """Handle marking a task as complete through user input."""
    if not tasks:
        print("No tasks available.")
        return
    
    print("\n--- Mark Task as Complete ---")
    
    # Display all tasks with their indices
    for idx, task in enumerate(tasks):
        status = "✓ Completed" if task["completed"] else "○ Pending"
        print(f"{idx}. [{status}] {task['title']}")
    
    try:
        task_index = int(input("Enter task number to mark as complete: "))
        mark_task_as_complete(tasks, task_index)
    except ValueError:
        print("Invalid input. Please enter a valid task number.")


def view_all_tasks():
    """Display all tasks (both completed and pending)."""
    if not tasks:
        print("\nNo tasks available.")
        return
    
    print("\n" + "="*60)
    print("ALL TASKS".center(60))
    print("="*60)
    
    for idx, task in enumerate(tasks, 1):
        status = "✓ Completed" if task["completed"] else "○ Pending"
        print(f"\n{idx}. Title: {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due Date: {task['due_date']}")
        print(f"   Status: {status}")
    
    print("\n" + "="*60)


def main():
    """Main function to run the task management system."""
    print("\nWelcome to the Task Management System!")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            add_task_menu()
        
        elif choice == "2":
            mark_task_complete_menu()
        
        elif choice == "3":
            view_pending_tasks(tasks)
        
        elif choice == "4":
            calculate_progress(tasks)
        
        elif choice == "5":
            view_all_tasks()
        
        elif choice == "6":
            print("\nThank you for using Task Management System. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
