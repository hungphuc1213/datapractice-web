## Approach

1. `__repr__` must return a string.
2. `{x!r}` inserts `repr(x)` (adds quotes around text); `{x:,}` adds separators.

## Reference solution

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __repr__(self):
        return f"Account(owner={self.owner!r}, balance={self.balance:,})"
```

## Common mistakes

- owner without quotes: Account(owner=An, ...)
- balance without separators

## Try it yourself

Close this tab, rewrite `run_repr` from memory, **Run** it on the sample data and **Submit**.
