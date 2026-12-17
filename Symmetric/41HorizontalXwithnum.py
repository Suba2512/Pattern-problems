n=int(input())
if n%2==0:
    c=n//2
else:
    c=n//2+1
for i in range(c):
    for j in range(n+1):
        if j<=i:
            print(j+1,end=" ")
        elif j>=n-i:
            print(n+1-j,end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(c-2,-1,-1):
    for j in range(n+1):
        if j<=i:
            print(j+1,end=" ")
        elif j>=n-i:
            print(n+1-j,end=" ")
        else:
            print(" ",end=" ")
    print()

