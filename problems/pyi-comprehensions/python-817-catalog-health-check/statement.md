# Catalog Health Check

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Before a sale campaign, the catalog team runs a quick health check.

## Function

```python
def catalog_health(products):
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

- `missing_price`: SKUs whose price is missing, in order.
- `duplicate_names`: names that appear more than once, sorted A→Z.
- `top_rated`: the 3 highest-rated names (ties: name A→Z).
- `in_stock_pct`: % of products with stock > 0, rounded to 1 decimal.
- Return a dict with these keys in this order.

## Return

A dict.

## Example (Test case 1)

```python
products = [{'sku': 'G001',
  'brand': 'Zento',
  'name': 'Tablet Stand',
  'price': 1080000,
  'rating': 4.5,
  'stock': 15},
 {'sku': 'G002',
  'brand': 'Orbi',
  'name': 'Keyboard',
  'price': None,
  'rating': 4.2,
  'stock': 40},
 {'sku': 'G003',
  'brand': 'Pixel',
  'name': 'Charger',
  'price': None,
  'rating': 4.1,
  'stock': 40},
 {'sku': 'G004',
  'brand': 'Zento',
  'name': 'Webcam',
  'price': 3320000,
  'rating': 2.9,
  'stock': 40}, ...]  # first 4 of 9

>>> catalog_health(products)
{'missing_price': ['G002', 'G003', 'G007', 'G008', 'G009'],
 'duplicate_names': ['Charger'],
 'top_rated': ['Power Bank', 'Tablet Stand', 'Keyboard'],
 'in_stock_pct': 77.8}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
