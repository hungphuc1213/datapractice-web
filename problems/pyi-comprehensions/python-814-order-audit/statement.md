# Order Audit With any / all

> Topic: **Comprehensions & Pythonic Iteration** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The end-of-day audit answers three questions about today's orders.

## Function

```python
def audit(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `order_id` (str): order id
    - `paid` (bool): paid
    - `shipped` (bool): shipped

## Requirements

- `all_paid`: every order is paid (`all`).
- `any_unshipped`: at least one order is not shipped (`any`).
- `paid_not_shipped`: ids of paid orders that are not shipped, in order.
- Return a dict with the three keys in this order.

## Return

A dict `{'all_paid': bool, 'any_unshipped': bool, 'paid_not_shipped': [ids]}`.

## Example (Test case 1)

```python
orders = [{'order_id': 'O0001', 'paid': True, 'shipped': True},
 {'order_id': 'O0002', 'paid': True, 'shipped': True},
 {'order_id': 'O0003', 'paid': True, 'shipped': True},
 {'order_id': 'O0004', 'paid': True, 'shipped': True}, ...]  # first 4 of 8

>>> audit(orders)
{'all_paid': False, 'any_unshipped': True, 'paid_not_shipped': []}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
