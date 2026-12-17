# Build Invoice Lines

> Topic: **Working with Strings** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Print-ready invoice text for one order.

## Function

```python
def invoice_lines(items):
    ...
```

## Arguments

- **`items`**: a list of dicts, one per row:
    - `name` (str): product name
    - `qty` (int): quantity
    - `price` (int): unit price (VND)

## Requirements

- One line per item: `'<Name> x<qty>: <amount> đ'` with the name in title case and the amount = qty × price formatted with commas, e.g. `'Linen Shirt x2: 780,000 đ'`.
- A last line `'TOTAL: <sum> đ'` with the sum of all amounts.

## Return

A list of strings: the item lines, then the TOTAL line.

## Example (Test case 1)

```python
items = [{'name': 'silk scarf', 'qty': 1, 'price': 250000},
 {'name': 'LEATHER BELT', 'qty': 2, 'price': 240000}]

>>> invoice_lines(items)
['Silk Scarf x1: 250,000 đ', 'Leather Belt x2: 480,000 đ', 'TOTAL: 730,000 đ']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
