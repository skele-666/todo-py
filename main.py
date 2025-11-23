# Imports
import tasks
import storage


# Main function
def main():
    task_list = storage.load_tasks("tasks.json")

    print("\n" * 100)
    while True:
        print("What would you like to do today?")
        print("1. Add task")
        print("2. List tasks")
        print("3. Toggle task complete")
        print("4. Delete task")
        print("5. Clear all tasks")
        print("6. Quit")

        error_msg = "Invalid input. Please enter a number between 1 and 6."

        commands = range(1, 7)
        while True:
            try:
                command = int(input("Enter an option (1-6): "))
            except ValueError:
                print(error_msg)
                continue

            if command not in commands:
                print(error_msg)
                continue

            break

        match command:
            case 1:
                tasks.add_task(task_list)
            case 2:
                tasks.list_tasks(task_list)
            case 3:
                tasks.toggle_task_complete(task_list)
            case 4:
                tasks.delete_task(task_list)
            case 5:
                tasks.clear_all_tasks(task_list)
            case 6:
                print("Goodbye!")
                break
            case _:
                print("Unknown command")

        storage.save_tasks(task_list, "tasks.json")


# Run main function
if __name__ == "__main__":
    # # Test data
    # task_list.append(tasks.Task("Sample Task 1"))
    # task_list.append(tasks.Task("Sample Task 2"))
    # task_list.append(tasks.Task("Sample Task 3"))

    main()
