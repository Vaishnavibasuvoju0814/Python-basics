num = int(input())
smallest_digit =0
while num > 0:
    digit = num % 10
    if digit < smallest_digit:
        smallest_digit = digit
    num = num // 10
    
print(smallest_digit)