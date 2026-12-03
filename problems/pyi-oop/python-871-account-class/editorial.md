## Approach

1. `self.balance` is the account's own balance; methods read and change it.
2. Check the amount before subtracting.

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
```

## Common mistakes

- withdraw allows a negative balance

## Try it yourself

Close this tab, rewrite `run_ops` from memory, **Run** it on the sample data and **Submit**.
