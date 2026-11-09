# Employee bonus

last_name = input("Enter the employee last name: ")
salary = float(input("Enter the salary: "))
job_level = int(input("Enter the job level: "))

if job_level >= 10:
    bonus_rate = 0.25
elif job_level >= 5:        # 5 to 9
    bonus_rate = 0.20
else:                       # all others
    bonus_rate = 0.10

bonus = salary * bonus_rate

print()
print(f"{'Employee last name:':<20}{last_name:>14}")
print(f"{'Bonus:':<20}${bonus:>13,.2f}")
