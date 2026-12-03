# Expected verdict: WA
# Bug: owner without quotes: Account(owner=An, ...)
# Bug (vi): owner không có dấu nháy: Account(owner=An, ...)
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __repr__(self):
        return f"Account(owner={self.owner}, balance={self.balance:,})"
