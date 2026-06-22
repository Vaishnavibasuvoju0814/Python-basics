#check whether perfect square or not

#square root 
#** 0.5 => root of num

num = int(input("Enter num:"))

root = int(num ** 0.5)


if root * root == num:
    print(f"{num} is perfect square")
else:
    print(f"{num} is not perfect square")


