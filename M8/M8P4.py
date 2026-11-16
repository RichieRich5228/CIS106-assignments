# Orders
# orders.txt has 3 lines per order: item, quantity, price.

total_extended = 0
order_count = 0

file = open("orders.txt", "r")

print(f"{'Item':<10}{'Quantity':>10}{'Price':>10}{'Extended':>12}")

item = file.readline().strip()

while item != "":
    quantity = int(file.readline().strip())
    price = float(file.readline().strip())

    extended = quantity * price            # extended price = quantity x price
    total_extended = total_extended + extended
    order_count = order_count + 1          # count each order

    print(f"{item:<10}{quantity:>10}{price:>10,.2f}{extended:>12,.2f}")

    item = file.readline().strip()

file.close()

# Average = total divided by count (check count so we never divide by zero)
if order_count > 0:
    average = total_extended / order_count
else:
    average = 0

print()
print(f"Sum of extended prices: ${total_extended:,.2f}")
print(f"Number of orders: {order_count}")
print(f"Average order: ${average:,.2f}")