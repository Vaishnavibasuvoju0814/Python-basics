num = int(input())
position=0
sum = 0
while num > 0:
    digit = num % 10
    if position % 2 == 0:
        sum = sum + digit
    position+=1
    num = num // 10

print(sum)  