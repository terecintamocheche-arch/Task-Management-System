# Import functions from task_manager.task_utils
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks
)


# Define the main function
def main():

    while True:

        print("\n===== Task Management System =====")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        # Add a task
        if choice == "1":

            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            add_task(title, description, due_date)

        # Mark task as complete
        elif choice == "2":

            if len(tasks) == 0 or all(task["completed"] for task in tasks):
                print("No pending tasks available.")
            else:
                view_pending_tasks()

                try:
                    task_number = int(input("Enter task number to complete: "))

                    mark_task_as_complete(task_number - 1)

                except ValueError:
                    print("Error: Please enter a valid number.")

        # View pending tasks
        elif choice == "3":

            view_pending_tasks()

        # View progress
        elif choice == "4":

            progress = calculate_progress()

            print(f"Task completion progress: {progress:.2f}%")

        # Exit program
        elif choice == "5":

            print("Exiting the program...")
            break

        else:
            print("Invalid choice. Please try again.")


# Run the main function
if __name__ == "__main__":
    main()