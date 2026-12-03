## Approach

1. `class SavingsAccount(Account):` inherits everything; define only what changes.
2. `super().__init__(...)` runs the parent's constructor first.

## Reference solution

```python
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
```

## Common mistakes

- forgets the fee
- counts refused withdrawals towards the limit

## Try it yourself

Close this tab, rewrite `run_two_accounts` from memory, **Run** it on the sample data and **Submit**.
