# Base class
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # private variable (encapsulation)

    def deposit(self, amount):
        self.__balance += amount
        print(f"{self.owner} deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds!")
        else:
            self.__balance -= amount
            print(f"{self.owner} withdrew {amount}. New balance: {self.__balance}")

    def get_balance(self):
        return self.__balance

# Child class: SavingsAccount
class SavingsAccount(Account):
    def add_interest(self, rate):
        interest = self.get_balance() * rate / 100
        self.deposit(interest)
        print(f"Interest of {interest} added to {self.owner}'s account.")

# Child class: CheckingAccount
class CheckingAccount(Account):
    def withdraw(self, amount):
        fee = 1  # small transaction fee
        total = amount + fee
        if total > self.get_balance():
            print("Insufficient funds including fee!")
        else:
            super().withdraw(total)
            print(f"Including a fee of {fee}.")

# Create objects
acc1 = SavingsAccount("Alice", 1000)
acc2 = CheckingAccount("Bob", 500)

# Exercise
acc1.deposit(200)
acc1.add_interest(5)
acc1.withdraw(50)

acc2.deposit(100)
acc2.withdraw(50)
acc2.withdraw(600)  # try withdrawing more than balance
