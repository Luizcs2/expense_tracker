from helpers import *

def main():

        # Load your test CSV
    test_expenses = load("test.csv")
    print(test_expenses)

    # Add a new expense
    new_expense = [["5.00", "Snacks", "Chocolate", "2025-10-20"]]

    # Save it to the test CSV
    save("test.csv", new_expense)

    # Load again to verify
    test_expenses = load("test.csv")
    print(test_expenses)



main()