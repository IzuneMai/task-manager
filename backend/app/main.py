def create_task(title, priority):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    if priority not in ["Low", "Medium", "High", "Critical"]:
        raise ValueError("Invalid task priority")

    return {
        "title": title,
        "priority": priority
    }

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


task1 = create_task("Fix login bug", "High")
task2 = create_task("Update documentation", "Medium")
task3 = create_task("Write API tests", "Critical")

tasks.append(task1)
tasks.append(task2)
tasks.append(task3)


#обработка ошибок
# try:
#     test_task = create_task(" ", "High")
#     print(test_task)
# except ValueError as error:
#     print("Error:", error)

# try:
#     updated = update_task(10, "New task", "High")
#     print("Updated:", updated)

# except IndexError as error:
#     print("Error:", error)

# print("Program continues")

# print("All tasks:")
# for task in tasks:
#     print(f"Task: {task['title']} \nPriority: {task['priority']}")
#     print("--------------------")
# print("Total tasks: ", len(tasks))    

# print(tasks[0]["title"])
# tasks[0]["priority"] = "Low"
# tasks.pop(1)

# for task in tasks:
#     print(f"Task: {task['title']} \nPriority: {task['priority']}")
#     print("--------------------")
# print("Total tasks: ", len(tasks))    
