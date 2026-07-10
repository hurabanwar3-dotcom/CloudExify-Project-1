import json
import os
import csv
from datetime import datetime
FILE_NAME = "expenses.json"
expenses = []
monthly_budget = float(input("Enter your monthly budget: "))
def load_expenses():
    global expenses

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                expenses = json.load(file)
            except:
                expenses = []



def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

    print("Expenses saved successfully!")

def add_expense():

    description = input("Enter Description: ")
    category = input("Enter Category: ")

    while True:
        try:
            amount = float(input("Enter Amount: "))

            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")

        except ValueError:
            print("Please enter a valid amount.")

    expense = {
        "Description": description,
        "Category": category,
        "Amount": amount,
        "Date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    expenses.append(expense)

    print("Expense added successfully!")


def view_expenses():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    print("\n ALL EXPENSES ")

    for i, expense in enumerate(expenses, start=1):

        print(f"\nExpense {i}")
        print("Description :", expense["Description"])
        print("Category    :", expense["Category"])
        print("Amount      :", expense["Amount"])
        print("Date        :", expense.get("Date", "Not Available"))

def view_total_expenses():

    total = 0

    for expense in expenses:
        total += expense["Amount"]

    print(f"\nTotal Expenses = {total:.2f}")

    if total > monthly_budget:
        print("Warning! You have exceeded your monthly budget.")
    else:
        remaining = monthly_budget - total
        print(f"Remaining Budget = {remaining:.2f}")

def filter_by_category():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    category = input("Enter category: ").title()

    found = False

    print("\nMatching Expenses")

    for expense in expenses:

        if expense["Category"] == category:

            print("")
            print("Description :", expense["Description"])
            print("Amount      :", expense["Amount"])

            found = True

    if not found:
        print("No expenses found in this category.")


def delete_expense():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    view_expenses()

    try:
        number = int(input("\nEnter expense number to delete: "))

        if number >= 1 and number <= len(expenses):

            deleted = expenses.pop(number - 1)

            print(deleted["Description"], "deleted successfully!")

        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")
def export_csv():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    with open("expenses.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Description", "Category", "Amount", "Date"])

        for expense in expenses:

            writer.writerow([
                expense["Description"],
                expense["Category"],
                expense["Amount"],
                expense.get("Date", "")
            ])

    print("Expenses exported successfully!")

load_expenses()

while True:

    print("\n")
    print("      PERSONAL EXPENSE TRACKER")
    print("")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expenses")
    print("4. Filter by Category")
    print("5. Delete Expense")
    print("6. Save Expenses")
    print("7. Export to CSV")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        view_total_expenses()

    elif choice == "4":
        filter_by_category()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        save_expenses()

    elif choice == "7":
        export_csv()

    elif choice == "8":
        save_expenses()
        print("Thank you for using Expense Tracker.")
        break

    else:
        print("Invalid choice. Please try again.")