# Rank Sales Reps

> Topic: **Functions** · Difficulty: **hard** · Exercise: **Write the function** · Language: **Python**

## Task

The leaderboard ranks reps by attainment, not by raw sales.

## Function

```python
def rank_reps(reps):
    ...
```

## Arguments

- **`reps`**: a list of dicts, one per row:
    - `name` (str): sales rep
    - `actual` (int): sales this month (VND)
    - `target` (int): monthly target (VND)

## Requirements

- Attainment = actual / target, rounded to 3 decimals.
- Sort by attainment, highest first; equal attainment → name A→Z.
- Return tuples `(name, attainment)`.

## Return

A list of tuples.

## Example (Test case 1)

```python
reps = [{'name': 'Chau', 'actual': 78000000, 'target': 100000000},
 {'name': 'Phat', 'actual': 78000000, 'target': 100000000},
 {'name': 'Ha', 'actual': 124000000, 'target': 68000000},
 {'name': 'Tam', 'actual': 177000000, 'target': 50000000}, ...]  # first 4 of 6

>>> rank_reps(reps)
[('Tam', 3.54), ('Ha', 1.824), ('Lan', 1.193), ('Chau', 0.78), ('Phat', 0.78), ('Nhi', 0.605)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
