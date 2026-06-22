# class A:
#     def show(self):
#         print("Hello")
# class B(A):
#     pass

# a = A()
# a.show()

# b= B()
# b.show()

#multilevel inheritance
class A:
    def show(self):
        print("Working")
class B(A):
    pass
class C(B):
    pass
b = B()
c = C()
b.show()
c.show()
