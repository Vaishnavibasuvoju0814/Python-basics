num = int(input("Enter num:"))
#divisible by 5
if num % 5 ==0:
    print(f"{num} is divisible by 5")
else:
    print(f"{num} is not divisible by 5")


num = int(input("Enter num for 7 divisibility:"))
#divisible by 7
if num % 7 ==0:
    print(f"{num} is divisible by 7")
else:
    print(f"{num} is not divisible by 7")

#divisibility by 5 and 11
num = int(input("Enter num fo 5 and 11 divisibility:"))
if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by 5 and 11")
else:
    print(f"{num} is  not divisible by 5 and 11")
    