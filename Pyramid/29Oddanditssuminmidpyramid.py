n=int(input())
odd=1
for i in range(n):
    print(" "*(n-i),end=" ")
    if i==0:
        print(odd)
        odd+=2
        continue
    l=[]
    for j in range(2*i-1):
        l.append(odd)
        odd+=2
    mid=sum(l)
    for k in range(0,i-1):
        print(l[k],end=" ")
    print(mid,end=" ")
    for m in range(i-1,len(l)):
        print(l[m],end=" ")
    print()       
