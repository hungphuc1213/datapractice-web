# Prices with VAT, in one line

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **easy** · Exercise: **Refactor** · Language: **Python**

## Task

The starter code builds the list with a loop. Rewrite it as a single list comprehension.

## Function

```python
def with_vat(prices):
    ...
```

## Arguments

- **`prices`**: a list of values (int): price before VAT (VND)

## Requirements

- Price with 10% VAT, rounded to whole đồng, for every price.
- Use a list comprehension; `for` loops are not allowed.

## Return

A list of ints.

## Example (Test case 1)

```python
prices = [3101820, 175508, 1018767, 4303180, ...]  # first 4 of 10

>>> with_vat(prices)
[3412002, 193059, 1120644, 4733498, 519682, 1192932, 3505807, 640947, ...]  # 10 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
