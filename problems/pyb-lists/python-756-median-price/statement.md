# Median Price

> Topic: **Lists & Tuples** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The median price is not pulled up by a few very expensive books, unlike the average.

## Function

```python
def median_price(prices):
    ...
```

## Arguments

- **`prices`**: a list of values (int): price of one book (VND)

## Requirements

- Sort the prices.
- Odd count: the middle value. Even count: the average of the two middle values.
- Tip: practise sorting and indexing a list yourself; `statistics.median` also gives the right answer.

## Return

A number (int or float).

## Example (Test case 1)

```python
prices = [148000, 288000, 433000, 325000, ...]  # first 4 of 6

>>> median_price(prices)
306500.0
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
