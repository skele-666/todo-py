def main():
    print("What would you like to do today?")
    print("1. Add task")
    print("2. List tasks")
    print("3. Mark task complete")
    print("4. Quit")

    error_msg = "Invalid input. Please enter a number between 1 and 4."

    commands = range(1, 5)
    while True:
        try:
            command = int(input("Enter an option (1-4): "))
        except ValueError:
            print(error_msg)
            continue

        if command not in commands:
            print(error_msg)
            continue

        break

    match command:
        case 1:
            print("Adding a task...")
        case 2:
            print("Listing tasks...")
        case 3:
            print("Marking task complete...")
        case 4:
            print("Goodbye!")
        case _:
            print("Unknown command")


if __name__ == "__main__":
    main()
