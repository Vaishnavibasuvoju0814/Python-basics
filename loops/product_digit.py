digit = int(input("Enter digit"))
product = 1
if digit == 0:
    product=0
else:
    while digit>0:
        last_digit = digit % 10
        product = product * last_digit
        digit = digit // 10
        
print(product)