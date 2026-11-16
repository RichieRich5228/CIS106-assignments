# First 20 Fibonacci numbers (starting with 1, 1)

previous = 1   # the number before the current one
current = 1    # the current number

# The for loop runs 20 times, once for each number we display
for count in range(20):
    print(current)

    # The next number is the sum of the two before it
    next_number = previous + current

    # Shift forward: current becomes previous, next becomes current
    previous = current
    current = next_number