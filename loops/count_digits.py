digit = int(input("Enter digit"))

count = 0

if digit == 0:
    count =1
else:
    while digit > 0:
        digit = digit // 10
        count = count +1

print(count)
