#Greatest of Two Num

a = int(input("a:"))
b = int(input("b:"))

if a>b:
    print(f"{a} is Greater than {b}")
else:
    print(f"{b} is greater than {a}")

#Greatest of Three num
a = int(input("a:"))
b = int(input("b:"))
c= int(input("c:"))

if a>b and a>c:
    print(f"{a} is Greater than {b} and {c}")
elif b>a and b>c:
    print(f"{b} is greater than {c} and {a}")
else:
    print(f"{c} is greater than {b} and {a}")



#Smallest of Two Num
a = int(input("a:"))
b = int(input("b:"))

if a<b:
    print(f"{a} is Smaller than {b}")
else:
    print(f"{b} is Smaller than {a}")

#Smallest of Three Num
a = int(input("a:"))
b = int(input("b:"))
c= int(input("c:"))

if a<b and a<c:
    print(f"{a} is Smaller than {b} and {c}")
elif b<a and b<c:
    print(f"{b} is smaller than {c} and {a}")
else:
    print(f"{c} is smaller than {b} and {a}")


