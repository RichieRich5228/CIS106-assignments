# load players and batting averages, display them,
# and search by last name in a while loop.

def load_players(filename):
    names = []
    averages = []
    file = open(filename, "r")
    for line in file:
        parts = line.strip().split(",")
        names.append(parts[0])
        averages.append(float(parts[1]))   # text -> decimal number
    file.close()
    return names, averages


def display_players(names, averages):
    index = 0
    while index < len(names):
        print(names[index], averages[index])
        index = index + 1


def search_player(names, target):
    """Return the position of target, or -1 if it is not there."""
    index = 0
    while index < len(names):
        if names[index] == target:
            return index
        index = index + 1
    return -1


if __name__ == "__main__":
    player_names, batting_averages = load_players("players.txt")
    display_players(player_names, batting_averages)

    print()
    answer = input("Enter a last name (or 'quit'): ")
    while answer != "quit":
        position = search_player(player_names, answer)
        if position != -1:
            print(player_names[position], batting_averages[position])
        answer = input("Enter a last name (or 'quit'): ")
