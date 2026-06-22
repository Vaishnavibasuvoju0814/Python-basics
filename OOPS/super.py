# class User:
#     def __init__(self):
#         print("User Created")
        
# class Admin(User):
#     def __init__(self):
#         super().__init__()
#         print("Admin Created")

# a = Admin()

class Person:
    def __init__(self,Name):
        self.Name=Name
        
    def show(self):
        print("This is Person method")

class Student(Person):
    def __init__(self,Name,Roll_no):
        super().__init__(Name)
        self.Roll_no = Roll_no
    def show(self):
        super().show()
        print(f"This Student Method where in {self.Name} and {self.Roll_no}")
    
s= Student("Vaishu",21)
s.show()
