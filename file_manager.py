import json 
from tasks import Task

FILE_PATH = "tasks.json"

def save_tasks(tasks):
    with open(FILE_PATH, "w") as file:
        json.dump([task.__dict__ for task in tasks], file, indent=4)

def load_tasks():
    try:
        with open(FILE_PATH, "r") as file:
            task_data = json.load(file)
            return [Task(**data) for data in task_data]

    except FileNotFoundError:
        return []