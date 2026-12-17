n=int(input())
if n%2==0:
    c=n//2
else:
    c=n//2+1
for i in range(c):
    for j in range(n+1):
        d=abs(c-j)
        if d<=i:
            print(1+(i-d),end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(c-2,-1,-1):
    for j in range(n+1):
        d=abs(c-j)
        if d<=i:
            print(1+(i-d),end=" ")
        else:
            print(" ",end=" ")
    print()