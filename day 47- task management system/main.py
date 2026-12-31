from services.task_manager import TaskManager

manager=TaskManager()


def display_menu():
    print("\n" + "=" * 40)
    print("       TASK MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Complete a task")
    print("4. Delete a task")
    print("5. Search for a task")
    print("6. View completed tasks")
    print("7. View pending tasks")
    print("8. Exit")


def add_task():
    print("\n--- ADD NEW TASK ---")

    title = input("Enter task title: ")
    description = input("Enter task description: ")

    try:
        task = manager.add_task(title, description)
        print(f"Task '{task.task_name}' added successfully!")
        print(f"Task ID: {task.task_id}")

    except ValueError as error:
        print("Error:", error)


def view_all_tasks():
    print("\n--- ALL TASKS ---")

    tasks = manager.get_all_tasks()

    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        status = "Completed" if task.is_completed else "Pending"

        print(f"\nTask ID: {task.task_id}")
        print(f"Title: {task.task_name}")
        print(f"Description: {task.task_description}")
        print(f"Status: {status}")
        print("-" * 30)


def complete_task():
    print("\n--- COMPLETE TASK ---")

    try:
        task_id = int(input("Enter task ID: "))
        task = manager.complete_task(task_id)
        print(f"Task '{task.task_name}' marked as completed!")

    except ValueError as error:
        print("Error:", error)


def delete_task():
    print("\n--- DELETE TASK ---")

    try:
        task_id = int(input("Enter task ID: "))
        task = manager.delete_task(task_id)
        print(f"Task '{task.task_name}' deleted successfully!")

    except ValueError as error:
        print("Error:", error)


def search_task():
    print("\n--- SEARCH TASK ---")

    try:
        task_id = int(input("Enter task ID: "))
        task = manager.get_task_by_id(task_id)

        status = "Completed" if task.is_completed else "Pending"

    except ValueError as error:
        print("Error:", error)
        return

def view_completed_tasks():
    print("\n--- COMPLETED TASKS ---")

    tasks = manager.get_completed_tasks()

    if not tasks:
        print("No completed tasks.")
        return

    for task in tasks:
        print(f"{task.task_id}. {task.task_name}")


def view_pending_tasks():
    print("\n--- PENDING TASKS ---")

    tasks = manager.get_pending_tasks()

    if not tasks:
        print("No pending tasks.")
        return

    for task in tasks:
        print(f"{task.task_id}. {task.task_name}")


# Main application loop
while True:

    display_menu()

    choice = input("Select an option (1-8): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_all_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        search_task()

    elif choice == "6":
        view_completed_tasks()

    elif choice == "7":
        view_pending_tasks()

    elif choice == "8":
        print("Thank you for using the Task Management System!")
        break

    else:
        print("Invalid choice. Please select an option between 1 and 8.")

    