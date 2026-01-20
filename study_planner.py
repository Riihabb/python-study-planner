# Improved Python Study Planner Application

tasks = []


def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                title, deadline, priority, status = line.strip().split("|")
                tasks.append({
                    "title": title,
                    "deadline": deadline,
                    "priority": priority,
                    "status": status
                })
    except FileNotFoundError:
        pass


def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            line = f"{task['title']}|{task['deadline']}|{task['priority']}|{task['status']}\n"
            file.write(line)


def add_task():
    title = input("Task title: ")
    deadline = input("Deadline (e.g. 2026-02-10): ")
    priority = input("Priority (Low / Medium / High): ")

    task = {
        "title": title,
        "deadline": deadline,
        "priority": priority,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks()
    print("Task added successfully.")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['title']} | {task['deadline']} | "
              f"{task['priority']} | {task['status']}")


def complete_task():
    view_tasks()
    try:
        number = int(input("Enter task number to complete: "))
        tasks[number - 1]["status"] = "Completed"
        save_tasks()
        print("Task marked as completed.")
    except:
        print("Invalid choice.")


def main_menu():
    load_tasks()

    while True:
        print("\n--- Study Planner Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


main_menu()
