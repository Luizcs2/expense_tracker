from helpers import *

def main():

    expenses = load("expenses.csv")

    # add_expense(expenses, "test.csv")

    view_expense(expenses)
    summary(expenses)



main()