import csv
from datetime import datetime

EXPENSE_FILE = "expenses.csv"
INCOME_FILE = "income.csv"


def setup_files():
    """Create CSV files if they do not already exist."""
    try:
        with open(EXPENSE_FILE, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Name", "Category", "Amount"])
    except FileExistsError:
        pass

    try:
        with open(INCOME_FILE, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Source", "Amount"])
    except FileExistsError:
        pass


def get_positive_amount(message):
    """Keep asking until the user enters a valid positive number."""
    while True:
        try:
            amount = float(input(message))
            if amount > 0:
                return amount
            print("Please enter an amount greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def add_income():
    source = input("Enter income source: ").strip()
    if source == "":
        print("Income source cannot be empty.")
        return

    amount = get_positive_amount("Enter income amount: ₹")
    date = datetime.now().strftime("%d-%m-%Y")

    with open(INCOME_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, source, amount])

    print("Income added successfully!")


def add_expense():
    name = input("Enter expense name: ").strip()
    if name == "":
        print("Expense name cannot be empty.")
        return

    categories = ["Food", "Travel", "Shopping", "Education", "Other"]

    print("\nCategories:")
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")

    while True:
        try:
            choice = int(input("Choose category (1-5): "))
            if 1 <= choice <= 5:
                category = categories[choice - 1]
                break
            print("Please choose a number from 1 to 5.")
        except ValueError:
            print("Invalid input. Enter a number from 1 to 5.")

    amount = get_positive_amount("Enter expense amount: ₹")
    date = datetime.now().strftime("%d-%m-%Y")

    with open(EXPENSE_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, name, category, amount])

    print("Expense added successfully!")


def read_income():
    records = []
    try:
        with open(INCOME_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                records.append(row)
    except FileNotFoundError:
        pass
    return records


def read_expenses():
    records = []
    try:
        with open(EXPENSE_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                records.append(row)
    except FileNotFoundError:
        pass
    return records


def view_income():
    records = read_income()

    print("\n---------- INCOME ----------")
    if not records:
        print("No income records found.")
        return

    print(f"{'Date':<15}{'Source':<25}{'Amount':>10}")
    print("-" * 50)

    for row in records:
        print(f"{row['Date']:<15}{row['Source']:<25}₹{float(row['Amount']):>8.2f}")


def view_expenses():
    records = read_expenses()

    print("\n---------- EXPENSES ----------")
    if not records:
        print("No expense records found.")
        return

    print(f"{'Date':<15}{'Name':<20}{'Category':<15}{'Amount':>10}")
    print("-" * 60)

    for row in records:
        print(
            f"{row['Date']:<15}"
            f"{row['Name']:<20}"
            f"{row['Category']:<15}"
            f"₹{float(row['Amount']):>8.2f}"
        )


def calculate_totals():
    income = read_income()
    expenses = read_expenses()

    total_income = sum(float(row["Amount"]) for row in income)
    total_expenses = sum(float(row["Amount"]) for row in expenses)
    balance = total_income - total_expenses

    return total_income, total_expenses, balance


def show_summary():
    total_income, total_expenses, balance = calculate_totals()

    print("\n---------- MONTHLY SUMMARY ----------")
    print(f"Total Income    : ₹{total_income:.2f}")
    print(f"Total Expenses  : ₹{total_expenses:.2f}")
    print(f"Remaining Money : ₹{balance:.2f}")

    if balance > 0:
        print("Status          : You have money remaining.")
    elif balance == 0:
        print("Status          : Income and expenses are equal.")
    else:
        print("Status          : You have spent more than your income.")


def spending_analysis():
    expenses = read_expenses()

    print("\n---------- SPENDING ANALYSIS ----------")
    if not expenses:
        print("No expense records found.")
        return

    category_totals = {}

    for row in expenses:
        category = row["Category"]
        amount = float(row["Amount"])

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\nSpending by category:")
    for category, amount in category_totals.items():
        print(f"{category:<15} ₹{amount:.2f}")

    highest_category = max(category_totals, key=category_totals.get)
    highest_amount = category_totals[highest_category]

    print(f"\nHighest spending category: {highest_category}")
    print(f"Amount spent: ₹{highest_amount:.2f}")


def check_budget():
    total_income, total_expenses, balance = calculate_totals()

    print("\n---------- BUDGET CHECK ----------")
    if total_income == 0:
        print("Please add income before checking your budget.")
        return

    budget = get_positive_amount("Enter your budget limit: ₹")

    print(f"\nBudget Limit : ₹{budget:.2f}")
    print(f"Spent        : ₹{total_expenses:.2f}")

    if total_expenses < budget:
        remaining = budget - total_expenses
        print("Status       : Within budget")
        print(f"Remaining    : ₹{remaining:.2f}")
    elif total_expenses == budget:
        print("Status       : You have reached your budget limit.")
    else:
        extra = total_expenses - budget
        print("Status       : Budget exceeded")
        print(f"Extra spent  : ₹{extra:.2f}")


def main():
    setup_files()

    while True:
        print("\n======================================")
        print("   PERSONAL EXPENSE & BUDGET ANALYZER")
        print("======================================")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Income")
        print("4. View Expenses")
        print("5. Show Summary")
        print("6. Spending Analysis")
        print("7. Check Budget")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_income()
        elif choice == "4":
            view_expenses()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            spending_analysis()
        elif choice == "7":
            check_budget()
        elif choice == "8":
            print("Thank you for using the Personal Expense & Budget Analyzer!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
