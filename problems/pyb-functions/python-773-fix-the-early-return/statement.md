# Fix the Early Return

> Topic: **Functions** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

The team's total sales are far too low: the function seems to count only one person.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def team_sales(reps):
    ...
```

## Arguments

- **`reps`**: a list of dicts, one per row:
    - `name` (str): sales rep
    - `actual` (int): sales this month (VND)
    - `target` (int): monthly target (VND)

## Requirements

- Return the sum of `actual` over all reps.
- Fix the indentation of the `return`.

## Return

An `int`.

## Example (Test case 1)

```python
reps = [{'name': 'Quynh', 'actual': 62000000, 'target': 79000000},
 {'name': 'My', 'actual': 78000000, 'target': 100000000},
 {'name': 'Lan', 'actual': 158000000, 'target': 76000000},
 {'name': 'Khoa', 'actual': 124000000, 'target': 68000000},
 {'name': 'Phat', 'actual': 177000000, 'target': 50000000}]

>>> team_sales(reps)
599000000
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
