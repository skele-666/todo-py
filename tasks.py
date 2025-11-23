# Task class
class Task:
    next_id = 1

    def __init__(self, title):
        self.id = Task.next_id
        Task.next_id += 1

        self.title = title
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def mark_incomplete(self):
        self.completed = False

    def __str__(self):
        return f"[{'x' if self.completed else ' '}] {self.id}: {self.title}"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "completed": self.completed}


# Task management functions
def add_task(task_list):
    title = input("Enter task title: ")

    t = Task(title)
    task_list.append(t)


def list_tasks(task_list):
    if not task_list:
        print("No tasks available.")
        return

    for task in task_list:
        print(task)


def find_task_by_id(task_list):
    error_msg = "Invalid task ID."
    while True:
        try:
            task_id = int(input("Enter task number: "))
        except ValueError:
            print(error_msg)
            continue

        if task_id not in [task.id for task in task_list]:
            print(error_msg)
            continue

        break

    for task in task_list:
        if task.id == task_id:
            return task
    return None


def toggle_task_complete(task_list):
    if not task_list:
        print("No tasks to toggle.")
        return

    task = find_task_by_id(task_list)

    if task:
        if task.completed:
            task.mark_incomplete()
            print(f"Marked task {task.id} as incomplete.")
        else:
            task.mark_complete()
            print(f"Marked task {task.id} as complete.")
    else:
        print("Task does not exist.")


def delete_task(task_list):
    if not task_list:
        print("No tasks to delete.")
        return

    task = find_task_by_id(task_list)

    if task:
        task_list.remove(task)
        print(f"Deleted task {task.id}.")
    else:
        print("Task does not exist.")


def clear_all_tasks(task_list):
    if not task_list:
        print("No tasks to clear.")
        return

    task_list.clear()
    print("All tasks have been cleared.")
