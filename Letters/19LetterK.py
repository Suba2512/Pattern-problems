n=int(input())
if n%2==0:
    c=n//2
else:
    c=n//2+1
for i in range(n):
    for j in range(c):
        if j==0 or (i!=n//2 and (i==n//2-j or i==n//2+j)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()