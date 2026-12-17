# Flatten Nested JSON

> Topic: **Working with CSV & JSON Files** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

A table needs flat columns, not nested objects.

## Function

```python
def flatten_orders(json_text):
    ...
```

## Arguments

- **`json_text`**: a single value (str): a JSON list of orders

## Requirements

- One flat dict per order with: `order_id`, `restaurant_id`, `customer_name`, `customer_city`, `customer_district`, `voucher_code` (None if no voucher).
- Keep the order of the list.

## Return

A list of flat dicts.

## Example (Test case 1)

```python
json_text = ('[{"order_id": "F0001", "restaurant_id": "R04", "customer": {"name": "An", "address": '
 '{"city": "HCM", "district": "D11"}}, "items": [{"dish": "banh mi", "qty": 1, "price": '
 '25000}, {"dish": "che thai", "qty": 2, "price": 30000}, {"dish": "tra da", "qty": 1, '
 '"price": 60000}, {"dish": "bun cha", "qty": 1, "price": 50000}], "voucher": {"code": "FR10", '
 '"amount": 10000}}, {"order_id": "F0002", "restaurant_id": "R05", "customer": {"name": "Chi", '
 '"address": {"city": "DN", "district": "D2"}}, "items": [{"dish": "che thai", "qty": 1, '
 '"price": 55000}], "voucher": null}]')

>>> flatten_orders(json_text)
[{'order_id': 'F0001',
  'restaurant_id': 'R04',
  'customer_name': 'An',
  'customer_city': 'HCM',
  'customer_district': 'D11',
  'voucher_code': 'FR10'},
 {'order_id': 'F0002',
  'restaurant_id': 'R05',
  'customer_name': 'Chi',
  'customer_city': 'DN',
  'customer_district': 'D2',
  'voucher_code': None}]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
