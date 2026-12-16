expenses = []
while True :
    amount = input("enter an expense, or type 'done' : ")

    if amount.lower() == 'done':
        break 

    try: 
        amount = float(amount)
        expenses.append(amount)
    except ValueError:
        print("please enter a valid number ,like 4.50")
        continue

    expenses.append(amount)
    print("Expenses added!")

print("\n your expenses :")
for expense in expenses:
    print(f"${expense:.2f}")

print(f"Total expenses: ${sum(expenses):.2f}")
