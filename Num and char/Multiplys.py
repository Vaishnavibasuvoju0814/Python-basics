#check whether a number is multiple of another number
# logic:
# when its multiple then it divides exactly and gives reminder 0

num = int(input("Enter num:"))
multiple = int(input("Enter multiple:"))

if num % multiple ==0:
    print(f"{num} is multiple of {multiple}")
else:
    print("Not multiple")