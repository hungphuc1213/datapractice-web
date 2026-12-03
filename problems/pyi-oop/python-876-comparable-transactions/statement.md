# Comparable transactions with dataclass

> Topic: **Classes & Objects** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Define a `Transaction` dataclass that sorts by date, then by amount (largest first on the same date).

## Function

```python
@dataclass(order=True)
class Transaction:
    ...
```

The grader runs your code through a small driver `run_sort(txns)` on the data below and compares what it collects.

## Arguments

- **`txns`**: a list of dicts, one per row:
    - `txn_id` (str): transaction id
    - `date` (str): ISO date
    - `amount` (int): amount

## Requirements

- `Transaction(txn_id, date, amount)` with `@dataclass(order=True)`.
- Hint: an extra first field `sort_key` with `field(init=False, repr=False)` set in `__post_init__` to `(date, -amount)`, and `compare=False` on the other fields.
- The grader sorts `Transaction` objects and returns their ids.

## Return

Grader result: a list of ids.

## Example (Test case 1)

```python
txns = [{'txn_id': 'TX569', 'date': '2026-03-08', 'amount': 310000},
 {'txn_id': 'TX836', 'date': '2026-03-08', 'amount': 110000},
 {'txn_id': 'TX282', 'date': '2026-03-05', 'amount': 270000},
 {'txn_id': 'TX366', 'date': '2026-03-02', 'amount': 250000}, ...]  # first 4 of 6

>>> run_sort(txns)
['TX366', 'TX353', 'TX282', 'TX268', 'TX569', 'TX836']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
