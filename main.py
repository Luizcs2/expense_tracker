from helpers import *

def main():


    print("Welcome to Expense Tracker\n")
    filepath, expenses = get_file()

    while True:
        choice = input("What would you like to do with the tracker (add, view ,summary,exit) of expenses\n").lower().strip()
        if choice == 'exit':
            print("\n Goodbye!")
            break

        expenses = load(filepath)


        if choice == 'add':
            add_expense(filepath,expenses)
        elif choice == 'view':
            view_expense(filepath,expenses)
        elif choice == 'summary':
            summary(expenses)
        else:
            print("Invalid choice ,try again.\n")

main()