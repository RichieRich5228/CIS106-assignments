"""Gross pay with job-code rates and overtime."""

SIGNAL = "done"
RATES = {"L": 25.0, "A": 30.0, "J": 50.0}
OVERTIME_THRESHOLD = 40
OVERTIME_MULTIPLIER = 1.5


def get_pay_rate(job_code):
    """Return hourly rate for a job code (0 if the code is invalid)."""
    return RATES.get(job_code.strip().upper(), 0.0)


def compute_gross_pay(rate, hours):
    """Straight time up to 40 hours, time and a half after that."""
    if hours > OVERTIME_THRESHOLD:
        overtime = hours - OVERTIME_THRESHOLD
        return rate * OVERTIME_THRESHOLD + rate * OVERTIME_MULTIPLIER * overtime
    return rate * hours


def read_hours(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a non-negative number.")


def main():
    total_gross = 0.0
    name = input(f"Enter employee last name (or '{SIGNAL}' to stop): ")
    while name.strip().lower() != SIGNAL:
        code = input("Enter job code (L, A, J): ")
        while get_pay_rate(code) == 0.0:
            print("Invalid job code.")
            code = input("Enter job code (L, A, J): ")
        hours = read_hours("Enter hours worked: ")
        gross = compute_gross_pay(get_pay_rate(code), hours)
        total_gross += gross
        print(f"Employee: {name}  Gross pay: ${gross:,.2f}")
        name = input(f"Enter employee last name (or '{SIGNAL}' to stop): ")
    print(f"Total gross pay: ${total_gross:,.2f}")


if __name__ == "__main__":
    main()
