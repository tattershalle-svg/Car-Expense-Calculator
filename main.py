
# Car Expense Calculator
# Eli Tattershall
# December 2, 2026
# Calculates monthly and yearly vehicle expenses.

print("Welcome to the Car Expense Calculator!")
print("Calculate the cost of owning your car.")

payment = float(input("Monthly car payment: $"))
insurance = float(input("Monthly insurance: $"))
gas = float(input("Monthly gas expenses: $"))
maintenance = float(input("Monthly maintenance: $"))

monthly = payment + insurance + gas + maintenance
yearly = monthly * 12

print(f"\nTotal monthly expenses: ${monthly:.2f}")
print(f"Total yearly expenses: ${yearly:.2f}")
