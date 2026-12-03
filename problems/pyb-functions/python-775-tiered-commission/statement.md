# Tiered commission

> Topic: **Functions** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Commission is progressive, like income tax: each rate applies only to the part of sales inside its band.

## Function

```python
def tiered_commissions(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): monthly sales of one rep (VND)

## Requirements

- 3% on the first 50,000,000 đ.
- 5% on the part from 50,000,000 to 100,000,000 đ.
- 7% on the part above 100,000,000 đ.
- Round each rep's commission to 0 decimals.

## Return

A list of ints.

## Example (Test case 1)

```python
sales = [50000000, 117000000, 113000000, 149000000, 90000000]

>>> tiered_commissions(sales)
[1500000, 5190000, 4910000, 7430000, 3500000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
