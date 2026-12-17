# A Readable __repr__

> Topic: **Classes & Objects** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Printing an Account shows `<__main__.Account object at 0x...>`. Give it a readable representation.

## Function

```python
class Account:
    def __init__(self, owner, balance=0): ...
    def __repr__(self): ...
```

The grader runs your code through a small driver `run_repr(accounts)` on the data below and compares what it collects.

## Arguments

- **`accounts`**: a list of dicts, one per row:
    - `owner` (str): owner
    - `balance` (int): balance (VND)

## Requirements

- Write class `Account(owner, balance)` with `__repr__` returning `"Account(owner='An', balance=1,250,000)"` (owner in quotes, balance with commas).
- The grader returns `repr(Account(owner, balance))` for each row.

## Return

Grader result: a list of strings.

## Example (Test case 1)

```python
accounts = [{'owner': 'Chi', 'balance': 1007640000},
 {'owner': 'Dung', 'balance': 4240000},
 {'owner': 'An', 'balance': 1004530000}]

>>> run_repr(accounts)
["Account(owner='Chi', balance=1,007,640,000)",
 "Account(owner='Dung', balance=4,240,000)",
 "Account(owner='An', balance=1,004,530,000)"]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
