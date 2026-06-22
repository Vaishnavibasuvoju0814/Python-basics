file = open("data.txt","w")
file.write("hello babe")
file.close()

file = open("data.txt","r")
data = file.read()
print(data)
file.close()

file = open("data.txt","a")
file.write(",I am vaishuuuuuu")
file.close()

file = open("data.txt","r")
data = file.read()
print(data)
file.close()