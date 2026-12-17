# First Day Below Target

> Topic: **Loops** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Area managers call a store as soon as it misses its daily target.

## Function

```python
def first_below(sales, target):
    ...
```

## Arguments

- **`sales`**: a list of values (int): revenue of day 1, 2, 3...
- **`target`**: a single value (int): daily revenue target (VND)

## Requirements

- Return the number (from 1) of the first day with revenue below the target.
- Stop looping as soon as you find it (`break` or `return`).
- No such day → `-1`.

## Return

An `int`: a day number or -1.

## Example (Test case 1)

```python
sales = [15500000, 13100000, 15300000, 11800000, ...]  # first 4 of 11
target = 7200000

>>> first_below(sales, target)
7
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
