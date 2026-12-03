class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True


class SavingsAccount(Account):
    FEE = 10_000
    MAX_WITHDRAWALS = 2

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.withdrawals = 0

    def withdraw(self, amount):
        if self.withdrawals >= self.MAX_WITHDRAWALS or amount + self.FEE > self.balance:
            return False
        self.balance -= amount + self.FEE
        self.withdrawals += 1
        return True
