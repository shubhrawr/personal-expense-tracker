
import json
import math
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except FileNotFoundError:
    expenses = []
    print("No saved expenses found. Starting fresh!")

def calculate_total():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total

def category_summary():
    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in summary:
            summary[category] = 0

        summary[category] += amount

    return summary


def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)



while True:
    print()
    print("=== PERSONAL EXPENSE TRACKER ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Delete Expense")
    print("5. Category Summary")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

   
    if choice == "1":
        try:
            amount = float(input("Enter amount: "))

            if not math.isfinite(amount) or amount <= 0:
                print("Amount must be a positive, finite number!")
                continue

        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty!")
            continue

        expense = {
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        save_expenses()
        print("Expense added successfully!")

    
    elif choice == "2":
        if not expenses:
            print("No expenses recorded yet.")
        else:
            print("\n=== YOUR EXPENSES ===")

            for number, expense in enumerate(expenses, start=1):
                print(
                    f"{number}. {expense['category']} - "
                    f"₹{expense['amount']:.2f}"
                )

    
    elif choice == "3":
        total = calculate_total()
        print(f"Total Expenses: ₹{total:.2f}")

   
    elif choice == "4":
        if not expenses:
            print("No expenses to delete!")
        else:
            print("\n=== YOUR EXPENSES ===")

            for number, expense in enumerate(expenses, start=1):
                print(
                    f"{number}. {expense['category']} - "
                    f"₹{expense['amount']:.2f}"
                )

            try:
                number = int(input("Enter expense number to delete: "))

                if 1 <= number <= len(expenses):
                    removed = expenses.pop(number - 1)
                    save_expenses()

                    print(
                        f"Deleted {removed['category']} expense "
                        f"of ₹{removed['amount']:.2f}"
                    )
                else:
                    print("Invalid expense number!")

            except ValueError:
                print("Please enter a whole number!")

    elif choice == "5":
        summary = category_summary()

        if not summary:
            print("No expenses recorded yet.")
        else:
            print("\n=== CATEGORY SUMMARY ===")

            for category, total in summary.items():
                print(f"{category}: ₹{total:.2f}")

   
    elif choice == "6":
        print("Goodbye! Thanks for using Expense Tracker.")
        break

    
    else:
        print("Invalid choice! Please select 1-6.")
