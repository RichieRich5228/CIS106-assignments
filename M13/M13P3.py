""" Load players and batting averages from a file into a dictionary."""

FILENAME = "players.txt"


def load_players(filename):
    """Read 'name,average' lines from a file and return {name: average}."""
    players = {}
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            name, average = line.rsplit(",", 1)
            players[name.strip()] = float(average)
    return players


def print_players(players):
    """Print the dictionary in two columns with a header."""
    print(f"{'Player Name':<25}{'Average':>8}")
    print("-" * 33)
    for name, average in players.items():
        print(f"{name:<25}{average:>8.3f}")


def main():
    print_players(load_players(FILENAME))


if __name__ == "__main__":
    main()
