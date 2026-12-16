n=int(input())
for i in range(n):
  for j in range(n):
    if j<n//2:
      if i>=j and i<n-j:
        if j%2==0:
          print(1,end=" ")
        else:
          print(0,end=" ")
      else:
        print(" ",end=" ")
    elif j==n//2:
      if i==n//2:
        print(1,end=" ")
      else:
        print(" ",end=" ")
    elif j>n//2:
      if j-(abs(j-(n//2))*2)<=i<=j:
        if j%2==0:
          if i%2==0:
            print(1,end=" ")
          else:
            print(0,end=" ")
        else:
          if i%2!=0:
            print(1,end=" ")
          else:
            print(0,end=" ")
      else:
        print(" ",end=" ")
  print()
#9
#1               1 
#1 0           1 0 
#1 0 1       1 0 1 
#1 0 1 0   1 0 1 0 
#1 0 1 0 1 0 1 0 1 
#1 0 1 0   1 0 1 0 
#1 0 1       1 0 1 
#1 0           1 0 
#1               1 


