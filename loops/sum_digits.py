digit = int(input())
sum = 0

if digit ==  0:
    sum = 0
else:
    while digit > 0:
        _last_digit = digit % 10
        sum = sum + _last_digit
        digit = digit // 10
        
print(sum)
