tasks = []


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


def find_task_by_id(task_list, task_id):
    for task in task_list:
        if task.id == task_id:
            return task
    return None


def toggle_task_complete(task_list):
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

    task = find_task_by_id(task_list, task_id)

    if task:
        if task.completed:
            task.mark_incomplete()
            print(f"Marked task {task.id} as incomplete.")
        else:
            task.mark_complete()
            print(f"Marked task {task.id} as complete.")
    else:
        print("Task does not exist.")


# TESTING
# add_task(tasks, "do homework")
# add_task(tasks, "idk lol")

# tasks[0].mark_complete()

# for task in tasks:
#     print(task)


# tasks[0].mark_incomplete()

# for task in tasks:
#     print(task)
