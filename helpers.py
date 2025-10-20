import csv
import os
# reads back the saved data into program

def get_file():
    while True:
        filepath = input("\nFile?\n").lower().strip()
        expenses = load(filepath)
        if expenses is not None:  # file exists or user created a new one
            return filepath, expenses
        print("Please try entering a valid file path.\n")


def load(file):
    exp = []
    if not os.path.exists(file):
        print(f"file : '{file}' cant find the file\n")
        answer = input("Do do you want to make a new empty one? (yes/no)\n")

        if answer.lower() in ('yes','ye','yep'):
            with open(file, "w", newline="") as csvfile:
                pass
            return exp

        elif answer.lower() in ('no','nope','n'):
            print("Sure try entering a new filepath")
        return None


    with open(file , "r") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            exp.append(row)

    if len(exp) == 0:
            print("\n The file is empty \n")

    return exp

# writes expenses to file
def save(file, expenses):
    existing = load(file)
    with open (file , "a", newline="") as csvfile:
        writer = csv.writer(csvfile)

        for row in expenses:
            if row not in existing:
                writer.writerow(row)
    return expenses


# collects info (amount, category, description) adds to memory
def add_expense(file,expenses):
    while True:
        try:
            amount = float(input("How much did you spend?\n"))
            break
        except ValueError:
            print("invalid choice try again.\n")


    while True:
        try:
            cat = input("Was it food , transport etc: \n").lower().strip()
            if cat.isalpha():
                break
        except ValueError:
            print("invalid choice try again\n ")

    while True:
        try:
            desc = input("Give a description of your expense\n ").lower().strip()
            if len(desc) > 0 :
                break
        except ValueError:
            print("Description cannot be empty.\n ")

    while True:
            date = input("Enter the day you bought the item (YYYY-MM-DD)\n ").strip()
            try:
                year , month , date = map(int, date.split("-"))
                break
            except ValueError:
                print("Invalid date format. Use YYYY-MM-DD.\n ")
    new = []

    new.extend([amount,cat,desc,date])

    save(file,[new])
    print("Expense added!\n")


# dispplays every expense in a clean list
def view_expense(filepath,expenses):
    if len(expenses) == 0:
        return

    print(f"{'No.':>3} | {'Amount':>8} | {'Category':<12} | {'Description':<25} | {'Date':<10}")
    print('-' * 70)

    for i , row in enumerate(expenses , 1):
            amount, category, description, date = row
            print(f"{i:>1}. {amount:>8} | {category:<12} | {description:<25} | {date:<10}\n")


# calculates totals by category
def summary(expenses):
    if len(expenses) == 0:
        return

    total = 0
    for row in expenses:
        try:
            total += float(row[0])
        except ValueError:
            continue

    print(f"Total spent: {total:.2f}\n")