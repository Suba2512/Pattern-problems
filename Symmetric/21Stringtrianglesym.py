s="Python"
n=len(s)
for i in range(n):
  for j in range(i+1):
    print(s[j],end="")
  print()
for i in range(n-2,-1,-1):
  for j in range(i+1):
    print(s[j],end="")
  print()