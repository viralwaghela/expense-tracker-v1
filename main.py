while True:
    print("======== Expense Tracker ========")
    print("1. Add Multiple Expenses")
    print("2. View Past Expenses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        count = int(input("How many expenses do you want to add? "))

        new_expenses = []
        total = 0

        for i in range(count):
            category = input("Enter category: ")
            amount = int(input("Enter amount: "))

            new_expenses.append([category, amount])
            total = total + amount

        print("Summary")
        print("-------")

        for expense in new_expenses:
            print(expense[0], "- ₹", expense[1])

        print("Total = ₹", total)

        save = input("Do you want to save these expenses? (Y/N): ")

        if save == "Y":
            file = open("expenses.txt", "a")

            for expense in new_expenses:
                file.write(expense[0] + "," + str(expense[1]) + "\n")

            file.close()
            print("Expenses saved successfully!")
        else:
            print("Expenses not saved.")

    elif choice == "2":
        file = open("expenses.txt", "r")
        expenses = file.readlines()
        file.close()

        print("Expense History")
        print("----------------")

        for expense in expenses:
            data = expense.strip().split(",")
            print(data[0], "- ₹", data[1])

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")