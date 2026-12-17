# Break-Even Cups

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

How many cups must BeanBox sell this month to cover its fixed costs?

## Function

```python
def break_even(fixed_cost, price, unit_cost):
    ...
```

## Arguments

- **`fixed_cost`**: a single value (int): rent + salaries of the month (VND)
- **`price`**: a single value (int): selling price of one cup
- **`unit_cost`**: a single value (int): ingredients cost of one cup

## Requirements

- Profit per cup = price − unit_cost.
- Cups needed = fixed_cost / profit per cup, rounded **up** (you cannot sell 0.3 cup, and rounding down would not cover the cost).
- Hint: `math.ceil()`.

## Return

An `int`: the number of cups.

## Example (Test case 1)

```python
fixed_cost = 23601000
price = 46000
unit_cost = 12000

>>> break_even(fixed_cost, price, unit_cost)
695
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
