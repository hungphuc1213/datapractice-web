class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientBalance(f"balance {balance} < {amount}")
    return balance - amount
