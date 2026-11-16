# Interest over 5 years
# The outer while loop lets the user run the program again and again.

again = "y"

while again.lower() == "y":
    # Get the starting values from the user
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter interest rate: "))

    # Print the headings
    print()
    print("Year    Beginning        Ending")
    print("         Balance        Balance")

    balance = principal       # balance changes each year
    total_interest = 0        # running total of interest earned

    # The for loop runs 5 times: year = 1, 2, 3, 4, 5
    for year in range(1, 6):
        beginning = balance               # what we start the year with
        interest = beginning * rate       # annual interest = principal x rate
        ending = beginning + interest     # ending balance
        total_interest = total_interest + interest

        # :>12,.2f means: right-align in 12 spaces, commas, 2 decimals
        print(f"{year:<6} ${beginning:>12,.2f} ${ending:>12,.2f}")

        balance = ending                  # ending balance becomes next year's beginning

    print()
    print(f"Total interest earned: ${total_interest:,.2f}")
    print()

    again = input("Run again? (y/n): ")