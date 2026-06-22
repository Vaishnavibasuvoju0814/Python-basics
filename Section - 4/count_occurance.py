num = int(input("Enter a Number:"))
count_num = int(input("Provide num to count in Number:"))
count = 0
while num > 0:
    digit = num % 10
    if digit == count_num:
        count = count +1
    else:
        print("No reoccurance")
    num = num // 10
    
print(f"your digit {count_num} repeats {count} times")
    