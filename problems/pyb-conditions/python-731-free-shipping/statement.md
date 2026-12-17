# Free Shipping Eligibility

> Topic: **Conditions & Logic** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

FreshCart ships for free when the order is worth **300,000 đ or more**; otherwise shipping costs 30,000 đ.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def shipping_fees(order_values):
    ...
```

## Arguments

- **`order_values`**: a list of values (int): order value (VND)

## Requirements

- Return the shipping fee of every order, in the same order.
- Exactly 300,000 đ ships for free.

## Return

A list of ints (0 or 30000).

## Example (Test case 1)

```python
order_values = [340000, 300000, 380000, 500000, ...]  # first 4 of 6

>>> shipping_fees(order_values)
[0, 0, 0, 0, 0, 30000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
