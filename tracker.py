
# Expense Tracker - Installment 7
# Author: Tanya Anrachel M. Labanes
# Description: This program allows users to track their expenses and income.

def print_banner():
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tTrack your expenses and income with ease.")
    print("=" * 40)


def print_menu():
    print("\nMAIN MENU")
    print(" [1] Add an Expense")
    print(" [2] View all Expenses")
    print(" [3] Show total spent")
    print(" [4] Exit")


def calculate_tax(subtotal, tax_percent):
    tax = subtotal * (tax_percent / 100)
    return tax


def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt).strip())
            return number
        except ValueError:
            print("  Please enter a valid number.")


def load_expenses():
    expenses = []

    try:
        file = open("expenses.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            if len(parts) == 3:
                try:
                    amount = float(parts[1])

                    expense = {
                        "item": parts[0],
                        "amount": amount,
                        "category": parts[2]
                    }

                    expenses.append(expense)

                except ValueError:
                    continue

        file.close()
        print("Loaded", len(expenses), "saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    file = open("expenses.csv", "w")

    for expense in expenses:
        file.write(
            expense["item"] + "," +
            str(expense["amount"]) + "," +
            expense["category"] + "\n"
        )

    file.close()


def add_expense(expenses):
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("  " + size_message(amount))


def show_expenses(expenses):
    if len(expenses) == 0:
        print("  No expenses yet.")

    else:
        for i in range(len(expenses)):
            print(
                "  " + str(i + 1) + ". " +
                expenses[i]["item"] + " (" +
                expenses[i]["category"] + "): $" +
                format(expenses[i]["amount"], ".2f")
            )


def show_total(expenses, tax_percent, budget):
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal = subtotal + expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    gtotal = subtotal + tax
    over_budget = gtotal > budget
    left = budget - gtotal

    print("Expense Count:\t", count)
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand Total:\t${gtotal:.2f}")

    if over_budget:
        print(f"Over budget by: ${abs(left):.2f}!")

    elif gtotal > budget * 0.9:
        print(f"Careful: only ${left:.2f} left.")

    else:
        print(f"Within budget. ${left:.2f} left.")


def print_footer():
    print("-" * 40)
    print("Made by: Tanya Anrachel M. Labanes | Installment 7")
    print("=" * 40)


def main():
    print_banner()

    expenses = load_expenses()

    name = input("What is your name? ").strip().title()
    tax_percent = ask_number("Tax Rate %? ")
    budget = ask_number("Your Budget? ")

    print("Welcome, " + name + "!")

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
            print("Goodbye, " + name + "!")
            print_footer()

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
