class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        self.balance += self.balance * self.interest_rate

class CheckingAccount(Account):
    def withdraw(self, amount):
        if self.balance - amount >= -100:
            self.balance -= amount
        else:
            print("Overdraft limit reached")

a1 = SavingsAccount("John", 1000, 0.05)
a1.apply_interest()
print(a1.balance)

a2 = CheckingAccount("Mary", 200)
for i in range(3):
    a2.withdraw(100)
print(a2.balance)