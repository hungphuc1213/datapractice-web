# Sales commission

> Topic: **Functions** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

Every CloudDesk sales rep earns 5% of their monthly sales.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def commissions(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): monthly sales of one rep (VND)

## Requirements

- Complete the helper `commission(amount)` so it **returns** 5% of the amount, rounded to 0 decimals.
- `commissions(sales)` already calls it for every rep.

## Return

A list of ints.

## Example (Test case 1)

```python
sales = [103800000, 117800000, 95200000, 52500000, 105200000]

>>> commissions(sales)
[5190000, 5890000, 4760000, 2625000, 5260000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
