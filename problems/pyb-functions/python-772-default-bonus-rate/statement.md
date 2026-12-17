# Default Bonus Rate

> Topic: **Functions** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

Most months the bonus rate is 2%, so the function should not require the rate.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def bonuses(sales):
    ...
```

## Arguments

- **`sales`**: a list of values (int): monthly sales of one rep (VND)

## Requirements

- Give the parameter `rate` a default value of 0.02.
- Return each bonus = sales × rate, rounded to 0 decimals.
- The grader calls `bonuses(sales)` without a rate.

## Return

A list of ints.

## Example (Test case 1)

```python
sales = [103800000, 117800000, 95200000, 52500000, 105200000]

>>> bonuses(sales)
[2076000, 2356000, 1904000, 1050000, 2104000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
