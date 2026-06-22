class Laptop:
    def __init__(self, brand, price, ram):
        self.brand = brand
        self.price = price
        self.ram = ram

    def display(self):
        print(f"Brand : {self.brand}")
        print(f"Price : {self.price}/-")
        print(f"RAM   : {self.ram} GB")

    def upgrade_ram(self, new_ram):
        self.ram = new_ram


brand = input("Brand: ")
price = int(input("Price: "))
ram = int(input("RAM: "))

l1 = Laptop(brand, price, ram)

print("\nCurrent Laptop Details")
l1.display()

new_ram = int(input("\nEnter upgraded RAM: "))

l1.upgrade_ram(new_ram)

print("\nUpdated Laptop Details")
l1.display()