def compute_discount(quantity, price, discount_rate):
    """Return (discount_amount, discounted_price). discount_rate is a percent, e.g. 10."""
    subtotal = quantity * price
    discount_amount = subtotal * discount_rate / 100
    discounted_price = subtotal - discount_amount
    return discount_amount, discounted_price


def main():
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    rate = float(input("Enter discount rate (%): "))

    discount_amount, discounted_price = compute_discount(quantity, price, rate)

    print(f"Quantity: {quantity}")
    print(f"Price: ${price:,.2f}")
    print(f"Discount amount: ${discount_amount:,.2f}")
    print(f"Discounted price: ${discounted_price:,.2f}")


if __name__ == "__main__":
    main()