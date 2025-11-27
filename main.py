from tasks import *
from utils import get_Task_input
from file_manager import save_tasks, load_tasks

def show_menu():
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Save & Exit\n")

def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            task = get_Task_input()
            add_task(tasks, task)
            print("Task added successfully.\n")

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            task_index = int(input("Enter task index to mark as completed: ")) - 1
            completed_task(tasks, task_index)

        elif choice == "4":
            task_index = int(input("Enter task index to delete: ")) - 1
            delete_task(tasks, task_index)

        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
