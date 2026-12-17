# Best Sales Day

> Topic: **Loops** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Find the best day of the period, practising a loop.

## Function

```python
def best_day(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): revenue of day 1, 2, 3...

## Requirements

- Days are numbered from 1.
- If several days share the best revenue, return the **first** one.
- Tip: try a loop first; `max()` and `.index()` give the same result and are also accepted.

## Return

A tuple `(day_number, revenue)`.

## Example (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000, ...]  # first 4 of 9

>>> best_day(sales)
(2, 14100000)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
