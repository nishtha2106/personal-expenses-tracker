
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Category", "Amount", "Date"])


# 1. Add Transaction
def add_transaction():

    transaction_type = input("Enter income or expense: ").lower().strip()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        date = input("Enter date (DD-MM-YYYY): ")
        datetime.strptime(date, "%d-%m-%Y")

    except ValueError:
        print("Invalid amount or date format!")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            transaction_type,
            category,
            amount,
            date
        ])

    print("Transaction added successfully!")


# 2. View Transactions
def view_transactions():

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)

        print("\n===== ALL TRANSACTIONS =====")

        for row in reader:
            print(row)


# 3. Show Summary
def show_summary():

    total_income = 0
    total_expenses = 0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["Amount"])

            if row["Type"].lower() == "income":
                total_income += amount

            elif row["Type"].lower() == "expense":
                total_expenses += amount

    balance = total_income - total_expenses

    print("\n===== SUMMARY =====")
    print("Total Income:", total_income)
    print("Total Expenses:", total_expenses)
    print("Remaining Balance:", balance)


# 4. Monthly Report
def monthly_report():

    month = input("Enter month (MM-YYYY): ")

    try:
        datetime.strptime(month, "%m-%Y")
    except ValueError:
        print("Invalid month format!")
        return

    total_income = 0
    total_expenses = 0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:

            date = datetime.strptime(row["Date"], "%d-%m-%Y")

            if date.strftime("%m-%Y") == month:

                amount = float(row["Amount"])

                if row["Type"].lower() == "income":
                    total_income += amount

                elif row["Type"].lower() == "expense":
                    total_expenses += amount

    print("\n===== MONTHLY REPORT =====")
    print("Total Income:", total_income)
    print("Total Expenses:", total_expenses)
    print("Remaining Balance:", total_income - total_expenses)


# 5. Category-wise Expense Analysis
def category_analysis():

    expenses_by_category = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:

            if row["Type"].lower() == "expense":

                category = row["Category"]
                amount = float(row["Amount"])

                if category in expenses_by_category:
                    expenses_by_category[category] += amount
                else:
                    expenses_by_category[category] = amount

    print("\n===== CATEGORY-WISE EXPENSES =====")

    if not expenses_by_category:
        print("No expenses available!")
    else:
        for category, amount in expenses_by_category.items():
            print(category, ":", amount)


# 6. Delete Transaction
def delete_transaction():

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        transactions = list(reader)

    if len(transactions) <= 1:
        print("No transactions available!")
        return

    print("\n===== DELETE TRANSACTION =====")

    for i, row in enumerate(transactions[1:], start=1):
        print(i, row)

    try:
        choice = int(input("Enter transaction number to delete: "))

        if choice < 1 or choice >= len(transactions):
            print("Invalid transaction number!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    transactions.pop(choice)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(transactions)

    print("Transaction deleted successfully!")


# 7. Main Menu
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Show Summary")
    print("4. Monthly Report")
    print("5. Category-wise Expense Analysis")
    print("6. Delete Transaction")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction()

    elif choice == "2":
        view_transactions()

    elif choice == "3":
        show_summary()

    elif choice == "4":
        monthly_report()

    elif choice == "5":
        category_analysis()

    elif choice == "6":
        delete_transaction()

    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
