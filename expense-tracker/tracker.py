
# Expense Tracker - Installment 6: Every Job a Function
# Author: Karl Daniel P. De Mesa
# Description: Uses functions and a list of records to track expenses.


def print_banner():
    """Display the program banner."""
    print("=" * 40)
    print("\t  EXPENSE TRACKER")
    print("\tKnow Your Expenses")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Display the goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Karl Daniel P. De Mesa  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the calculated tax."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for expense details and add them to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(f"\t{size_message(amount)}")


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        count = 0

        for expense in expenses:
            count += 1
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]

            print(f"\t{count}. {item} ({category}):\t${amount:.1f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and display totals and budget status."""
    count = len(expenses)
    subtotal = 0

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total - budget
    ninety_percent_budget = budget * 0.9

    print(f"Expenses:\t\t{count}")
    print(f"Subtotal:\t\t${subtotal:.1f}")
    print(f"Tax ({tax_percent}%):\t\t${tax:.1f}")
    print(f"Grand total:\t\t${total:.1f}")

    if total > budget:
        print(f"Over budget by ${over_budget:.1f}!")
    elif total > ninety_percent_budget:
        print(f"Careful: only ${abs(over_budget):.1f} left.")
    else:
        print(f"Within budget. ${abs(over_budget):.1f} left.")


def main():
    """Run the expense tracker."""
    print_banner()

    name = input("\nWhat's Your Name? ")
    tax_percent = float(input("Tax Rate %? "))
    budget = float(input("Your Budget? "))

    print(f"Welcome, {name}!")

    expenses = []
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("\tPlease choose 1, 2, 3 or 4.")


main()
