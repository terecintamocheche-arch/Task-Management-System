from datetime import datetime

# Validate task title
def validate_task_title(title):
    if not isinstance(title, str) or len(title.strip()) == 0:
        print("Error: Task title cannot be empty.")
        return False
    return True


# Validate task description
def validate_task_description(description):
    if not isinstance(description, str) or len(description.strip()) == 0:
        print("Error: Task description cannot be empty.")
        return False
    return True


# Validate due date
def validate_due_date(due_date):
    try:
        date = datetime.strptime(due_date, "%Y-%m-%d")

        if date.date() < datetime.today().date():
            print("Error: Due date cannot be in the past.")
            return False

        return True

    except (ValueError, TypeError):
        print("Error: Invalid date. Please use YYYY-MM-DD.")
        return False