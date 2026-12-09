def create_task(title, priority):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    if priority not in ["Low", "Medium", "High", "Critical"]:
        raise ValueError("Invalid task priority")

    return {
        "title": title,
        "priority": priority
    }

# tasks = []

# task1 = create_task("Fix login bug", "High")
# task2 = create_task("Update documentation", "Medium")
# task3 = create_task("Write API tests", "Critical")

# tasks.append(task1)
# tasks.append(task2)
# tasks.append(task3)

# print(tasks[0]["title"])
# print(tasks[1]["priority"])
# print(tasks[2]["title"])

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


try:
    test_task = create_task(" ", "High")
    print(test_task)
except ValueError as error:
    print("Error:", error)
