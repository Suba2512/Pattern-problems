n = 5
for row in range(n):
    for col in range(2*n-1):
        if col == n-1-row or col == n-1+row:
            print("*", end="")
        else:
            print(" ", end="")
    print()
for row in range(n-2,-1,-1):
    for col in range(2*n-1):
        if col == n-1-row or col == n-1+row:
            print("*", end="")
        else:
            print(" ", end="")
    print()