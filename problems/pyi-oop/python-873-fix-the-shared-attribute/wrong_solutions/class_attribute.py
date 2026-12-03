# Expected verdict: WA
# Bug: `history = []` at class level is shared by every account
# Bug (vi): `history = []` ở cấp class được dùng chung cho mọi tài khoản
class Account:
    history = []

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        self.history.append(amount)
