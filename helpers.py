import csv
import os
# reads back the saved data into program
def load(file):
    exp = []
    if not os.path.exists(file):
        print(f"file : '{file}' not found starting with empty list instead")
        return exp

    with open(file , "r") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            exp.append(row)

    if len(exp) == 0:
                 print("the expense file is empty, try filling it with some date")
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
def add_expense(expenses , file):
    amount = input("How much did you spend ?")
    cat = input("Was it food , transport etc").lower()
    desc = input("Give a description of your expense").lower()
    date = input("Enter the day you bought the item")
    new = []

    new.extend([amount,cat,desc,date])

    save(file,[new])


# dispplays every expense in a clean list
def view_expense():
    pass

# calculates totals by category
def summary():
    pass
