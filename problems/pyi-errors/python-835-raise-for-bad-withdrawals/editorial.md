## Approach

1. Define `class InsufficientBalance(Exception): pass`.
2. Check the rules in order and `raise` the right exception.
3. Return the new balance only when everything is fine.

## Reference solution

```python
class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientBalance(f"balance {balance} < {amount}")
    return balance - amount
```

## Common mistakes

- raises ValueError for an insufficient balance too
- allows amount = 0 (uses < 0)

## Try it yourself

Close this tab, rewrite `run_withdrawals` from memory, **Run** it on the sample data and **Submit**.
