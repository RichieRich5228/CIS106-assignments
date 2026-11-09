# Appliance warranty

name = input("Enter the appliance name: ")
cost = float(input("Enter the appliance cost: "))

# Over $1,000 -> 10% warranty. $1,000 or less -> 5% warranty.
if cost > 1000:
    warranty = cost * 0.10
else:
    warranty = cost * 0.05

total = cost + warranty

print()
print(f"Appliance:     {name}")
print(f"Cost:          ${cost:,.2f}")
print(f"Warranty cost: ${warranty:,.2f}")
print(f"Total:         ${total:,.2f}")
