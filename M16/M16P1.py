""" Discount calculator with a graphical input window.

The user enters a quantity, a price and a discount rate, then clicks
Calculate. The results are shown in the window in aligned columns.
"""

import tkinter as tk
from tkinter import messagebox


def compute_discount(quantity, price, discount_rate):
    """Return (discount_amount, discounted_price). discount_rate is a percent, e.g. 10."""
    subtotal = quantity * price
    discount_amount = subtotal * discount_rate / 100
    discounted_price = subtotal - discount_amount
    return discount_amount, discounted_price


def calculate():
    """Read the input fields, compute the discount and show the results."""
    try:
        quantity = int(quantity_entry.get())
        price = float(price_entry.get())
        rate = float(rate_entry.get())
    except ValueError:
        messagebox.showerror("Invalid input",
                             "Quantity must be a whole number. "
                             "Price and discount rate must be numbers.")
        return

    discount_amount, discounted_price = compute_discount(quantity, price, rate)

    # Build the results text with left-aligned labels and right-aligned values
    results = (f"{'Quantity:':<20}{quantity:>12}\n"
               f"{'Price:':<20}{'$' + format(price, ',.2f'):>12}\n"
               f"{'Discount amount:':<20}{'$' + format(discount_amount, ',.2f'):>12}\n"
               f"{'Discounted price:':<20}{'$' + format(discounted_price, ',.2f'):>12}")
    results_label.config(text=results)


# ----- Build the window -----
window = tk.Tk()
window.title("Discount Calculator")

# Quantity row
tk.Label(window, text="Enter quantity:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
quantity_entry = tk.Entry(window, width=15)
quantity_entry.grid(row=0, column=1, padx=10, pady=5)

# Price row
tk.Label(window, text="Enter price:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
price_entry = tk.Entry(window, width=15)
price_entry.grid(row=1, column=1, padx=10, pady=5)

# Discount rate row
tk.Label(window, text="Enter discount rate (%):").grid(row=2, column=0, padx=10, pady=5, sticky="w")
rate_entry = tk.Entry(window, width=15)
rate_entry.grid(row=2, column=1, padx=10, pady=5)

# Button that runs the calculation
calculate_button = tk.Button(window, text="Calculate", command=calculate)
calculate_button.grid(row=3, column=0, columnspan=2, pady=10)

# Results area (monospaced font keeps the columns lined up)
results_label = tk.Label(window, text="", font=("Courier", 11), justify="left")
results_label.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

window.mainloop()