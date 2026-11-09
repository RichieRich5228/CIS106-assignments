# Item A or B pricing

item = input("Enter the item (A or B): ")
quantity = int(input("Enter the quantity: "))

# Only A needs a check. Anything else is treated as B.
if item == "A":
    unit_price = 10.00
else:
    unit_price = 20.00

extended_price = quantity * unit_price

print()
print(f"Item:           {item}")
print(f"Unit price:     ${unit_price:,.2f}")
print(f"Extended price: ${extended_price:,.2f}")