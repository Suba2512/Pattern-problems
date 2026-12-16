n=7
for i in range(n):
  for j in range(n-1):
    if i==0:
      print("0",end="")
      print(j,end=" ")
    else:
      print((i*10)+j,end=" ")
  print()
