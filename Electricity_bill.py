# electricity_bill.py

rate_per_unit = 25
units = float(input("Enter number of units consumed: "))

total_bill = units * rate_per_unit

# Apply 10% discount if total bill exceeds 1000
if total_bill > 1000:
    discount = total_bill * 0.10
    total_bill -= discount
    print(f"Discount applied: {discount:.2f}")

print(f"Total Electricity Bill: {total_bill:.2f}")