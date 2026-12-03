# Apply a pricing rule

> Topic: **Functions in Depth** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Functions are values: you can pass one to another function. Write `apply_rule(prices, rule)`.

## Function

```python
def apply_rule(prices, rule):
    ...
```

The grader runs your code through a small driver `run_rules(prices)` on the data below and compares what it collects.

## Arguments

- **`prices`**: a list of values (int): ticket price (VND)

## Requirements

- `rule` is a function that takes one price and returns the new price.
- Return the list of new prices, rounded to whole đồng.
- The grader calls it with three rules: 20% off, minus 10,000 đ, and a weekend surcharge of 15%.

## Return

A list of ints for each rule.

## Example (Test case 1)

```python
prices = [90000, 150000, 120000, 150000]

>>> run_rules(prices)
[[72000, 120000, 96000, 120000],
 [80000, 140000, 110000, 140000],
 [103500, 172500, 138000, 172500]]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
