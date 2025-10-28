"""
Simple Task Manager CLI Application
Entry point for the task management system
"""
from task_manager import TaskManager

def main():
    """Main function to run the task manager"""
    print("Welcome to Task Manager!")
    manager = TaskManager()
    
    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            manager.add_task(title, description)
            print("✓ Task added successfully!")
            
        elif choice == '2':
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task['completed'] else "○"
                    print(f"{i}. [{status}] {task['title']} - {task['description']}")
                    
        elif choice == '3':
            task_id = input("Enter task number to complete: ")
            try:
                manager.complete_task(int(task_id) - 1)
                print("✓ Task marked as complete!")
            except (ValueError, IndexError):
                print("✗ Invalid task number")
                
        elif choice == '4':
            task_id = input("Enter task number to delete: ")
            try:
                manager.delete_task(int(task_id) - 1)
                print("✓ Task deleted!")
            except (ValueError, IndexError):
                print("✗ Invalid task number")
                
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("✗ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
