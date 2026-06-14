expenses = []
total = 0

while True:
    print("\n----- EXPENSE TRACKER -----")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spent")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        expense = float(input("Enter expense amount: "))
        expenses.append(expense)
        total = total + expense
        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nExpenses:")
            for i, expense in enumerate(expenses, start=1):
                print(i, ".", expense)

    elif choice == "3":
        print("Total Spent =", total)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")