# Fix the Shared Transaction History

> Topic: **Classes & Objects** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

Each account should keep its own transaction history, but account B shows the deposits of account A.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
class Account:
    def __init__(self, owner): ...
    def deposit(self, amount): ...
```

The grader runs your code through a small driver `run_history(deposits)` on the data below and compares what it collects.

## Arguments

- **`deposits`**: a list of dicts, one per row:
    - `account` (str): 'A' or 'B'
    - `amount` (int): deposit (VND)

## Requirements

- `deposit(amount)` adds to the balance and appends the amount to `self.history`.
- Fix where `history` is created.
- The grader returns `(len(A.history), len(B.history), A.balance, B.balance)`.

## Return

Grader result: a tuple.

## Example (Test case 1)

```python
deposits = [{'account': 'B', 'amount': 1700000},
 {'account': 'B', 'amount': 1700000},
 {'account': 'A', 'amount': 500000},
 {'account': 'A', 'amount': 1100000}, ...]  # first 4 of 6

>>> run_history(deposits)
(3, 3, 2600000, 4000000)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
