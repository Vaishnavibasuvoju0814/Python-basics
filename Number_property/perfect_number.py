num = int(input("Enter Num:"))

def prefect(num):
    result = 0
    for i in range(1,num-1):
        if num % i == 0:
            result = result + i
    
    if result == num:
        print(f"{num} is perfect Number")
    else:
        print(f"{num} is Not perfect")
            
prefect(num)
        