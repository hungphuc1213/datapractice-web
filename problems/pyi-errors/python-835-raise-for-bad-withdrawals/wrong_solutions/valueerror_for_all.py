# Expected verdict: WA
# Bug: raises ValueError for an insufficient balance too
# Bug (vi): raise ValueError cho cả trường hợp không đủ số dư
def withdraw(balance, amount):
    if amount <= 0 or amount > balance:
        raise ValueError("bad amount")
    return balance - amount
