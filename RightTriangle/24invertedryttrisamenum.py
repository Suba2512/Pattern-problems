n=7
num=0
for i in range(n-1,-1,-1):
  num+=1
  for j in range(i+1):
    print(num,end=" ")
  print()