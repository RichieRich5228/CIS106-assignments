# Book order with shipping

books = int(input("Enter the number of books to order: "))
cost_per_book = float(input("Enter the cost per book: "))

order_total = books * cost_per_book

# Over $50.00 ships free. $50.00 or under costs $25.
if order_total > 50.00:
    shipping = 0
else:
    shipping = 25.00

print()
print(f"Order total:     ${order_total:,.2f}")
print(f"Shipping charge: ${shipping:,.2f}")
