# main.py
from tracker import *

def menu():
    print("\n===== SMART EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Expense")
    print("4. Exit")

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        note = input("Enter note (optional): ")
        exp = add_expense(amount, category, note)
        print("Expense Added:", exp)

    elif choice == "2":
        exps = list_expenses()
        if not exps:
            print("No expenses found.")
        else:
            for e in exps:
                print(f"{e['id']}  |  ₹{e['amount']}  |  {e['category']}  |  {e['note']}  |  {e['date']}")

    elif choice == "3":
        print("Total Expense: ₹", total_expenses())

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")