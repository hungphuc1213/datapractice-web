# Refactor the brand report

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **medium** · Exercise: **Refactor** · Language: **Python**

## Task

The report works but is 20 lines of loops. Rewrite it with comprehensions only (no `for` statement).

## Function

```python
def brand_report(products):
    ...
```

## Arguments

- **`products`**: a list of dicts, one per row:
    - `sku` (str): product code
    - `brand` (str): brand
    - `name` (str): product name
    - `price` (int): price (VND), may be missing
    - `rating` (float): average rating 1-5
    - `stock` (int): units in stock

## Requirements

- For each brand that has at least one product rated 4.0 or more: average price of those products, rounded to 0 decimals.
- Return `{brand: average}` with brands A→Z.
- `for` statements are not allowed; comprehensions are.

## Return

A dict.

## Example (Test case 1)

```python
products = [{'sku': 'G001',
  'brand': 'Zento',
  'name': 'Router',
  'price': 4150000,
  'rating': 3.0,
  'stock': 8},
 {'sku': 'G002',
  'brand': 'Nova',
  'name': 'Keyboard',
  'price': 2440000,
  'rating': 3.7,
  'stock': 0},
 {'sku': 'G003',
  'brand': 'Pixel',
  'name': 'Mouse',
  'price': 1750000,
  'rating': 4.4,
  'stock': 40},
 {'sku': 'G004',
  'brand': 'Orbi',
  'name': 'Charger',
  'price': 3470000,
  'rating': 5.0,
  'stock': 3}, ...]  # first 4 of 10

>>> brand_report(products)
{'Kiwi': 275000, 'Nova': 4030000, 'Orbi': 3470000, 'Pixel': 1750000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
