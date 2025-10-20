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
    with open (file , "a") as csvfile:
        writer = csv.writer(csvfile)

        for expense in expenses:
            if expense not in existing:
                writer.writerow(expense)
    return expenses


# collects info (amount, category, description) adds to memory
def add_expense():
    pass

# dispplays every expense in a clean list
def view_expense():
    pass

# calculates totals by category
def summary():
    pass
