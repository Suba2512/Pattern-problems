n=int(input())
num=1
for i in range(n):
    l=[]
    for j in range(i+1):
        l.append(num)
        num+=1
    print(*l[::-1])