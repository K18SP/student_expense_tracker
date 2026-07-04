import json
import os
from datetime import datetime


DATA_FILE = "expenses_data.json"

# Sample expenses are included so reviewers can see output immediately.
sample_expenses = [
    {"date": "2026-07-01", "amount": 120.0, "category": "food"},
    {"date": "2026-07-02", "amount": 60.0, "category": "travel"},
    {"date": "2026-07-03", "amount": 249.0, "category": "recharge"},
]

expenses = []

# The budget starts empty and can be set from the menu.
monthly_budget = None


def get_data_file_path():
    # Store the data file in the same folder as this Python script.
    script_folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_folder, DATA_FILE)


def load_data():
    global expenses, monthly_budget
    data_file_path = get_data_file_path()

    # On the first run, use sample expenses because no saved file exists yet.
    if not os.path.exists(data_file_path):
        expenses = sample_expenses.copy()
        monthly_budget = None
        return

    try:
        with open(data_file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError):
        print("Could not read saved data. Starting with sample expenses.")
        expenses = sample_expenses.copy()
        monthly_budget = None
        return

    expenses = data.get("expenses", sample_expenses.copy())
    monthly_budget = data.get("monthly_budget")


def save_data():
    data = {
        "expenses": expenses,
        "monthly_budget": monthly_budget,
    }

    try:
        with open(get_data_file_path(), "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError:
        print("Could not save data to file.")


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ").strip()

    # Validate the date so all expenses follow one clear format.
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    # Convert the amount to a number and reject zero or negative values.
    try:
        amount = float(input("Enter amount: ").strip())
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    # If the user leaves category blank, store it as "other".
    category = input("Enter category (food/travel/recharge/other): ").strip().lower()
    if not category:
        category = "other"

    expenses.append({"date": date, "amount": amount, "category": category})
    save_data()
    print("Expense added successfully.")
    show_budget_warning()


def view_expenses():
    if not expenses:
        print("No expenses added yet.")
        return

    print("\nAll Expenses")
    print("-" * 42)
    print(f"{'Date':<12}{'Category':<15}{'Amount':>10}")
    print("-" * 42)
    for expense in expenses:
        print(
            f"{expense['date']:<12}{expense['category']:<15}"
            f"Rs. {expense['amount']:>6.2f}"
        )


def get_total_spent():
    # Add every expense amount to calculate the total spending.
    return sum(expense["amount"] for expense in expenses)


def show_total_spent():
    print(f"Total spent: Rs. {get_total_spent():.2f}")
    show_budget_warning()


def show_highest_category():
    if not expenses:
        print("No expenses added yet.")
        return

    category_totals = {}

    # Group spending by category before finding the largest total.
    for expense in expenses:
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0) + expense["amount"]

    highest_category = max(category_totals, key=category_totals.get)
    print(
        "Highest spending category: "
        f"{highest_category} (Rs. {category_totals[highest_category]:.2f})"
    )


def set_budget():
    global monthly_budget
    try:
        budget = float(input("Enter monthly budget: ").strip())
        if budget <= 0:
            print("Budget must be greater than zero.")
            return
    except ValueError:
        print("Invalid budget. Please enter a number.")
        return

    monthly_budget = budget
    save_data()
    print(f"Monthly budget set to Rs. {monthly_budget:.2f}")
    show_budget_warning()


def show_budget_warning():
    # Warn only after a budget is set and total spending has crossed it.
    if monthly_budget is not None and get_total_spent() > monthly_budget:
        print("Warning: You have crossed your monthly budget.")


def show_menu():
    print("\nStudent Expense Tracker")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Show total spent")
    print("4. Show highest spending category")
    print("5. Set monthly budget")
    print("6. Exit")


def main():
    load_data()
    print("Welcome! Your saved expenses are loaded automatically.")

    # Keep showing the menu until the user chooses to exit.
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total_spent()
        elif choice == "4":
            show_highest_category()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
