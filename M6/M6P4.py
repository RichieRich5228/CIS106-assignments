# Concert ticket pricing

tickets = int(input("Enter the number of tickets: "))

if tickets >= 25:
    price_per_ticket = 50.00
elif tickets >= 10:         # 10 to 24
    price_per_ticket = 60.00
elif tickets >= 5:          # 5 to 9
    price_per_ticket = 70.00
else:                       # less than 5
    price_per_ticket = 75.00

total_cost = tickets * price_per_ticket

print()
print(f"{'Tickets:':<18}{tickets:>10,}   ")
print(f"{'Price per ticket:':<18}${price_per_ticket:>9,.2f}")
print(f"{'Total cost:':<18}${total_cost:>9,.2f}")