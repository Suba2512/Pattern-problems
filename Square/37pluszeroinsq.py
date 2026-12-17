n=int(input())
if n%2==0:
    n+=1
for i in range(n):
    for j in range(n):
        if i==n//2 or j==n//2:
            print("*",end=" ")
        else:
            print("0",end=" ")
    print()