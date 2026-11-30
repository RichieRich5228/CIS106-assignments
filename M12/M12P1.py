# an array (list) of 10 last names, a display function,
# and a function that displays the names in reverse order.

def display_names(names):
    """Show every name, first to last."""
    index = 0
    while index < len(names):
        print(names[index])
        index = index + 1


def display_reverse(names):
    """Show every name, last to first (no reversed() or .reverse())."""
    index = len(names) - 1          # last position
    while index >= 0:
        print(names[index])
        index = index - 1           # walk backwards


if __name__ == "__main__":
    last_names = ["Goodrich", "Luna", "Williams", "Brown", "Jones",
                  "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]

    print("Names in order:")
    display_names(last_names)
    print("\nNames in reverse order:")
    display_reverse(last_names)
