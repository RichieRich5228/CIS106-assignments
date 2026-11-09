# Widget pricing by quantity, with 7% tax

quantity = int(input("Enter the quantity of widgets: "))

# Check the biggest tier first, then work down
if quantity > 10000:
    price = 10.00
elif quantity >= 5000:      # 5000 to 10000
    price = 20.00
else:                       # below 5000
    price = 30.00

extended_price = quantity * price
tax = extended_price * 0.07
total = extended_price + tax

# <16 = left-align the label in 16 spaces
# >14 = right-align the number in 14 spaces so the decimals line up
print()
print(f"{'Extended price:':<16}${extended_price:>14,.2f}")
print(f"{'Tax:':<16}${tax:>14,.2f}")
print(f"{'Total:':<16}${total:>14,.2f}")
