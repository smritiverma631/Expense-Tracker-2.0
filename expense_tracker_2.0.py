import csv
import os

print("******TASK 3 NEW CODE IS RUNNING******")

FILE_NAME = 'expenses.csv'

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Date', 'Description', 'Amount','category'])

def add_expense(date, description, amount, category):
     with open(FILE_NAME, 'a', newline='') as file:
         writer = csv.writer(file)
         writer.writerow([date, description, amount, category])
     print("Expense added successfully!")

def view_expenses():
    with open(FILE_NAME, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

def total_expenses():
    total = 0
    with open(FILE_NAME, 'r') as file:
        reader = csv.reader(file)
        next(reader) 
        for row in reader:
            total += float(row[2])
    print("Total expenses=", total)
    
def search_category():
    category = input("Enter category to search: ")
    print("\nMatching Expenses:\n")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if row[3].lower() == category.lower():
                print(row)
                
def category_total():
    totals = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            category = row[3]
            amount = float(row[2])
            if category in totals:
                totals[category] += amount
            else:
                totals[category] = amount
    print("\nCategory-wise Total:\n")
    for category, total in totals.items():
        print(category, ":", total)
        
def monthly_spending():
    monthly_total = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            date = row[0]
            amount = float(row[2])
            parts = date.split("-")
            month = parts[1] + "-" + parts[2]
            if month in monthly_total:
                monthly_total[month] += amount
            else:
                monthly_total[month] = amount
    print("\nMonthly Spending:\n")
    for month, total in monthly_total.items():
        print(month, ":", total)

date = input("Enter the date (DD-MM-YYYY): ")
description = input("Enter expense description: ")
amount = input("Enter amount: ")
category = input("Enter category: ")
add_expense(date, description, amount, category)
view_expenses()
total_expenses()
search_category()
category_total()
monthly_spending()