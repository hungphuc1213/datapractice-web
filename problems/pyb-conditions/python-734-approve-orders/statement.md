# Approve orders

> Topic: **Conditions & Logic** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

An order is approved when it is paid **and** either in stock or the customer accepts a backorder.

## Function

```python
def approve(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `paid` (bool): the customer has paid
    - `in_stock` (bool): all items are in stock
    - `backorder_ok` (bool): the customer accepts waiting for stock

## Requirements

- Return `True` / `False` for each order.
- Mind the parentheses: `and` binds tighter than `or`.

## Return

A list of bools.

## Example (Test case 1)

```python
orders = [{'paid': False, 'in_stock': False, 'backorder_ok': True},
 {'paid': True, 'in_stock': True, 'backorder_ok': False},
 {'paid': True, 'in_stock': True, 'backorder_ok': True},
 {'paid': True, 'in_stock': False, 'backorder_ok': False}, ...]  # first 4 of 10

>>> approve(orders)
[False, True, True, False, True, True, True, False, ...]  # 10 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
