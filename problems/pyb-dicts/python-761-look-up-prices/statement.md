# Look Up Prices

> Topic: **Dictionaries & Sets** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

The cashier scans product codes; some codes are not in the price list yet.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def lookup_prices(price_list, skus):
    ...
```

## Arguments

- **`price_list`**: a dict {sku: price}:
    - `sku` (str): product code
    - `price` (int): price (VND)
- **`skus`**: a list of values (str): product code scanned at checkout

## Requirements

- Return the price of every scanned code.
- A code missing from `price_list` costs 0 (no `KeyError`).

## Return

A list of prices (int).

## Example (Test case 1)

```python
price_list = {'SALT': 103000, 'SOAP': 8000, 'NOODLE': 157000, 'EGG10': 163000, 'TEA': 147000}
skus = ['SUGAR1', 'NOODLE', 'MILK1', 'MILK1', ...]  # first 4 of 6

>>> lookup_prices(price_list, skus)
[0, 157000, 0, 0, 103000, 0]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
