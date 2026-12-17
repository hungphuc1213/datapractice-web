# Explode Order Line Items

> Topic: **Working with CSV & JSON Files** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Dish-level analysis needs one row per item, not per order.

## Function

```python
def line_items(json_text):
    ...
```

## Arguments

- **`json_text`**: a single value (str): a JSON list of orders

## Requirements

- For each order and each of its items: `(order_id, dish, qty, amount)` with amount = qty × price.
- Orders in list order, items in their order.

## Return

A list of tuples.

## Example (Test case 1)

```python
json_text = ('[{"order_id": "F0001", "restaurant_id": "R04", "customer": {"name": "An", "address": '
 '{"city": "HCM", "district": "D11"}}, "items": [{"dish": "banh mi", "qty": 1, "price": '
 '25000}, {"dish": "che thai", "qty": 2, "price": 30000}, {"dish": "tra da", "qty": 1, '
 '"price": 60000}, {"dish": "bun cha", "qty": 1, "price": 50000}], "voucher": {"code": "FR10", '
 '"amount": 10000}}, {"order_id": "F0002", "restaurant_id": "R05", "customer": {"name": "Chi", '
 '"address": {"city": "DN", "district": "D2"}}, "items": [{"dish": "che thai", "qty": 1, '
 '"price": 55000}], "voucher": null}]')

>>> line_items(json_text)
[('F0001', 'banh mi', 1, 25000),
 ('F0001', 'che thai', 2, 60000),
 ('F0001', 'tra da', 1, 60000),
 ('F0001', 'bun cha', 1, 50000),
 ('F0002', 'che thai', 1, 55000)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
