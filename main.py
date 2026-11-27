"""
PERSONAL EXPENSE AND BUDGET ANALYZER
Course: Computational Thinking and Programming (2026CSAE100)

Beginner-friendly console project.
Transactions are saved in expenses_data.csv.
Category budgets are saved in budgets.csv.
"""

import csv
import os
from datetime import date

TRANSACTION_FILE = "expenses_data.csv"
BUDGET_FILE = "budgets.csv"


class ExpenseBudgetAnalyzer:
    def __init__(self):
        # Create the CSV files the first time the program runs.
        self.create_files()

    def create_files(self):
        if not os.path.exists(TRANSACTION_FILE):
            with open(TRANSACTION_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Type", "Category", "Description", "Amount"])

        if not os.path.exists(BUDGET_FILE):
            with open(BUDGET_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Category", "Budget"])

    def read_transactions(self):
        transactions = []
        try:
            with open(TRANSACTION_FILE, "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    transactions.append(row)
        except FileNotFoundError:
            print("Transaction file was not found. It will be created again.")
            self.create_files()
        return transactions

    def read_budgets(self):
        budgets = {}
        try:
            with open(BUDGET_FILE, "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    budgets[row["Category"]] = float(row["Budget"])
        except FileNotFoundError:
            self.create_files()
        return budgets

    def add_transaction(self):
        print("\n1. Income")
        print("2. Expense")
        choice = input("Choose transaction type: ").strip()

        if choice == "1":
            transaction_type = "Income"
            category = input("Enter income category (e.g. Salary, Pocket Money): ").strip().title()
        elif choice == "2":
            transaction_type = "Expense"
            category = input("Enter expense category (e.g. Food, Travel, Shopping): ").strip().title()
        else:
            print("Invalid choice.")
            return

        if category == "":
            print("Category cannot be empty.")
            return

        description = input("Enter a short description: ").strip()

        try:
            amount = float(input("Enter amount in rupees: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
                return
        except ValueError:
            print("Please enter a valid number.")
            return

        with open(TRANSACTION_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date.today(), transaction_type, category, description, amount])

        print("Transaction saved successfully.")

        if transaction_type == "Expense":
            self.check_budget(category)

    def set_budget(self):
        category = input("Enter expense category: ").strip().title()
        if category == "":
            print("Category cannot be empty.")
            return

        try:
            amount = float(input("Enter budget amount in rupees: "))
            if amount <= 0:
                print("Budget must be greater than zero.")
                return
        except ValueError:
            print("Please enter a valid number.")
            return

        budgets = self.read_budgets()
        budgets[category] = amount

        with open(BUDGET_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Category", "Budget"])
            for name, value in budgets.items():
                writer.writerow([name, value])

        print("Budget saved successfully.")
        self.check_budget(category)

    def check_budget(self, category):
        budgets = self.read_budgets()
        if category not in budgets:
            print("No budget has been set for this category yet.")
            return

        total = 0.0
        transactions = self.read_transactions()

        for item in transactions:
            if item["Type"] == "Expense" and item["Category"] == category:
                total += float(item["Amount"])

        budget = budgets[category]
        print("Spent in", category, ":", round(total, 2))
        print("Budget for", category, ":", round(budget, 2))

        if total > budget:
            print("WARNING: You have exceeded your", category, "budget!")
        elif total == budget:
            print("You have used your full budget.")
        else:
            print("You are within your budget.")

    def show_summary(self):
        transactions = self.read_transactions()
        total_income = 0.0
        total_expenses = 0.0
        category_totals = {}

        for item in transactions:
            amount = float(item["Amount"])

            if item["Type"] == "Income":
                total_income += amount
            elif item["Type"] == "Expense":
                total_expenses += amount
                category = item["Category"]
                if category in category_totals:
                    category_totals[category] += amount
                else:
                    category_totals[category] = amount

        balance = total_income - total_expenses

        print("\n---------- FINANCIAL SUMMARY ----------")
        print("Total Income   : Rs.", round(total_income, 2))
        print("Total Expenses : Rs.", round(total_expenses, 2))
        print("Remaining      : Rs.", round(balance, 2))

        print("\nExpense by category:")
        if len(category_totals) == 0:
            print("No expenses recorded.")
        else:
            for category, amount in category_totals.items():
                print(category, ":", "Rs.", round(amount, 2))

    def show_transactions(self):
        transactions = self.read_transactions()

        print("\n---------------- TRANSACTIONS ----------------")
        if len(transactions) == 0:
            print("No transactions found.")
            return

        for item in transactions:
            print(
                item["Date"], "|",
                item["Type"], "|",
                item["Category"], "|",
                item["Description"], "| Rs.",
                item["Amount"]
            )

    def show_budgets(self):
        budgets = self.read_budgets()

        print("\n--------------- CATEGORY BUDGETS ---------------")
        if len(budgets) == 0:
            print("No budgets have been set.")
            return

        for category, amount in budgets.items():
            print(category, ":", "Rs.", round(amount, 2))
            self.check_budget(category)

    def run(self):
        while True:
            print("\n========================================")
            print(" PERSONAL EXPENSE AND BUDGET ANALYZER")
            print("========================================")
            print("1. Add income or expense")
            print("2. Set / update category budget")
            print("3. View financial summary")
            print("4. View all transactions")
            print("5. View budgets and budget alerts")
            print("6. Exit")

            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                self.add_transaction()
            elif choice == "2":
                self.set_budget()
            elif choice == "3":
                self.show_summary()
            elif choice == "4":
                self.show_transactions()
            elif choice == "5":
                self.show_budgets()
            elif choice == "6":
                print("Thank you for using the Expense and Budget Analyzer.")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    app = ExpenseBudgetAnalyzer()
    app.run()
