import csv
import os
# reads back the saved data into program
def load(file):
    exp = []
    if not os.path.exists(file):
        print(f"file : '{file}' cant find the file")
        answer = input("Do do you want to make a new empty one? (yes/no) ")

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
def add_expense(file,expenses):
    amount = float(input("How much did you spend ?"))
    cat = input("Was it food , transport etc").lower()
    desc = input("Give a description of your expense").lower()
    date = input("Enter the day you bought the item")
    new = []

    new.extend([amount,cat,desc,date])

    save(file,[new])


# dispplays every expense in a clean list
def view_expense(expenses):
    if len(expenses) == 0:
        raise Exception ("Theres nothing down in your tracker try adding some")

    print(f"{'No.':>3} | {'Amount':>8} | {'Category':<12} | {'Description':<25} | {'Date':<10}")
    print('-' * 70)

    for i , row in enumerate(expenses , 1):
        amount, category, description, date = row
        print(f"{i:>1}. {amount:>8} | {category:<12} | {description:<25} | {date:<10}")


# calculates totals by category
def summary(expenses):

    sum = 0
    for row in expenses:
        if row[0].lower() == 'amount':
            continue
        amount = float(row[0])
        sum += amount
    print(sum)
