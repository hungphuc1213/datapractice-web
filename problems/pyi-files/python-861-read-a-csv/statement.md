# Read a CSV Export

> Topic: **Working with CSV & JSON Files** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

The app exports orders as CSV text. Turn it into a list of dicts with numeric fields as numbers.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def parse_orders(csv_text):
    ...
```

## Arguments

- **`csv_text`**: a single value (str): content of orders.csv (header + rows)

## Requirements

- Read with `csv.DictReader(io.StringIO(csv_text))`.
- Convert `qty` and `price` to int (DictReader gives every value as text).

## Return

A list of dicts `{order_id, restaurant, dish, qty, price}`.

## Example (Test case 1)

```python
csv_text = ('order_id,restaurant,dish,qty,price\n'
 'F0001,R04,che thai,3,65000\n'
 'F0002,R03,banh mi,1,45000\n'
 'F0003,R04,bun cha,1,45000\n'
 'F0004,R02,banh mi,4,25000\n'
 'F0005,R04,pho bo,4,70000')

>>> parse_orders(csv_text)
[{'order_id': 'F0001', 'restaurant': 'R04', 'dish': 'che thai', 'qty': 3, 'price': 65000},
 {'order_id': 'F0002', 'restaurant': 'R03', 'dish': 'banh mi', 'qty': 1, 'price': 45000},
 {'order_id': 'F0003', 'restaurant': 'R04', 'dish': 'bun cha', 'qty': 1, 'price': 45000},
 {'order_id': 'F0004', 'restaurant': 'R02', 'dish': 'banh mi', 'qty': 4, 'price': 25000},
 {'order_id': 'F0005', 'restaurant': 'R04', 'dish': 'pho bo', 'qty': 4, 'price': 70000}]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
