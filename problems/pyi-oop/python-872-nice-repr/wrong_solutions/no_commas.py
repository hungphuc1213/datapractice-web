# Expected verdict: WA
# Bug: balance without separators
# Bug (vi): balance không có dấu phân cách
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __repr__(self):
        return f"Account(owner={self.owner!r}, balance={self.balance})"
