class Car:
    def __init__(self,brand,year,model):
        self.brand=brand
        self.year=year
        self.model=model
    def display(self):
        print(f"Car brand is {self.brand} which is {self.model} manufactored in {self.year}")
        

brand = input("Enter brand:")       
year = input("Year:")
model = input("Model:")
c1= Car(brand,year,model)
c1.display()
