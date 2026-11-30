# copy of problem 4, plus a "Name not found" message.

def load_players(filename):
    names = []
    averages = []
    file = open(filename, "r")
    for line in file:
        parts = line.strip().split(",")
        names.append(parts[0])
        averages.append(float(parts[1]))
    file.close()
    return names, averages


def display_players(names, averages):
    index = 0
    while index < len(names):
        print(names[index], averages[index])
        index = index + 1


def search_player(names, target):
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
        else:
            print("Name not found")          # <-- the only new part
        answer = input("Enter a last name (or 'quit'): ")
