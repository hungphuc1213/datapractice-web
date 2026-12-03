# Fix the average

> Topic: **Loops** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

The average daily revenue is too high, and a new store with no sales yet makes the code crash.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def average_sales(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): revenue of one day (VND)

## Requirements

- Average = total / number of days, rounded to 0 decimals.
- No days (empty list) → return 0.

## Return

An `int`: the average.

## Example (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000]

>>> average_sales(sales)
12125000
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
