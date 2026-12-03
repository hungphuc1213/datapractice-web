## Approach

1. Attributes set in `__init__` with `self.` belong to one object.
2. A mutable value defined in the class body is shared by all objects.

## Reference solution

```python
class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(amount)
```

## Common mistakes

- `history = []` at class level is shared by every account

## Try it yourself

Close this tab, rewrite `run_history` from memory, **Run** it on the sample data and **Submit**.
