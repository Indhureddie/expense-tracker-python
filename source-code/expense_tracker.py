import json

# File to store expenses
EXPENSE_FILE = "expenses.json"


# Load expenses from file
def load_expenses():
    try:
        with open(EXPENSE_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# Save expenses to file
def save_expenses(expenses):
    with open(EXPENSE_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense(date, amount, description, category):
    expense = {
        "date": date,
        "amount": amount,
        "description": description,
        "category": category
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded.")
        return

    print("\nRecorded Expenses:")
    for expense in expenses:
        print(expense)


# Summarize expenses
def summarize_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded.")
        return

    summary = {}

    for expense in expenses:
        month = expense["date"][:7]   # Extract YYYY-MM
        category = expense["category"]
        amount = float(expense["amount"])

        if month not in summary:
            summary[month] = {}

        if category not in summary[month]:
            summary[month][category] = 0

        summary[month][category] += amount


    for month, categories in summary.items():
        print(f"\nSummary for {month}:")

        for category, total in categories.items():
            print(f"{category}: ${total:.2f}")


# Main menu
def main():

    while True:

        print("\nExpense Tracker Menu")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summarize Expenses")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":

            date = input("Enter date (YYYY-MM-DD): ")
            amount = input("Enter amount: ")
            description = input("Enter description: ")
            category = input("Enter category: ")

            add_expense(date, amount, description, category)


        elif choice == "2":

            view_expenses()


        elif choice == "3":

            summarize_expenses()


        elif choice == "4":

            print("Exiting Expense Tracker...")
            break


        else:

            print("Invalid choice. Please try again.")



# Run program
if __name__ == "__main__":
    main()
