n = int(input())
# Upper curves
for row in range(n // 2, n + 1, 2):
    # Left spaces
    for col in range(1, n - row, 2):
        print(" ", end="")
    # Left lobe border
    for col in range(1, row + 1):
        if col == 1 or col == row:
            print("*", end="")
        else:
            print(" ", end="")
    # Center dip spaces
    for col in range(1, n - row + 1):
        print(" ", end="")
    # Right lobe border
    for col in range(1, row + 1):
        if col == 1 or col == row:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Lower inverted triangle border
for row in range(n, 0, -1):
    # Leading spaces
    for col in range(row, n):
        print(" ", end="")
    # Bottom V-shape border
    for col in range(1, row * 2):
        if col == 1 or col == (row * 2 - 1):
            print("*", end="")
        else:
            print(" ", end="")
    print()
