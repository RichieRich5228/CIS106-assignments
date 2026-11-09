# Part number lookup

# We read the part number as a string because we never do math on it,
# so every comparison below uses quotes: "10", not 10.
part_number = input("Enter the part number: ")
quantity = int(input("Enter the quantity: "))

if part_number == "10" or part_number == "55":
    unit_cost = 1.00
elif part_number == "99":
    unit_cost = 2.00
elif part_number == "80" or part_number == "70":
    unit_cost = 3.00
else:                       # all others
    unit_cost = 5.00

total_cost = quantity * unit_cost

print()
print(f"{'Part number:':<15}{part_number:>13}")
print(f"{'Cost per unit:':<15}${unit_cost:>11,.2f}")
print(f"{'Total cost:':<15}${total_cost:>11,.2f}")