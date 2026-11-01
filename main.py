import argparse
from datetime import datetime
import json
import os
import sys

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(description, amount):
    if amount <= 0:
        print("Error: Amount must be greater than 0.")
        return

    expenses = load_expenses()
    next_id = max([e["id"] for e in expenses], default=0) + 1

    new_expense = {
        "id": next_id,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": description,
        "amount": amount
    }

    expenses.append(new_expense)
    save_expenses(expenses)
    print(f"# Expense added successfully (ID: {next_id})")

def list_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return

    print(f"{'ID':<5} {'Date':<12} {'Description':<20} {'Amount':<10}")
    print("-" * 50)
    for exp in expenses:
        print(f"{exp['id']:<5} {exp['date']:<12} {exp['description']:<20} ${exp['amount']:<10.2f}")

def delete_expense(expense_id):
    expenses = load_expenses()
    updated_expenses = [e for e in expenses if e["id"] != expense_id]

    if len(expenses) == len(updated_expenses):
        print(f"Error: Expense with ID {expense_id} not found.")
        return

    save_expenses(updated_expenses)
    print("# Expense deleted successfully")

def update_expense(expense_id, description=None, amount=None):
    expenses = load_expenses()
    found = False

    for exp in expenses:
        if exp["id"] == expense_id:
            if description is not None:
                exp["description"] = description
            if amount is not None:
                if amount <= 0:
                    print("Error: Amount must be greater than 0.")
                    return
                exp["amount"] = amount
            found = True
            break

    if not found:
        print(f"Error: Expense with ID {expense_id} not found.")
        return

    save_expenses(expenses)
    print("# Expense updated successfully")

def show_summary(month=None):
    expenses = load_expenses()
    current_year = datetime.now().year

    if month:
        if month < 1 or month > 12:
            print("Error: Month must be between 1 and 12.")
            return

        filtered_expenses = []
        for exp in expenses:
            exp_date = datetime.strptime(exp["date"], "%Y-%m-%d")
            if exp_date.month == month and exp_date.year == current_year:
                filtered_expenses.append(exp)

        total = sum(e["amount"] for e in filtered_expenses)
        month_name = datetime(current_year, month, 1).strftime("%B")
        print(f"# Total expenses for {month_name}: ${total:.2f}")
    else:
        total = sum(e["amount"] for e in expenses)
        print(f"# Total expenses: ${total:.2f}")

def main():
    parser = argparse.ArgumentParser(description="Expense Tracker CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("--description", required=True, help="Description of the expense")
    add_parser.add_argument("--amount", type=float, required=True, help="Amount spent")

    # List command
    subparsers.add_parser("list", help="List all expenses")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete an expense")
    delete_parser.add_argument("--id", type=int, required=True, help="ID of the expense to delete")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing expense")
    update_parser.add_argument("--id", type=int, required=True, help="ID of the expense to update")
    update_parser.add_argument("--description", help="New description for the expense")
    update_parser.add_argument("--amount", type=float, help="New amount for the expense")

    # Summary command
    summary_parser = subparsers.add_parser("summary", help="Show expense summary")
    summary_parser.add_argument("--month", type=int, help="Month number (1-12) to filter summary")

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.description, args.amount)
    elif args.command == "list":
        list_expenses()
    elif args.command == "delete":
        delete_expense(args.id)
    elif args.command == "update":
        update_expense(args.id, args.description, args.amount)
    elif args.command == "summary":
        show_summary(args.month)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()