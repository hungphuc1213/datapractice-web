# Expected verdict: WA
# Bug: allows amount = 0 (uses < 0)
# Bug (vi): cho phép amount = 0 (dùng < 0)
class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientBalance("no money")
    return balance - amount
