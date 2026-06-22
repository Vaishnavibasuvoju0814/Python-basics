def armStrong(num):
    original = num
    result = 0

    while num > 0:
        digit = num % 10
        result = result + digit ** 3
        num = num // 10

    if result == original:
        print(f"{original} is Armstrong!")
    else:
        print(f"{original} is not Armstrong!")

num = int(input("Enter Num: "))
armStrong(num)