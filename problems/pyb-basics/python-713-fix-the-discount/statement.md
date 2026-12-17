# Fix the Discount Calculation

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

A loyalty discount of `pct` percent is applied to the list price, but the code returns strange numbers.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def price_after_discount(price, pct):
    ...
```

## Arguments

- **`price`**: a single value (int): list price (VND)
- **`pct`**: a single value (int): discount in percent, e.g. 15

## Requirements

- Price after discount = price × (1 − pct / 100).
- Round to whole đồng with `round()`.

## Return

An `int`: the discounted price.

## Example (Test case 1)

```python
price = 113000
pct = 20

>>> price_after_discount(price, pct)
90400
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
