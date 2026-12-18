
# Expense Tracker - Installment 6
# Author: Tanya Anrachel M. Labanes
# Description: This program allows users to track their expenses and income.


def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tTrack your expenses and income with ease.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print(" [1] Add an Expense")
    print(" [2] View all Expenses")
    print(" [3] Show total spent")
    print(" [4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("-" * 40)
    print("Made by: " + name + " | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    tax = subtotal * (tax_percent / 100)
    return tax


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
    """Ask for an expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("  " + size_message(amount))


def show_expenses(expenses):
    """Display all saved expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        for i in range(len(expenses)):
            print(
                "  " + str(i + 1) + ". " +
                expenses[i]["item"] + " (" +
                expenses[i]["category"] + "):\t$" +
                format(expenses[i]["amount"], ".2f")
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display expense totals."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal = subtotal + expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    gtotal = subtotal + tax
    over_budget = gtotal > budget
    left = budget - gtotal

    print("Expense Count:\t", count)
    print("Subtotal:\t$" + format(subtotal, ".2f"))
    print("Tax (" + str(tax_percent) + "%):\t$" + format(tax, ".2f"))
    print("Grand Total:\t$" + format(gtotal, ".2f"))

    if over_budget:
        print("Over budget by: $", left * -1, "!")
    elif gtotal > budget * 0.9:
        print("Careful: only   $", left, "left.")
    else:
        print("Within budget.   $", left, "left.")


def main():
    """Run the expense tracker."""
    expenses = []

    print_banner()

    name = input("What is your name? ")
    tax_percent = float(input("Tax Rate %? "))
    budget = float(input("Your Budget? "))

    print("Welcome, ", name, "!")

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
            print("Goodbye, " + name + "!")
            print_footer(name)

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
