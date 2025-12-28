import json

FILE_NAME = "expenses.json"


def load_expenses():
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    amount = float(input("Enter amount: "))
    category = input("Enter category: ").strip().title()

    expense = {
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added!")


def main():
    expenses = load_expenses()
    normalize_categories(expenses)

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spent")
        print("4. Category-wise Summary")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            category_summary(expenses)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\nYour Expenses:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. ₹{expense['amount']} - {expense['category']}")


def show_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal spent: ₹{total}")


def category_summary(expenses):
    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\nCategory-wise spending:")
    for category, total in summary.items():
        print(f"{category}: ₹{total}")


def normalize_categories(expenses):
    for expense in expenses:
        expense["category"] = expense["category"].strip().title()
    save_expenses(expenses)


main()