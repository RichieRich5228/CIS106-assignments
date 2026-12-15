"""Problem 1: Employee base class and Manager derived class."""
from M9P4 import get_pay_rate, compute_gross_pay


class Employee:
    """Employee paid by job-code rate with overtime (logic from M9P4.py)."""

    def __init__(self, last_name, job_code, hours):
        if get_pay_rate(job_code) == 0.0:
            raise ValueError(f"Invalid job code: {job_code!r}")
        if hours < 0:
            raise ValueError("Hours must be non-negative.")
        self.last_name = last_name
        self.job_code = job_code.strip().upper()
        self.hours = hours

    def gross_pay(self):
        return compute_gross_pay(get_pay_rate(self.job_code), self.hours)

    def __str__(self):
        return f"{self.last_name} ({self.job_code}): gross pay ${self.gross_pay():,.2f}"


class Manager(Employee):
    """Manager: an Employee plus a long term bonus of 40% of salary."""

    BONUS_RATE = 0.40

    def long_term_bonus(self):
        # The manager's salary is their gross pay from the base class.
        return self.BONUS_RATE * self.gross_pay()

    def __str__(self):
        return super().__str__() + f", long term bonus ${self.long_term_bonus():,.2f}"


def main():
    people = [
        Employee("Smith", "L", 38),
        Employee("Jones", "A", 45),      # includes overtime
        Manager("Garcia", "J", 40),
        Manager("Chen", "J", 50),        # includes overtime
    ]
    for p in people:
        print(("Manager:  " if isinstance(p, Manager) else "Employee: ") + str(p))


if __name__ == "__main__":
    main()
