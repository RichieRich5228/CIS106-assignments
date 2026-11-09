# CD interest rate

principle = float(input("Enter the principle amount: "))
years = int(input("Enter the years to maturity: "))

# 'and' means BOTH conditions must be true
if principle > 100000 and years == 5:
    rate = 0.06
elif principle >= 50000 and principle <= 100000 and years == 10:
    rate = 0.05
elif principle >= 50000 and principle <= 100000 and years == 5:
    rate = 0.04
else:                       # any other principle and years
    rate = 0.02

first_year_interest = principle * rate

# The % sign takes one character, so the rate line is one wider
# than the dollar lines. That keeps the decimal points lined up.
print()
print(f"{'Principle:':<22}${principle:>13,.2f} ")
print(f"{'Interest rate:':<22}{rate * 100:>14.2f}%")
print(f"{'First year interest:':<22}${first_year_interest:>13,.2f} ")