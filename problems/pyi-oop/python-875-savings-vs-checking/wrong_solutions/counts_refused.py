# Expected verdict: WA
# Bug: counts refused withdrawals towards the limit
# Bug (vi): tính cả lần rút bị từ chối vào giới hạn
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
    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.withdrawals = 0

    def withdraw(self, amount):
        self.withdrawals += 1
        if self.withdrawals > 2 or amount + 10_000 > self.balance:
            return False
        self.balance -= amount + 10_000
        return True
