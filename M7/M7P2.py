# M7P2 - Display numbers from a start value to a stop value
# using an increment value, with a while loop

start = int(input("Enter the start value: "))
stop = int(input("Enter the stop value: "))
increment = int(input("Enter the increment value: "))

number = start

while number <= stop:
    print(number)
    number = number + increment
