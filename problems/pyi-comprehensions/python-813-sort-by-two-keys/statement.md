# Sort by Two Keys

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The "best rated" page lists products by rating, and the cheaper one first when ratings tie.

## Function

```python
def ranked_names(products):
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

- Sort by rating (high → low), then price (low → high).
- Return the product names.

## Return

A list of names.

## Example (Test case 1)

```python
products = [{'sku': 'G001',
  'brand': 'Zento',
  'name': 'Router',
  'price': 2120000,
  'rating': 3.4,
  'stock': 40},
 {'sku': 'G002',
  'brand': 'Pixel',
  'name': 'Mouse',
  'price': 2130000,
  'rating': 3.4,
  'stock': 3},
 {'sku': 'G003',
  'brand': 'Orbi',
  'name': 'Webcam',
  'price': 1550000,
  'rating': 2.5,
  'stock': 0},
 {'sku': 'G004',
  'brand': 'Kiwi',
  'name': 'Power Bank',
  'price': 1580000,
  'rating': 2.9,
  'stock': 8}, ...]  # first 4 of 10

>>> ranked_names(products)
['Speaker', 'Tablet Stand', 'Earbuds', 'Router', 'Mouse', 'Power Bank', 'Smartwatch', 'Charger', ...]  # 10 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
