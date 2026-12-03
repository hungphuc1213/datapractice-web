## Approach

1. Store balances in a dict on the object.
2. Validate everything before changing anything (no half-done transfer).

## Reference solution

```python
class Bank:
    def __init__(self):
        self.accounts = {}

    def open(self, name, amount):
        self.accounts[name] = amount
        return "ok"

    def deposit(self, name, amount):
        self.accounts[name] += amount
        return "ok"

    def transfer(self, a, b, amount):
        if a not in self.accounts or b not in self.accounts:
            return "unknown_account"
        if self.accounts[a] < amount:
            return "insufficient"
        self.accounts[a] -= amount
        self.accounts[b] += amount
        return "ok"

    def balances(self):
        return {n: self.accounts[n] for n in sorted(self.accounts)}
```

## Common mistakes

- takes the money from a even when b does not exist
- allows transfers larger than the balance

## Try it yourself

Close this tab, rewrite `run_bank` from memory, **Run** it on the sample data and **Submit**.
