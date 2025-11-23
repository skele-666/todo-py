# Imports
import tasks
import storage


# Main function
def main():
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
                tasks.add_task(tasks.tasks)
            case 2:
                print("Listing tasks...")
                tasks.list_tasks(tasks.tasks)
            case 3:
                tasks.toggle_task_complete(tasks.tasks)
            case 4:
                pass
            case 5:
                pass
            case 6:
                print("Goodbye!")
                break
            case _:
                print("Unknown command")


if __name__ == "__main__":
    main()
