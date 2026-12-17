# Daily Sales Summary

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

The owner wants three numbers at closing time. Prices already **include** VAT.

## Function

```python
def day_summary(price, cups, cost_per_cup, vat_rate):
    ...
```

## Arguments

- **`price`**: a single value (int): price of one cup, VAT included
- **`cups`**: a single value (int): cups sold today
- **`cost_per_cup`**: a single value (int): ingredients cost of one cup
- **`vat_rate`**: a single value (float): VAT rate, e.g. 0.08

## Requirements

- `revenue` = price × cups (VAT included).
- `vat` = revenue − revenue / (1 + vat_rate), rounded to 0 decimals.
- `profit` = revenue − vat − cost_per_cup × cups.
- Return a dict with the keys in this order.

## Return

A dict `{'revenue': ..., 'vat': ..., 'profit': ...}` of ints.

## Example (Test case 1)

```python
price = 36000
cups = 247
cost_per_cup = 18000
vat_rate = 0.1

>>> day_summary(price, cups, cost_per_cup, vat_rate)
{'revenue': 8892000, 'vat': 808364, 'profit': 3637636}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
