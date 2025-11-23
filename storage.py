import tasks
import json


def save_tasks(task_list, filename):
    data = []
    for task in task_list:
        data.append(task.to_dict())

    with open(filename, "w") as f:
        json.dump(data, f)


def load_tasks(filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)

        task_list = []

        for item in data:
            t = tasks.Task(item["title"])
            t.id = item["id"]
            t.completed = item["completed"]
            task_list.append(t)

        if task_list:
            tasks.Task.next_id = max(t.id for t in task_list) + 1

        return task_list
    except FileNotFoundError:
        return []
