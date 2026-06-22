#count number of digits in number
num = int(input())
count = 0
if num == 0:
    count = 1
else:
    while num > 0:
        last_digit = num % 10
        count = count + 1
        num = num // 10

print(count)