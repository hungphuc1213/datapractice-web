# Safe Division

> Topic: **Errors & Data Validation** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Success rate per merchant. New merchants have no attempts yet.

## Function

```python
def success_rates(pairs):
    ...
```

## Arguments

- **`pairs`**: a list of dicts, one per row:
    - `success` (int): successful payments
    - `total` (int): all payment attempts

## Requirements

- Rate = success / total, rounded to 4 decimals.
- total = 0 → `None` (catch `ZeroDivisionError` or check first).

## Return

A list of floats / None.

## Example (Test case 1)

```python
pairs = [{'success': 469, 'total': 849},
 {'success': 15, 'total': 0},
 {'success': 424, 'total': 208},
 {'success': 183, 'total': 503}, ...]  # first 4 of 6

>>> success_rates(pairs)
[0.5524, None, 2.0385, 0.3638, 1.6081, 0.3447]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
