# Split Valid and Invalid Rows

> Topic: **Errors & Data Validation** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Import rows are checked before loading; each bad row needs a reason.

## Function

```python
def check_rows(rows):
    ...
```

## Arguments

- **`rows`**: a list of dicts, one per row:
    - `row_id` (str): row id
    - `amount` (str): amount as text (may be empty)
    - `currency` (str): currency (may be empty)

## Requirements

- Reason `'missing_amount'` (empty), `'not_a_number'` (`int()` fails), `'negative'` (< 0), `'currency'` (not VND, any case, or empty), checked in this order.
- A good row: status `'ok'`, amount as int, reason `None`.
- Return a list of dicts `{'row_id', 'status', 'amount', 'reason'}`; bad rows have amount `None`.

## Return

A list of dicts.

## Example (Test case 1)

```python
rows = [{'row_id': 'R001', 'amount': '-5000', 'currency': 'USD'},
 {'row_id': 'R002', 'amount': '693000', 'currency': 'VND'},
 {'row_id': 'R003', 'amount': '-5000', 'currency': 'VND'},
 {'row_id': 'R004', 'amount': 'abc', 'currency': 'USD'}, ...]  # first 4 of 10

>>> check_rows(rows)
[{'row_id': 'R001', 'status': 'bad', 'amount': None, 'reason': 'negative'},
 {'row_id': 'R002', 'status': 'ok', 'amount': 693000, 'reason': None},
 {'row_id': 'R003', 'status': 'bad', 'amount': None, 'reason': 'negative'},
 {'row_id': 'R004', 'status': 'bad', 'amount': None, 'reason': 'not_a_number'},
 {'row_id': 'R005', 'status': 'bad', 'amount': None, 'reason': 'missing_amount'},
 {'row_id': 'R006', 'status': 'bad', 'amount': None, 'reason': 'negative'},
 {'row_id': 'R007', 'status': 'bad', 'amount': None, 'reason': 'currency'},
 {'row_id': 'R008', 'status': 'ok', 'amount': 198000, 'reason': None}, ...]  # 10 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
