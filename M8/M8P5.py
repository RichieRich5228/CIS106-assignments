# Tuition
# students.txt has 3 lines per student: last name, district code, credits.

IN_DISTRICT_RATE = 250.00
OUT_DISTRICT_RATE = 500.00

total_tuition = 0
student_count = 0

file = open("students.txt", "r")

print(f"{'Last Name':<12}{'Credits':>9}{'Tuition':>14}")

name = file.readline().strip()

while name != "":
    district = file.readline().strip().upper()   # "I" or "O"
    credits = int(file.readline().strip())

    # Pick the cost per credit based on the district code
    if district == "I":
        cost_per_credit = IN_DISTRICT_RATE
    else:
        cost_per_credit = OUT_DISTRICT_RATE

    tuition = credits * cost_per_credit
    total_tuition = total_tuition + tuition
    student_count = student_count + 1

    print(f"{name:<12}{credits:>9}{tuition:>14,.2f}")

    name = file.readline().strip()

file.close()

print()
print(f"Total tuition owed: ${total_tuition:,.2f}")
print(f"Number of students: {student_count}")