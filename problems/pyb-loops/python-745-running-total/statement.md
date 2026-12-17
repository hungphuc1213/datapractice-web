# Running Total of Revenue

> Topic: **Loops** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The dashboard shows month-to-date revenue for every day.

## Function

```python
def running_total(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): revenue of one day (VND)

## Requirements

- Item i of the result = sum of days 1..i.
- Same length as the input.

## Return

A list of ints.

## Example (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000, ...]  # first 4 of 8

>>> running_total(sales)
[9800000, 23900000, 34800000, 48500000, 57600000, 63300000, 68900000, 78400000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
