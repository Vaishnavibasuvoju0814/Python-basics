#method -1 using While
num = int(input("Enter your Number:"))
position = 0
count = 0
while num > 0:
    digit = num % 10
    if position % 2 == 0:
        count = count + 1
        
    position += 1

    num = num // 10
    
    
print(count)
    