n=int(input())
if n%2==0:
  c=n//2-1
  d=n-2
else:
  c=n//2
  d=n-1
for i in range(n):
  for j in range(n):
    if i<c and (j==i or j==d-i):
      print("*",end=" ")
    elif i>=c and j==c:
      print("*",end=" ")
    else:
      print(" ",end=" ")
  print()
      
      