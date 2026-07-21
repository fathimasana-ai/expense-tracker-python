print("===== Expense Tracker =====")

expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
       name = input("Enter expense name: ")
       amount = float(input("Enter amount: AED "))

       expenses.append([name, amount])

       print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
           print("No expenses found.")
        else:
            print("\nExpenses:")
            for expense in expenses:
                print(f"{expense[0]} - AED {expense[1]}")


    elif choice == "3":
        total = 0
 
 
        for expense in expenses:
            total = total + expense[1]

        print(f"Total Expenses: AED {total}")

    elif choice == "4":
         print("Thank you for using Expense Tracker!")
         break

else:
    print("Invalid choice. Please try again.")