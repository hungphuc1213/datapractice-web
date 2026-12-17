# Discount Function Factory (Closure)

> Topic: **Functions in Depth** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Write `make_discount(pct)` that **returns a function**: the returned function takes a price and applies that discount.

## Function

```python
def make_discount(pct):
    def apply(price):
        ...
    return apply
```

The grader runs your code through a small driver `run_offers(offers)` on the data below and compares what it collects.

## Arguments

- **`offers`**: a list of dicts, one per row:
    - `pct` (int): discount percent
    - `price` (int): ticket price

## Requirements

- `make_discount(20)(100000)` → 80000.
- Round to whole đồng.
- The grader calls `make_discount(pct)(price)` for every offer.

## Return

Each call of the returned function gives an int.

## Example (Test case 1)

```python
offers = [{'pct': 20, 'price': 120000},
 {'pct': 20, 'price': 120000},
 {'pct': 15, 'price': 65000},
 {'pct': 10, 'price': 90000},
 {'pct': 20, 'price': 75000}]

>>> run_offers(offers)
[96000, 96000, 55250, 81000, 60000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
