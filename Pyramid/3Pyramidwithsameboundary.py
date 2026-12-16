n=int(input())
c=n-1
num=0
for i in range(n):
  for j in range((2*n)-1):
    d=abs(j-c)
    if d<=i:
      num=(i-d)+1+i
      print(num,end=" ")
    else:
      print(" ",end=" ")
    num+=1
  print()