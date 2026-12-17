
# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Karl Daniel P. De Mesa
# Description: Saves and loads expenses, cleans user input,
# and handles invalid numeric inputs.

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
    print("Made by: Karl Daniel P. De Mesa  |  Installment 7")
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

def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("\tPlease enter a number, e.g. 4.50")

def load_expenses():
    """Load saved expenses and return them as a list."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue

                try:
                    item, amount, category = line.strip().split(",")

                    expense = {
                        "item": item,
                        "amount": float(amount),
                        "category": category
                    }

                    expenses.append(expense)

                except ValueError:
                    continue

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses

def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]

            file.write(f"{item},{amount},{category}\n")

def add_expense(expenses):
    """Ask for expense details and add them to the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(f"\t{size_message(amount)}")

    save_expenses(expenses)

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

            print(f"\t{count}. {item} ({category}):\t${amount:.2f}")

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
    print(f"Subtotal:\t\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t\t${tax:.2f}")
    print(f"Grand total:\t\t${total:.2f}")

    if total > budget:
        print(f"Over budget by ${over_budget:.2f}!")
    elif total > ninety_percent_budget:
        print(f"Careful: only ${abs(over_budget):.2f} left.")
    else:
        print(f"Within budget. ${abs(over_budget):.2f} left.")

def main():
    """Run the expense tracker."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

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