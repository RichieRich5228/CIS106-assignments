# Employee bonuses
# employees.txt has 2 lines per employee: last name, then salary.

total_bonus = 0

file = open("employees.txt", "r")

print(f"{'Last Name':<12}{'Salary':>14}{'Bonus':>14}")

# Read the first line (a last name) before the loop starts
name = file.readline().strip()

# When readline() reaches the end of the file it gives "", so we stop
while name != "":
    salary = float(file.readline().strip())   # second line is the salary

    # Decide the bonus rate from the chart
    if salary >= 100000:
        rate = 0.20
    elif salary >= 50000:
        rate = 0.15
    else:
        rate = 0.10

    bonus = salary * rate
    total_bonus = total_bonus + bonus

    print(f"{name:<12}{salary:>14,.2f}{bonus:>14,.2f}")

    # Read the next employee's name
    name = file.readline().strip()

file.close()

print()
print(f"Total bonuses paid: ${total_bonus:,.2f}")