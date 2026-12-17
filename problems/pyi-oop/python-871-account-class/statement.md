# Build an Account Class

> Topic: **Classes & Objects** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

Complete the `Account` class: it keeps a balance that deposits increase and withdrawals decrease.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
class Account:
    def __init__(self, owner, balance=0): ...
    def deposit(self, amount): ...
    def withdraw(self, amount): ...
```

The grader runs your code through a small driver `run_ops(ops)` on the data below and compares what it collects.

## Arguments

- **`ops`**: a list of dicts, one per row:
    - `op` (str): 'deposit' or 'withdraw'
    - `amount` (int): amount (VND)

## Requirements

- `Account(owner, balance=0)` stores both values as attributes.
- `deposit(amount)` adds to the balance.
- `withdraw(amount)` refuses (returns False, balance unchanged) when the amount is larger than the balance; otherwise subtracts and returns True.
- The grader replays the operations on one account and records the balance after each one.

## Return

Grader result: a list of balances.

## Example (Test case 1)

```python
ops = [{'op': 'deposit', 'amount': 2200000},
 {'op': 'withdraw', 'amount': 2000000},
 {'op': 'deposit', 'amount': 300000},
 {'op': 'deposit', 'amount': 1300000}, ...]  # first 4 of 6

>>> run_ops(ops)
[2200000, 200000, 500000, 1800000, 2100000, 2100000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
