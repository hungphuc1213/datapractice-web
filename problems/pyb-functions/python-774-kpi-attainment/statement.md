# KPI Attainment Rate

> Topic: **Functions** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Write a helper that computes one rep's attainment, then use it for everyone.

## Function

```python
def attainments(reps):
    ...
```

## Arguments

- **`reps`**: a list of dicts, one per row:
    - `name` (str): sales rep
    - `actual` (int): sales this month (VND)
    - `target` (int): monthly target (VND); 0 for new joiners

## Requirements

- Attainment = actual / target, rounded to 3 decimals.
- Target 0 (new joiner) → `None` instead of dividing by zero.
- Return a dict `{name: attainment}` in the input order.

## Return

A dict.

## Example (Test case 1)

```python
reps = [{'name': 'Quynh', 'actual': 62000000, 'target': 79000000},
 {'name': 'My', 'actual': 78000000, 'target': 100000000},
 {'name': 'Lan', 'actual': 158000000, 'target': 76000000},
 {'name': 'Khoa', 'actual': 124000000, 'target': 68000000},
 {'name': 'Quynhh', 'actual': 46000000, 'target': 0}]

>>> attainments(reps)
{'Quynh': 0.785, 'My': 0.78, 'Lan': 2.079, 'Khoa': 1.824, 'Quynhh': None}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
