# Fix the city totals

> Topic: **Putting It Together: Order Data Case** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

The city report shows `HCM`, `hcm` and `Hcm ` as three different cities.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def revenue_by_city(orders):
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

- Revenue of completed orders per city.
- Normalise the city: strip + upper case.
- Return `{city: revenue}` with cities sorted A→Z.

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

>>> revenue_by_city(orders)
{'DN': 8890000, 'HCM': 4780000, 'HN': 11850000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
