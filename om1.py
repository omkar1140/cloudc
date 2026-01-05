import json
import os
from datetime import datetime

class Task:
    def __init__(self, title, category, priority, due_date=None, completed=False):
        self.title = title
        self.category = category
        self.priority = priority
        self.due_date = due_date
        self.completed = completed

    def to_dict(self):
        return {
            "title": self.title,
            "category": self.category,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed
        }

class TaskManager:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                data = json.load(f)
                return [Task(**t) for t in data]
        return []

    def save_tasks(self):
        with open(self.filename, 'w') as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=4)

    def add_task(self):
        print("\n--- Create New Task ---")
        title = input("Task Title: ")
        category = input("Category (Work/Personal/Study): ")
        priority = input("Priority (High/Med/Low): ")
        due_date = input("Due Date (YYYY-MM-DD) or leave blank: ")
        
        new_task = Task(title, category, priority, due_date if due_date else "N/A")
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"Task '{title}' added successfully!")

    def list_tasks(self):
        if not self.tasks:
            print("\nYour task list is empty.")
            return

        print("\n" + "="*60)
        print(f"{'ID':<4} {'Status':<10} {'Priority':<10} {'Task Name':<20} {'Due Date'}")
        print("-" * 60)
        
        for i, task in enumerate(self.tasks):
            status = "✅" if task.completed else "❌"
            print(f"{i:<4} {status:<10} {task.priority:<10} {task.title:<20} {task.due_date}")
        print("="*60)

    def mark_complete(self):
        self.list_tasks()
        try:
            index = int(input("\nEnter the ID of the task to complete: "))
            if 0 <= index < len(self.tasks):
                self.tasks[index].completed = True
                self.save_tasks()
                print("Task updated!")
            else:
                print("Invalid ID.")
        except ValueError:
            print("Please enter a valid number.")

    def delete_task(self):
        self.list_tasks()
        try:
            index = int(input("\nEnter the ID of the task to delete: "))
            if 0 <= index < len(self.tasks):
                removed = self.tasks.pop(index)
                self.save_tasks()
                print(f"Deleted: {removed.title}")
            else:
                print("Invalid ID.")
        except ValueError:
            print("Please enter a valid number.")

def show_menu():
    print("""
    PYTHON TASK MANAGER 1.0
    -----------------------
    1. View Tasks
    2. Add Task
    3. Mark Task Complete
    4. Delete Task
    5. Exit
    """)

def main():
    manager = TaskManager()
    
    while True:
        show_menu()
        choice = input("Select an option (1-5): ")

        if choice == '1':
            manager.list_tasks()
        elif choice == '2':
            manager.add_task()
        elif choice == '3':
            manager.mark_complete()
        elif choice == '4':
            manager.delete_task()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid selection, try again.")

if __name__ == "__main__":
    main()
