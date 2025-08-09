def user_input():
    print("\nWelcome to the To-do List!")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")
    return int(input("Enter your choice (1/2/3/4): "))

def add_task(task_list):
    task = input("Enter the task you want to add: ")
    task_list.append(task)
    print(f"Task '{task}' added.")
    return task_list

def view_tasks(task_list):
    if not task_list:
        print("No tasks available.")
    else:
        print("Tasks:")
        for idx, task in enumerate(task_list, 1):
            print(f"{idx}. {task}")

def remove_task(task_list):
    if not task_list:
        print("No tasks available to remove.")
    else:
        view_tasks(task_list)
        try:
            idx = int(input("Enter the number of the task you want to remove: "))
            removed = task_list.pop(idx - 1)
            print(f"Task '{removed}' removed.")
        except (ValueError, IndexError):
            print("Invalid selection.")

def to_do_list():
    task_list = []
    while True:
        choice = user_input()
        if choice == 1:
            add_task(task_list)
        elif choice == 2:
            view_tasks(task_list)
        elif choice == 3:
            remove_task(task_list)
        elif choice == 4:
            print("Exiting the To-do List. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

to_do_list()