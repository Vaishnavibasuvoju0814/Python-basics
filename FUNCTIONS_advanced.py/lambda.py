# # # # # def square(x):
# # # # #     return x * x
# # # # square = lambda x : x * x
# # # # print(square(5))

# # # # def add(a, b):
# # # #     return a + b
# # # add = lambda a,b : a + b
# # # print(add(2,3))

# # cube = lambda x : x ** 3
# # print(cube(3))

# even = lambda a : a % 2 == 0
# print(even(1))

# max = lambda x,y : x > y
# print(max(2,3))

# double = lambda x : x + x
# print(double(5))

# pos = lambda x : x > 0
# print(pos(10))

# last_ch = lambda str : str[-1]
# print(last_ch("hello"))

largest = lambda x,y,z : x if x>y and x>z else y if y>z and y > x else z
print(largest(1,2,3))