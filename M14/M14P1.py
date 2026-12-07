class Employee:
    """Simple employee class (based on the typical class-creation video)."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name}, Salary: ${self.salary:,.2f}")

    def compute_bonus(self, bonus_rate):
        """Return bonus = bonus_rate x salary. Rate is a decimal (0.10 = 10%)."""
        return bonus_rate * self.salary


if __name__ == "__main__":
    emp = Employee("Richard Goodrich", 60000)
    emp.display()
    rate = float(input("Enter bonus rate as a decimal (e.g. 0.10 for 10%): "))
    print(f"Bonus for {emp.name}: ${emp.compute_bonus(rate):,.2f}")