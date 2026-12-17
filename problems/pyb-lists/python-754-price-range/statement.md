# Price Range

> Topic: **Lists & Tuples** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Summarise the price range of a book category.

## Function

```python
def price_range(prices):
    ...
```

## Arguments

- **`prices`**: a list of values (int): price of one book (VND)

## Requirements

- Return the cheapest price, the most expensive price and the difference between them.

## Return

A tuple `(min, max, max - min)`.

## Example (Test case 1)

```python
prices = [288000, 433000, 325000, 419000, ...]  # first 4 of 7

>>> price_range(prices)
(148000, 433000, 285000)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
