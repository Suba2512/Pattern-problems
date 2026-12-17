n = int(input())
if n%2==0:
    c = n//2
else:
    c = n//2 + 1
for i in range(n//2 + 1):
    for j in range(n):
        if j < c:
            print(n//2 + 1 - min(i, j), end=" ")
        else:
            print(n//2 + 1 - min(i, n-1-j), end=" ")
    print()
for i in range(n//2 - 1, -1, -1):
    for j in range(n):
        if j < c:
            print(n//2 + 1 - min(i, j), end=" ")
        else:
            print(n//2 + 1 - min(i, n-1-j), end=" ")
    print()