num = int(input())
reverse = ""
while num > 0:
    last_digit = num % 10
    reverse = reverse + str(last_digit)
    num =  num // 10

print(reverse)