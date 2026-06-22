print("Choose 1 for Addition")
print("Choose 2 for Subtraction")
print("Choose 3 for Multiplication")
print("Choose 4 for Division")

choice = int(input("Enter your choice: "))

a = int(input("Enter a: "))
b = int(input("Enter b: "))

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

match choice:
    case 1:
        print(f"Addition of {a} and {b} is {add(a, b)}")

    case 2:
        print(f"Subtraction of {a} and {b} is {sub(a, b)}")

    case 3:
        print(f"Multiplication of {a} and {b} is {mul(a, b)}")

    case 4:
        print(f"Division of {a} and {b} is {div(a, b)}")

    case _:
        print("Invalid Choice")