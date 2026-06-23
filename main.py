expenses = []

for i in range(3):
    amount = int(input("Enter expense amount: "))
    expenses.append(amount)

total = 0

for expense in expenses:
    total = total + expense

print("Your expenses are:", expenses)
print("Total expense =", total)
