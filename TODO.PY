# Mini Project: To-Do List with Save File

import json
import os

FILENAME = "tasks.json"

def load_tasks():
    """Load tasks from JSON file"""
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    """Save tasks to JSON file"""
    with open("`FILENAME`", "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    """Add a new task"""
    task = input("Enter a new task: ")
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print("Task added successfully!")

def view_tasks(tasks):
    """View all tasks"""
    if not tasks:
        print("No tasks found.")
        return
    print("\nYour To-Do List:")
    for i, t in enumerate(tasks, 1):
        status = "✅" if t["done"] else "❌"
        print(f"{i}. {t['task']} - {status}")

def mark_done(tasks):
    """Mark a task as done"""
    view_tasks(tasks)
    try:
        index = int(input("\nEnter task number to mark as done: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
            save_tasks(tasks)
            print("Task marked as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    tasks = load_tasks()

    while True:
        print("\n=== To-Do List Menu ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Done")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Try again!")





main()