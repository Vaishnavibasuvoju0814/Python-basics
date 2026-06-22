class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 65:
            return "C"
        else:
            return "Fail"
    def display(self):
        print(f"{self.name}'s grade is {self.grade()}")
    
name = input("Name:")
marks = int(input("Marks:"))

s1 = Student(name,marks)
s1.display()