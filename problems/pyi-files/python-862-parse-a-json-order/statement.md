# Parse a JSON Order

> Topic: **Working with CSV & JSON Files** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

The API returns orders as JSON. Read the nested fields you need.

## Function

```python
def order_summary(json_text):
    ...
```

## Arguments

- **`json_text`**: a single value (str): one order as JSON text (from the app's API)

## Requirements

- `json.loads(json_text)` gives a dict.
- Return `{'order_id', 'city' (customer → address → city), 'items' (number of item lines), 'total' (sum of qty × price minus the voucher amount if there is a voucher)}`.

## Return

A dict.

## Example (Test case 1)

```python
json_text = ('{"order_id": "F2816", "restaurant_id": "R02", "customer": {"name": "An", "address": {"city": '
 '"HCM", "district": "D10"}}, "items": [{"dish": "che thai", "qty": 1, "price": 45000}, '
 '{"dish": "tra da", "qty": 2, "price": 30000}, {"dish": "com tam", "qty": 1, "price": '
 '45000}], "voucher": {"code": "FR10", "amount": 10000}}')

>>> order_summary(json_text)
{'order_id': 'F2816', 'city': 'HCM', 'items': 3, 'total': 140000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
