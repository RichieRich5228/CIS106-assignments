""" Student names and grades in a dictionary, with class average."""

grades = {
    "Richard Goodrich": 92,
    "Rich Goodrich": 85,
    "Richie Goodrich": 78,
    "Rick Goodrich": 88,
    "Ricky Goodrich": 95,
    "Dick Goodrich": 70,
    "R. Goodrich": 83,
    "Richard G. Goodrich": 91,
}


def class_average(grade_dict):
    """Return the average of all grades in the dictionary (0 if empty)."""
    if not grade_dict:
        return 0.0
    return sum(grade_dict.values()) / len(grade_dict)


def print_report(grade_dict):
    """Print names and grades in two columns, then the class average."""
    print(f"{'Student Name':<25}{'Grade':>6}")
    print("-" * 31)
    for name, grade in grade_dict.items():
        print(f"{name:<25}{grade:>6}")
    print("-" * 31)
    print(f"{'Class Average':<25}{class_average(grade_dict):>6.1f}")


def main():
    print_report(grades)


if __name__ == "__main__":
    main()
