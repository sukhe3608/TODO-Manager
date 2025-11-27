class Task:
    def __init__(self, title, description, priority, due_date, completed=False):
        self.title =title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.completed = completed

    def __repr__(self):
        status = "Completed" if self.completed else "Pending"
        return f"title : {self.title} \nPriority : {self.priority} \nDue Date : {self.due_date} \nStatus : {status}\n"

def add_task(tasks , task):
    tasks.append(task)

def view_tasks(tasks):
    if not tasks:
        print("no task Found.")
        return 

    print("======= Your Tasks =======")
    for idx, task in enumerate(tasks, start=1):
        print(f"{idx}. {task}")

def completed_task(tasks, index):
    try:
        tasks[index].completed = True
        print("Task marked as completed.\n")

    except IndexError:
        print("Invalid task index.")


def delete_task(tasks, index):
    try:
        removed_task = tasks.pop(index)
        print(f"Deleted task: {removed_task.title}")

    except IndexError:
        print("Invalid task index.")

