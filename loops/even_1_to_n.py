# #print all even numbers from 1 - n

num = int(input())

# for i in range(2,num+1,2):
#     print(i)

for i in range(1,num+1):
    if i % 2==0:
        print(i)
