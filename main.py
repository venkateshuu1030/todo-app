def show_tasks():
    try:
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()
            if not tasks:
                print("No tasks found!")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("No tasks file found!")

def add_task(task):
    with open("tasks.txt", "a") as f:
        f.write(task + "\n")
    print("Task added!")

def delete_task(task_no):
    with open("tasks.txt", "r") as f:
        tasks = f.readlines()
    if 0 < task_no <= len(tasks):
        tasks.pop(task_no - 1)
        with open("tasks.txt", "w") as f:
            f.writelines(tasks)
        print("Task deleted!")
    else:
        print("Invalid task number!")

while True:
    print("\n1. Show Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "3":
        show_tasks()
        num = int(input("Enter task number to delete: "))
        delete_task(num)
    elif choice == "4":
        break
    else:
        print("Invalid choice!")