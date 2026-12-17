# Catch the Right Exception

> Topic: **Errors & Data Validation** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

Every amount comes out as `None`, even the valid ones. A bare `except:` hides the real bug.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def parse_txn_amounts(txns):
    ...
```

## Arguments

- **`txns`**: a list of dicts, one per row:
    - `txn_id` (str): transaction id
    - `amount` (str): amount as text

## Requirements

- Return `int(amount)` for each transaction, `None` when the text is not a number.
- Catch only `ValueError`, then fix the bug it was hiding.

## Return

A list of int / None.

## Example (Test case 1)

```python
txns = [{'txn_id': 'T0001', 'amount': '474000'},
 {'txn_id': 'T0002', 'amount': '195000'},
 {'txn_id': 'T0003', 'amount': '191000'},
 {'txn_id': 'T0004', 'amount': '?'}, ...]  # first 4 of 6

>>> parse_txn_amounts(txns)
[474000, 195000, 191000, None, 260000, 10000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
