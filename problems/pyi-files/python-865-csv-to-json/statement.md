# Convert CSV to JSON

> Topic: **Working with CSV & JSON Files** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

A partner wants a JSON summary per restaurant.

## Function

```python
def to_json(csv_text):
    ...
```

## Arguments

- **`csv_text`**: a single value (str): content of orders.csv

## Requirements

- Group the CSV rows by restaurant: `{restaurant: {'orders': n, 'revenue': sum of qty × price}}`.
- Return the JSON **text** produced by `json.dumps(result, sort_keys=True)`.

## Return

A JSON string.

## Example (Test case 1)

```python
csv_text = ('order_id,restaurant,dish,qty,price\n'
 'F0001,R04,che thai,3,65000\n'
 'F0002,R03,banh mi,1,45000\n'
 'F0003,R04,bun cha,1,45000\n'
 'F0004,R02,banh mi,4,25000\n'
 'F0005,R04,pho bo,4,70000\n'
 'F0006,R05,tra da,1,65000')

>>> to_json(csv_text)
('{"R02": {"orders": 1, "revenue": 100000}, "R03": {"orders": 1, "revenue": 45000}, "R04": '
 '{"orders": 3, "revenue": 520000}, "R05": {"orders": 1, "revenue": 65000}}')
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
