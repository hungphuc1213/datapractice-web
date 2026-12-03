# Sum of daily sales

> Topic: **Loops** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

TeaTime's manager wants the total revenue of the period, computed with a loop.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def total_sales(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): revenue of one day (VND)

## Requirements

- Start a running total at 0 **before** the loop.
- Add every day inside the loop.
- Tip: this exercise practises the loop; `sum()` gives the same result and is also accepted.

## Return

An `int`: the total.

## Example (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000, ...]  # first 4 of 8

>>> total_sales(sales)
78400000
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
