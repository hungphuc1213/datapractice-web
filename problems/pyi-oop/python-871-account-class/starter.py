class Account:
    def __init__(self, owner, balance=0):
        self.owner = ___
        self.balance = ___

    def deposit(self, amount):
        self.balance ___ amount

    def withdraw(self, amount):
        if amount > self.___:
            return False
        self.balance -= amount
        return True
