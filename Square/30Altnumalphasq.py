n = int(input())
for i in range(n):
    print(chr(65 + i), (2*n)-1 - i, chr(n + 65 + i), i + 1, sep=' ')