""" Each student has three grades; compute averages."""

grades = {
    "Richard Goodrich": [92, 88, 95],
    "Rich Goodrich": [85, 90, 80],
    "Richie Goodrich": [78, 82, 75],
    "Rick Goodrich": [88, 91, 86],
    "Ricky Goodrich": [95, 97, 99],
    "Dick Goodrich": [70, 65, 72],
    "R. Goodrich": [83, 79, 88],
    "Richard G. Goodrich": [91, 94, 89],
}

def student_averages(grade_dict):
    """Return a list of [name, average] pairs, one per student."""
    return [[name, sum(scores) / len(scores)] for name, scores in grade_dict.items()]


def class_averages(grade_dict):
    """Return a list of three class averages, one for each grade position."""
    if not grade_dict:
        return [0.0, 0.0, 0.0]
    count = len(grade_dict)
    totals = [0, 0, 0]
    for scores in grade_dict.values():
        for i in range(3):
            totals[i] += scores[i]
    return [t / count for t in totals]


def print_report(grade_dict):
    """Print each student's grades and average, then class averages."""
    averages = dict(student_averages(grade_dict))
    print(f"{'Student Name':<22}{'Grade 1':>9}{'Grade 2':>9}{'Grade 3':>9}{'Average':>10}")
    print("-" * 59)
    for name, scores in grade_dict.items():
        g1, g2, g3 = scores
        print(f"{name:<22}{g1:>9}{g2:>9}{g3:>9}{averages[name]:>10.1f}")
    print("-" * 59)
    c1, c2, c3 = class_averages(grade_dict)
    overall = sum(averages.values()) / len(averages)
    print(f"{'Class Average':<22}{c1:>9.1f}{c2:>9.1f}{c3:>9.1f}{overall:>10.1f}")


def main():
    print_report(grades)


if __name__ == "__main__":
    main()
