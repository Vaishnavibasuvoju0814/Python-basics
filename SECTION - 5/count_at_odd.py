# #method -1 using While
# num = int(input("Enter your Number:"))
# position = 0
# count = 0
# while num > 0:
#     digit = num % 10
#     if position % 2 != 0:
#         count = count + 1
        
#     position += 1

#     num = num // 10
    
    
# print(count)

# method 2 using for loop
num = input("enter your number:")
position = 0
count = 0
for i in range(len(num)):
    if i % 2 != 0:
        count = count + 1
    
    position +=1
    
print(count)
    
