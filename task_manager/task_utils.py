
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

    except ValueError as error:
        print(f"Error: {error}")
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task number.")
        return

    if tasks[index]["completed"]:
        print("Task is already complete.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return

    pending_found = False

    print("\nPending Tasks:")

    for index, task in enumerate(tasks):
        if not task["completed"]:
            pending_found = True
            print(f"\nTask Number: {index + 1}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")

    if not pending_found:
        print("No pending tasks.")


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    progress = (completed_tasks / len(tasks)) * 100

    return progress
