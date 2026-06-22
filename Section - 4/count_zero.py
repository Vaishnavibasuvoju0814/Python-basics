num = int(input())
zero_count = 0
while num > 0:
    digit = num % 10
    if digit == 0:
        zero_count = zero_count + 1
    num = num // 10

print(zero_count)