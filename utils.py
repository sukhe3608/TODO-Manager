from tasks import Task

def get_Task_input():
    print("\n=== Enter task Details: ====")
    title = input("Title: ")
    description = input("Descritption: ")

    while True:
        try:
            priority = int(input("Priority (1-5): "))
            if 1 <= priority <= 5:
                break
            else:
                print("Priority must be between 1 and 5.")
        except ValueError:
            print("Enter a valid number.")

    due_date = input("Due Date (YYYY-MM-DD): ")

    return Task(title, description, priority, due_date)
