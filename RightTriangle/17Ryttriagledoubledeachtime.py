n=int(input())
for i in range(n):
    l=[]
    num=1
    for j in range(i+1):
        l.append(num)
        num*=2
    print(*l[::-1])