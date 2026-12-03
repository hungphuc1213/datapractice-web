# Skip bad rows

> Topic: **Putting It Together: Order Data Case** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

This export stores prices as text, and some are `'n/a'`, `'TBD'` or empty.

## Function

```python
def safe_revenue(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `order_id` (str): order id
    - `customer` (str): customer id
    - `city` (str): city, typed by hand (case and spaces vary)
    - `category` (str): product category
    - `product` (str): product name
    - `qty` (int): quantity
    - `price` (str): unit price (VND) as text, may be 'n/a' or empty
    - `status` (str): completed / cancelled / returned (case and spaces vary)
    - `order_date` (str (YYYY-MM-DD)): order date

## Requirements

- For completed orders, convert the price with `int()`.
- A price that cannot be converted (`ValueError`, or `None` → `TypeError`) skips that order and counts as a bad row.
- Return `(revenue, bad_rows)`.

## Return

A tuple `(int, int)`.

## Example (Test case 1)

```python
orders = [{'order_id': 'O0001',
  'customer': 'K008',
  'city': 'DN',
  'category': 'living',
  'product': 'Desk Lamp',
  'qty': 2,
  'price': 'TBD',
  'status': 'completed',
  'order_date': '2026-03-06'},
 {'order_id': 'O0002',
  'customer': 'K004',
  'city': ' HCM',
  'category': 'living',
  'product': 'Desk Lamp',
  'qty': 4,
  'price': '200000',
  'status': 'completed',
  'order_date': '2026-03-05'},
 {'order_id': 'O0003',
  'customer': 'K006',
  'city': 'DN',
  'category': 'bathroom',
  'product': 'Shower Rack',
  'qty': 2,
  'price': '630000',
  'status': 'completed',
  'order_date': '2026-02-04'},
 {'order_id': 'O0004',
  'customer': 'K005',
  'city': ' Hn',
  'category': 'storage',
  'product': 'Storage Box',
  'qty': 4,
  'price': '850000',
  'status': 'completed',
  'order_date': '2026-03-06'}, ...]  # first 4 of 44

>>> safe_revenue(orders)
(41020000, 6)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
