num = int(input())
sum = 0
if num == 0:
    sum = 0
else:
    while num > 0:
        last_digit = num % 10
        sum = sum + last_digit
        num = num // 10


print(sum)
        