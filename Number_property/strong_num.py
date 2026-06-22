def strong(num):
    original = num
    result = 0
    while num > 0:
        digit = num % 10
        
        fact = 1
        for i in range(1, digit +1):
            fact = fact * i
            
        result = result + fact
        num = num // 10
    
    if original == result:
        print("strong")
    else:
        print("Not Strong")
        
num = int(input("Enter num :"))
strong(num)
    