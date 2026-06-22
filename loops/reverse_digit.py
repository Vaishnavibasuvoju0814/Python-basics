digit = int(input())
reverse = ""

if digit == 0:
    reverse = 0
else:
    while digit > 0:
        last_digit = digit % 10
        reverse = reverse + str(last_digit)
        digit = digit // 10
        
print(reverse)