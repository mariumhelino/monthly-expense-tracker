print("Monthly Expense Tracker")

salary = float(input("Enter your salary: "))

rent = float(input("Enter rent expense: "))
food = float(input("Enter food expense: "))
transport = float(input("Enter transport expense: "))
leisure = float(input("Enter leisure expense: "))

total_expenses = rent + food + transport + leisure
remaining_money = salary - total_expenses

expenses = {
    "Rent": rent,
    "Food": food,
    "Transport": transport,
    "Leisure": leisure
}

highest_expense = max(expenses, key=expenses.get)

print("\nResults:")
print("Total expenses:", total_expenses)
print("Remaining money:", remaining_money)
print("Highest expense category:", highest_expense)
