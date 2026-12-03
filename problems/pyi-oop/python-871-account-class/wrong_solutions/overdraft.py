# Expected verdict: WA
# Bug: withdraw allows a negative balance
# Bug (vi): withdraw cho phép số dư âm
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount
        return True
