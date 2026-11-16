# M7P4 - Gross pay for employees (time and a half over 40 hours)

total_gross_pay = 0
employee_count = 0

# First prompt (outside the loop). This is the loop control variable.
answer = input("Do you want to run this program? (Yes/No): ")

while answer.lower() == "yes" or answer.lower() == "y":
    last_name = input("Enter the employee last name: ")
    hours = float(input("Enter hours worked: "))
    rate = float(input("Enter rate of pay: "))

    if hours > 40:
        # 40 regular hours plus overtime hours at 1.5 times the rate
        overtime_hours = hours - 40
        gross_pay = (40 * rate) + (overtime_hours * rate * 1.5)
    else:
        gross_pay = hours * rate

    print("Last name:", last_name)
    print("Gross pay: $" + format(gross_pay, ".2f"))

    total_gross_pay = total_gross_pay + gross_pay
    employee_count = employee_count + 1

    # Second prompt (inside the loop, at the bottom)
    answer = input("Do you want to do this again? (Yes/No): ")

# After the loop
if employee_count > 0:
    average_pay = total_gross_pay / employee_count
else:
    average_pay = 0

print("Total of all gross pay: $" + format(total_gross_pay, ".2f"))
print("Number of employees:", employee_count)
print("Average pay: $" + format(average_pay, ".2f"))
