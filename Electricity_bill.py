# electricity_bill.py

# Cost per unit
rate_per_unit = 25

# Input units consumed
units = float(input("Enter number of units consumed: "))

# Calculate total bill
total_bill = units * rate_per_unit

print(f"Total Electricity Bill: {total_bill:.2f}")
