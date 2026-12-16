n=8
for i in range(n):
  for j in range(n):
    if (i!=0 and j==n-2) or (i==n-2 and j!=0 and j!=n-1):
      print(" ",end=" ")
    else:
      print("*",end=" ")
  print()