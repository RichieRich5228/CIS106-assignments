#   parallel arrays. names[0] goes with scores[0], etc.

def display_names(names, scores):
    index = 0
    while index < len(names):
        print(names[index], scores[index])
        index = index + 1


def display_reverse(names, scores):
    index = len(names) - 1
    while index >= 0:
        print(names[index], scores[index])
        index = index - 1


if __name__ == "__main__":
    last_names = ["Goodrich", "Johnson", "Williams", "Brown", "Jones",
                  "Luna", "Miller", "Davis", "Rodriguez", "Martinez"]
    exam_scores = [88, 69, 75, 64, 99, 81, 57, 90, 73, 85]

    print("Names and scores in order:")
    display_names(last_names, exam_scores)
    print("\nNames and scores in reverse order:")
    display_reverse(last_names, exam_scores)