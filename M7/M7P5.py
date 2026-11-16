# M7P5 - Order discounts (25% if extended price is over 10000.00, else 10%)

total_discount = 0

# First prompt (outside the loop). This is the loop control variable.
answer = input("Do you want to run this program? (Yes/No): ")

while answer.lower() == "yes" or answer.lower() == "y":
    quantity = int(input("Enter the quantity: "))
    price = float(input("Enter the price of the item: "))

    extended_price = quantity * price

    if extended_price > 10000.00:
        discount_percent = 0.25
    else:
        discount_percent = 0.10

    discount_amount = extended_price * discount_percent
    total = extended_price - discount_amount

    print("Extended price: $" + format(extended_price, ".2f"))
    print("Discount amount: $" + format(discount_amount, ".2f"))
    print("Total: $" + format(total, ".2f"))

    total_discount = total_discount + discount_amount

    # Second prompt (inside the loop, at the bottom)
    answer = input("Do you want to do this again? (Yes/No): ")

# After the loop
print("Sum of all discounts: $" + format(total_discount, ".2f"))
