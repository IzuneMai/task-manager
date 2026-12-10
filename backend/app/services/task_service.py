def create_task(title, priority):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    if priority not in ["Low", "Medium", "High", "Critical"]:
        raise ValueError("Invalid task priority")

    return {
        "title": title,
        "priority": priority
    }

def add_task(title, priority):
    task = create_task(title, priority)
    tasks.append(task)
    return task

tasks = []

def get_tasks():
    return tasks

def get_task_index(task_index):
    if task_index < 0 or task_index >= len(tasks):
        raise IndexError("Task index out of range")
    return tasks[task_index]

def delete_task(task_index):
    if task_index < 0 or task_index >= len(tasks):
        raise IndexError("Task index out of range")
    deleted_task = tasks.pop(task_index)
    return deleted_task

def update_task(task_index, title, priority):
    task = get_task_index(task_index)
    new_task = create_task(title, priority)

    task["title"] = new_task["title"]
    task["priority"] = new_task["priority"]

    return task
