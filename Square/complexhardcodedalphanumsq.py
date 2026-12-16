n = int(input())
num = 9
row = 0
for i in range(n):
    fi = chr(65 + i)
    temp=num
    num = num - row
    if num == i or num<0:
        sec = 'N'
        num = temp
        row = 1
    else:
        sec = str(num)
        row += 1
    third = chr(65 + n + i)
    digit = ord(third) % 10
    if i == n - 1:
        fourth = 2 * digit - 1
    elif i % 2 == 0:
        fourth = digit + 1
    else:
        fourth = digit - 1
    print(fi +" "+ sec +" "+ third +" "+ str(fourth))