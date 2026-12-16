n = 4
center = n - 1 
for i in range(n): 
    for j in range(2 * n - 1):  
        d = abs(j - center)
        if d <= i:
             l = chr(ord("A") + (i - d))
             print(l, end=" ")
        else:
            print(" ", end=" ")
    print()