# Average order value by category

> Topic: **Putting It Together: Order Data Case** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Which categories have the biggest baskets?

## Function

```python
def aov_by_category(orders):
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
    - `price` (int): unit price (VND)
    - `status` (str): completed / cancelled / returned (case and spaces vary)
    - `order_date` (str (YYYY-MM-DD)): order date

## Requirements

- Completed orders only.
- Order value = qty × price; AOV = total value / number of orders, rounded to 0 decimals.
- Return `{category: aov}` sorted by AOV, highest first.

## Return

A dict.

## Example (Test case 1)

```python
orders = [{'order_id': 'O0001',
  'customer': 'K004',
  'city': 'dn ',
  'category': 'bathroom',
  'product': 'Shower Rack',
  'qty': 3,
  'price': 320000,
  'status': 'Completed ',
  'order_date': '2026-04-14'},
 {'order_id': 'O0002',
  'customer': 'K004',
  'city': 'Hcm ',
  'category': 'kitchen',
  'product': 'Knife Set',
  'qty': 1,
  'price': 930000,
  'status': 'completed',
  'order_date': '2026-02-08'},
 {'order_id': 'O0003',
  'customer': 'K004',
  'city': 'dn ',
  'category': 'living',
  'product': 'Wall Clock',
  'qty': 4,
  'price': 970000,
  'status': 'cancelled',
  'order_date': '2026-03-07'},
 {'order_id': 'O0004',
  'customer': 'K017',
  'city': 'dn ',
  'category': 'kitchen',
  'product': 'Rice Cooker',
  'qty': 4,
  'price': 310000,
  'status': 'completed',
  'order_date': '2026-02-13'}, ...]  # first 4 of 33

>>> aov_by_category(orders)
{'living': 1514444, 'kitchen': 1447500, 'bathroom': 871429}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
