# Income tax

last_name = input("Enter your last name: ")
dependents = int(input("Enter the number of dependents: "))
gross_income = float(input("Enter your gross income: "))

# Adjusted gross income = gross income - (dependents x $12,000)
adjusted_gross_income = gross_income - dependents * 12000

# Pick the tax rate
if adjusted_gross_income > 50000:
    tax_rate = 0.20
else:
    tax_rate = 0.10

income_tax = adjusted_gross_income * tax_rate

# If the tax came out below 0, the minimum tax is $100
if income_tax < 0:
    income_tax = 100.00

print()
print(f"Last name:             {last_name}")
print(f"Gross income:          ${gross_income:,.2f}")
print(f"Dependents:            {dependents}")
print(f"Adjusted gross income: ${adjusted_gross_income:,.2f}")
print(f"Income tax:            ${income_tax:,.2f}")
