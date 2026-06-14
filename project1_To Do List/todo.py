tasks = []
task_id = 1

while True:
    print("\n----- TO DO LIST -----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task_name = input("Enter task: ")

        row = {
            "id": task_id,
            "task": task_name
        }

        tasks.append(row)
        task_id += 1

        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for row in tasks:
                print("ID:", row["id"], "| Task:", row["task"])

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")