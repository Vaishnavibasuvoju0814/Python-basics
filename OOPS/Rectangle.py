class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self . width = width
        
    def area(self):
        return self.length * self.width
    
length = int(input("Length:"))
width = int(input("Width:"))

r1 = Rectangle(length,width)
print(r1.area())