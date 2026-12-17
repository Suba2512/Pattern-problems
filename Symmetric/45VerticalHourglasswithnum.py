n=int(input())
if n%2==0:
    c=n//2
    d=c-1
    centre=c
else:
    c=n//2+1
    d=c-2
    centre=c-1
for i in range(c):
    for j in range(n):
        if i<=j<=n-i-1:
            if j<centre:
                print(j-i+1,end=" ")
            else:
                print(n-j-i,end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(d,-1,-1):
    for j in range(n):
        if i<=j<=n-i-1:
            if j<c:
                print(j-i+1,end=" ")
            else:
                print(n-j-i,end=" ")
        else:
            print(" ",end=" ")
    print()