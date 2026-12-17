# Flatten Order Lines

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The shop exports each order's items in a single text field. Analysis needs one row per item.

## Function

```python
def order_lines(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `order_id` (str): order id
    - `items` (str): items as 'SKU:qty;SKU:qty'

## Requirements

- For `'O001'` with `'EB1:2;CH2:1'` produce `('O001', 'EB1', 2)` and `('O001', 'CH2', 1)`.
- Quantities as int; keep the order of orders and items.
- Try a nested comprehension.

## Return

A list of tuples `(order_id, sku, qty)`.

## Example (Test case 1)

```python
orders = [{'order_id': 'O001', 'items': 'SP5:2;PB4:1'},
 {'order_id': 'O002', 'items': 'PB4:3'},
 {'order_id': 'O003', 'items': 'CH2:2'}]

>>> order_lines(orders)
[('O001', 'SP5', 2), ('O001', 'PB4', 1), ('O002', 'PB4', 3), ('O003', 'CH2', 2)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
