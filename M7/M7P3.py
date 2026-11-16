# M7P3 - Exam score averages for students, using a while loop

student_count = 0

# First prompt (outside the loop). This is the loop control variable.
answer = input("Do you want to run this program? (Yes/No): ")

while answer.lower() == "yes" or answer.lower() == "y":
    last_name = input("Enter the last name: ")
    score1 = float(input("Enter exam score 1: "))
    score2 = float(input("Enter exam score 2: "))

    average = (score1 + score2) / 2

    print("Last name:", last_name)
    print("Average exam score:", average)

    student_count = student_count + 1

    # Second prompt (inside the loop, at the bottom)
    answer = input("Do you want to do this again? (Yes/No): ")

print("Number of students who entered data:", student_count)
