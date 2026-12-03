# Top 3 prices

> Topic: **Lists & Tuples** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

PageTurn shows its three most expensive books on the homepage.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def top3(prices):
    ...
```

## Arguments

- **`prices`**: a list of values (int): price of one book (VND)

## Requirements

- Return the 3 highest prices, highest first.
- Do not change the original list: use `sorted()`, not `.sort()`.

## Return

A list of 3 ints.

## Example (Test case 1)

```python
prices = [288000, 433000, 325000, 419000, ...]  # first 4 of 7

>>> top3(prices)
[433000, 419000, 325000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
