n=int(input())
for i in range(1,n+1):
  for j in range(n):
    if i<n:
      print(i+1,end=" ")
    else:
      print(1,end=" ")
  print()