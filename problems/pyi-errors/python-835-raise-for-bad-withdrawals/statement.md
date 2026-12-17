# Raise Errors for Invalid Withdrawals

> Topic: **Errors & Data Validation** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

`withdraw(balance, amount)` must refuse bad requests by **raising** exceptions, so the caller decides what to show.

## Function

```python
class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    ...
```

The grader runs your code through a small driver `run_withdrawals(requests)` on the data below and compares what it collects.

## Arguments

- **`requests`**: a list of dicts, one per row:
    - `balance` (int): wallet balance (VND)
    - `amount` (int): amount to withdraw

## Requirements

- amount ≤ 0 → `raise ValueError(...)`.
- amount > balance → raise your own exception class `InsufficientBalance` (a subclass of `Exception`).
- Otherwise return the new balance.
- The grader records the new balance or the exception class name for each request.

## Return

Grader result: a list of new balances or exception names.

## Example (Test case 1)

```python
requests = [{'balance': 342000, 'amount': 352000},
 {'balance': 342000, 'amount': 342000},
 {'balance': 342000, 'amount': 352000},
 {'balance': 342000, 'amount': 120000}, ...]  # first 4 of 8

>>> run_withdrawals(requests)
['InsufficientBalance',
 '0',
 'InsufficientBalance',
 '222000',
 'ValueError',
 'ValueError',
 '222000',
 '222000']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
