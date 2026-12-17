# Pick the Best Voucher

> Topic: **Conditions & Logic** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Checkout applies the single voucher that saves the customer the most.

## Function

```python
def best_vouchers(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `total` (int): order total (VND)
    - `is_new` (bool): first order of the customer
    - `items` (int): number of items

## Requirements

- `NEW50`: 50,000 đ for a new customer whose order is at least 200,000 đ.
- `BIG10`: 10% of orders from 1,000,000 đ, at most 150,000 đ.
- `MULTI`: 30,000 đ for orders with 5 items or more.
- Pick the largest discount; on a tie keep the first in the order NEW50, BIG10, MULTI.
- No voucher applies → `(None, 0)`.

## Return

A list of tuples `(voucher_code, discount)`.

## Example (Test case 1)

```python
orders = [{'total': 2000000, 'is_new': False, 'items': 6},
 {'total': 150000, 'is_new': True, 'items': 2},
 {'total': 890000, 'is_new': True, 'items': 5},
 {'total': 520000, 'is_new': False, 'items': 2}, ...]  # first 4 of 6

>>> best_vouchers(orders)
[('BIG10', 150000), (None, 0), ('NEW50', 50000), (None, 0), ('MULTI', 30000), ('BIG10', 131000)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
