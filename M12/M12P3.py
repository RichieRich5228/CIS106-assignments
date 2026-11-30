# load names and scores from a file, then find the highest
# and lowest score (without using max() or min()).

def load_scores(filename):
    """Read lines like 'Smith,88' into two parallel lists."""
    names = []
    scores = []
    file = open(filename, "r")
    for line in file:
        parts = line.strip().split(",")
        names.append(parts[0])
        scores.append(int(parts[1]))   # convert text "88" to number 88
    file.close()
    return names, scores


def find_highest(scores):
    """Return the POSITION of the highest score."""
    high_var = 0
    high_index = 0
    index = 0
    while index < len(scores):
        if scores[index] > high_var:
            high_var = scores[index]
            high_index = index
        index = index + 1
    return high_index


def find_lowest(scores):
    """Return the POSITION of the lowest score."""
    low_var = 999
    low_index = 0
    index = 0
    while index < len(scores):
        if scores[index] < low_var:
            low_var = scores[index]
            low_index = index
        index = index + 1
    return low_index


def display_high_low(names, scores):
    h = find_highest(scores)
    l = find_lowest(scores)
    print("Highest:", names[h], scores[h])
    print("Lowest: ", names[l], scores[l])


if __name__ == "__main__":
    last_names, exam_scores = load_scores("scores.txt")
    display_high_low(last_names, exam_scores)
