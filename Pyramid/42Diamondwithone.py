n=int(input())
if n%2==0:
    c=n//2
else:
    c=n//2+1
for i in range(c):
    for j in range(n):
        if j==n//2-i or j==n//2+i:
            print(1,end=" ")
        else:
            print(" ",end=" ")
    print()
if n%2==0:
    d=c-1
else:
    d=c-2
for i in range(d,-1,-1):
    for j in range(n):
        if j==n//2-i or j==n//2+i:
            print(1,end=" ")
        else:
            print(" ",end=" ")
    print()
