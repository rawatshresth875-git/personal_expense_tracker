"""
Project: Personal Expense Tracker
Concepts Used: Lists, Dictionaries, Functions, Loops, Exception Handling
"""

expenses = []


def add_expense():
    """Adds a new expense entry with input validation."""
    try:
        title = input("Enter expense description (e.g., Lunch, Metro): ").strip()
        if not title:
            print("Description cannot be empty.")
            return

        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        category = input("Enter category (Food / Travel / Shopping / Other): ").strip().title()
        if not category:
            category = "Other"

        expenses.append({
            "title": title,
            "amount": amount,
            "category": category
        })
        print(f"Added: {title} - ₹{amount:.2f} [{category}]")

    except ValueError:
        print("Invalid input! Please enter a valid number for the amount.")


def view_expenses():
    """Displays all recorded expenses."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for index, item in enumerate(expenses, start=1):
        print(f"{index}. {item['title']} | ₹{item['amount']:.2f} | {item['category']}")


def show_summary():
    """Calculates total spending and category-wise breakdown."""
    if not expenses:
        print("No expenses to summarize.")
        return

    total = sum(item["amount"] for item in expenses)
    category_totals = {}

    for item in expenses:
        cat = item["category"]
        category_totals[cat] = category_totals.get(cat, 0) + item["amount"]

    print("\n--- Expense Summary ---")
    print(f"Total Spent: ₹{total:.2f}")
    print("Breakdown by Category:")
    for cat, amt in category_totals.items():
        print(f"  - {cat}: ₹{amt:.2f}")


def delete_expense():
    """Deletes an expense by its serial number."""
    view_expenses()
    if not expenses:
        return

    try:
        choice = int(input("\nEnter the expense number to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            print(f"Deleted: {removed['title']} (₹{removed['amount']:.2f})")
        else:
            print("Invalid number. Please choose from the list.")
    except ValueError:
        print("Invalid input! Please enter a valid integer.")


def main():
    """Main menu loop for the Personal Expense Tracker."""
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Spending Summary")
        print("4. Delete an Expense")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
