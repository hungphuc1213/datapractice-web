# Build a Cart Class

> Topic: **Classes & Objects** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The NeoBank shop sells SIMs, cards and tokens. Write a `Cart` class.

## Function

```python
class Cart:
    def __init__(self): ...
    def add(self, sku, price, qty): ...
    def remove(self, sku, qty): ...
    def total(self): ...
```

The grader runs your code through a small driver `run_cart(ops)` on the data below and compares what it collects.

## Arguments

- **`ops`**: a list of dicts, one per row:
    - `op` (str): 'add' or 'remove'
    - `sku` (str): item code
    - `price` (int): unit price
    - `qty` (int): quantity

## Requirements

- `Cart()` starts empty.
- `add(sku, price, qty)` adds quantity (same sku → quantities add up).
- `remove(sku, qty)` lowers the quantity; at 0 or below the item disappears; removing a missing sku does nothing.
- `total()` returns the sum of price × qty.
- The grader records `cart.total()` after each operation.

## Return

Grader result: a list of totals.

## Example (Test case 1)

```python
ops = [{'op': 'remove', 'sku': 'CARD', 'price': 120000, 'qty': 2},
 {'op': 'add', 'sku': 'CASE', 'price': 80000, 'qty': 2},
 {'op': 'remove', 'sku': 'CARD', 'price': 120000, 'qty': 2},
 {'op': 'add', 'sku': 'SIM', 'price': 50000, 'qty': 2}, ...]  # first 4 of 9

>>> run_cart(ops)
[0, 160000, 160000, 260000, 210000, 50000, 410000, 560000, 920000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
