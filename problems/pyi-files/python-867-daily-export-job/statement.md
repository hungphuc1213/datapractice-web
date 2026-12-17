# Daily Export Job

> Topic: **Working with CSV & JSON Files** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Every night a job reads the paginated API and writes a daily CSV for finance.

## Function

```python
def daily_csv(pages_json):
    ...
```

## Arguments

- **`pages_json`**: a single value (str): 3 API pages: [{page, orders: [{id, created_at, status, amount}]}]

## Requirements

- Combine the orders of every page; keep `status == 'delivered'`.
- Group by date (first 10 characters of `created_at`).
- Return the CSV lines as a list: header `'date,orders,revenue'`, then one line per date in date order, e.g. `'2026-03-01,3,215000'`.

## Return

A list of strings (CSV lines).

## Example (Test case 1)

```python
pages_json = ('[{"page": 1, "orders": [{"id": "F0001", "created_at": "2026-03-03T20:36:00", "status": '
 '"cancelled", "amount": 105000}, {"id": "F0002", "created_at": "2026-03-01T11:30:00", '
 '"status": "delivered", "amount": 70000}, {"id": "F0003", "created_at": '
 '"2026-03-01T15:16:00", "status": "delivered", "amount": 155000}]}, {"page": 2, "orders": '
 '[{"id": "F0004", "created_at": "2026-03-03T08:51:00", "status": "cancelled", "amount": '
 '165000}, {"id": "F0005", "created_at": "2026-03-03T11:47:00", "status": "delivered", '
 '"amount": 135000}, {"id": "F0006", "created_at": "2026-03-04T10:40:00", "status": '
 '"delivered", "amount": 70000}]}, {"page": 3, "orders": [{"id": "F0007", "created_at": '
 '"2026-03-01T21:37:00", "status": "cancelled", "amount": 140000}, {"id": "F0008", '
 '"created_at": "2026-03-02T21:27:00", "status": "cancelled", "amount": 165000}, {"id": '
 '"F0009", "created_at": "2026-03-01T18:41:00", "status": "cancelled", "amount": 100000}, '
 '{"id": "F0010", "created_at": "2026-03-02T08:50:00", "status": "delivered", "amount": '
 '200000}]}]')

>>> daily_csv(pages_json)
['date,orders,revenue',
 '2026-03-01,2,225000',
 '2026-03-02,1,200000',
 '2026-03-03,1,135000',
 '2026-03-04,1,70000']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
