# Mini Bank

> Topic: **Classes & Objects** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Write a `Bank` class that manages accounts and transfers, and refuses invalid transfers.

## Function

```python
class Bank:
    def open(self, name, amount): ...
    def deposit(self, name, amount): ...
    def transfer(self, a, b, amount): ...
    def balances(self): ...
```

The grader runs your code through a small driver `run_bank(ops)` on the data below and compares what it collects.

## Arguments

- **`ops`**: a list of dicts, one per row:
    - `op` (str): 'open', 'deposit' or 'transfer'
    - `a` (str): account (sender)
    - `b` (str): receiver (transfer only)
    - `amount` (int): amount

## Requirements

- `open(name, amount)` creates an account with that balance.
- `deposit(name, amount)` adds money.
- `transfer(a, b, amount)` moves money and returns `'ok'`; it returns `'unknown_account'` if a or b does not exist, `'insufficient'` if a's balance is too small (nothing changes then).
- `balances()` returns `{name: balance}` sorted by name.
- The grader records each operation's result (`'ok'` for open / deposit) and finally `balances()`.

## Return

Grader result: `{'results': [...], 'balances': {...}}`.

## Example (Test case 1)

```python
ops = [{'op': 'open', 'a': 'An', 'b': None, 'amount': 1000000},
 {'op': 'open', 'a': 'Binh', 'b': None, 'amount': 1800000},
 {'op': 'open', 'a': 'Chi', 'b': None, 'amount': 2700000},
 {'op': 'transfer', 'a': 'Chi', 'b': 'Binh', 'amount': 1300000}, ...]  # first 4 of 13

>>> run_bank(ops)
{'results': ['ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'insufficient',
             'ok',
             'ok',
             'ok',
             'unknown_account'],
 'balances': {'An': 300000, 'Binh': 3500000, 'Chi': 3200000}}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
