# SKU-to-Price Lookup

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Two lists from the pricing tool: codes and prices at the same positions. Build a lookup dict.

## Function

```python
def price_map(skus, prices):
    ...
```

## Arguments

- **`skus`**: a list of values (str): product code
- **`prices`**: a list of values (int): price at the same position

## Requirements

- `{sku: price}` pairing item i of `skus` with item i of `prices`.
- Use `zip` (in a dict comprehension or `dict(zip(...))`).

## Return

A dict.

## Example (Test case 1)

```python
skus = ['G058', 'G035', 'G028', 'G029', 'G048']
prices = [1610000, 1100000, 2590000, 1540000, 1440000]

>>> price_map(skus, prices)
{'G058': 1610000, 'G035': 1100000, 'G028': 2590000, 'G029': 1540000, 'G048': 1440000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
