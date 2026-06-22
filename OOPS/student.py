class Student:
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
        
    def display(self):
        print(f"Name:{self.name} and RollNo: {self.roll_no}")
    
name = input("Enter name:")
roll_no = input("Enter roll_no:")

s1 = Student(name,roll_no)
s1.display()

