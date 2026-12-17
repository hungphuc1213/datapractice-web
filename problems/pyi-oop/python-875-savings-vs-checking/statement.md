# Savings vs Checking Accounts (Inheritance)

> Topic: **Classes & Objects** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Use inheritance: `SavingsAccount` is an `Account` with stricter withdrawals.

## Function

```python
class SavingsAccount(Account):
    def __init__(self, owner, balance=0): ...
    def withdraw(self, amount): ...
```

The grader runs your code through a small driver `run_two_accounts(ops)` on the data below and compares what it collects.

## Arguments

- **`ops`**: a list of dicts, one per row:
    - `account` (str): 'savings' or 'checking'
    - `op` (str): 'deposit' or 'withdraw'
    - `amount` (int): amount (VND)

## Requirements

- `Account` (given below in the starter) refuses withdrawals larger than the balance.
- `SavingsAccount(Account)` overrides `withdraw`: at most 2 successful withdrawals, and each one costs a 10,000 đ fee (the amount + fee must fit in the balance). A refused withdrawal returns False.
- Both start at 2,000,000 đ. The grader records the two balances after each operation.

## Return

Grader result: a list of `(savings, checking)` tuples.

## Example (Test case 1)

```python
ops = [{'account': 'savings', 'op': 'withdraw', 'amount': 600000},
 {'account': 'savings', 'op': 'withdraw', 'amount': 1800000},
 {'account': 'checking', 'op': 'withdraw', 'amount': 1600000},
 {'account': 'savings', 'op': 'withdraw', 'amount': 500000}, ...]  # first 4 of 9

>>> run_two_accounts(ops)
[(1390000, 2000000),
 (1390000, 2000000),
 (1390000, 400000),
 (880000, 400000),
 (880000, 400000),
 (880000, 400000),
 (880000, 400000),
 (1980000, 400000),
 (1980000, 2200000)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
