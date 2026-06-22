num = int(input())
position = 0
largest_digit = 0
while num > 0:
    digit = num % 10
    if position % 2 ==0:
        if digit > largest_digit:
            largest_digit = digit
    
    position += 1
    num = num // 10

print(largest_digit)