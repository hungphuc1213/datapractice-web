# Shipping Fee by Zone

> Topic: **Conditions & Logic** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

The fee depends on the delivery zone, plus a surcharge for heavy parcels.

## Function

```python
def zone_fees(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `zone` (str): inner, outer or remote
    - `weight` (float): parcel weight (kg)

## Requirements

- Base fee: inner 15,000 đ, outer 25,000 đ, remote 40,000 đ.
- Parcels **heavier than 3 kg** pay 10,000 đ more.

## Return

A list of fees (int), one per order.

## Example (Test case 1)

```python
orders = [{'zone': 'outer', 'weight': 3.7},
 {'zone': 'remote', 'weight': 1.5},
 {'zone': 'outer', 'weight': 3.3},
 {'zone': 'inner', 'weight': 1.9}, ...]  # first 4 of 6

>>> zone_fees(orders)
[35000, 40000, 35000, 15000, 25000, 25000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
