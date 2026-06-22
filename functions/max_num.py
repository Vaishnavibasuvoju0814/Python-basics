a = int(input("Enter a :"))
b = int(input("Enter b :"))

def max(a,b):
    if a > b:
        return a
    else:
        return b
    
print(f"Max of {a} and {b} is {max(a,b)}")