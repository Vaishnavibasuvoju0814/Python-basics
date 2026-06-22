class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount_d):
        self.amount_d = amount_d
        self.balance = self.balance + self.amount_d
        return self.balance

    def withdraw(self, amount_w):
        self.amount_w = amount_w
        self.balance = self.balance - self.amount_w
        return self.balance

    def display_deposit(self, amount_d):
        print(f"Dear {self.name}, your balance after deposit is {self.deposit(amount_d)}")

    def display_withdraw(self, amount_w):
        print(f"Dear {self.name}, your balance after withdrawal is {self.withdraw(amount_w)}")


name = input("Enter Name: ")
balance = int(input("Enter balance: "))
amount_d = int(input("Amount to deposit: "))
amount_w = int(input("Amount to withdraw: "))

c1 = BankAccount(name, balance)

c1.display_deposit(amount_d)
c1.display_withdraw(amount_w)