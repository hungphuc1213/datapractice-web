# Weekly Sales Report

> Topic: **Loops** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Four weeks of sales: build one summary row per week.

## Function

```python
def weekly_report(sales, target):
    ...
```

## Arguments

- **`sales`**: a list of values (int): revenue of each of the 28 days
- **`target`**: a single value (int): daily target (VND)

## Requirements

- Week 1 = days 1-7, week 2 = days 8-14, and so on.
- For each week: `week` number, `total` revenue, `best_day` (day number 1-28 of the best day, first one on ties) and `days_on_target` (days with revenue >= target).
- Return the weeks in order as a list of dicts.

## Return

A list of 4 dicts with keys `week`, `total`, `best_day`, `days_on_target`.

## Example (Test case 1)

```python
sales = [10300000, 14200000, 11300000, 13900000, ...]  # first 4 of 28
target = 7800000

>>> weekly_report(sales, target)
[{'week': 1, 'total': 72200000, 'best_day': 2, 'days_on_target': 5},
 {'week': 2, 'total': 58600000, 'best_day': 9, 'days_on_target': 3},
 {'week': 3, 'total': 76800000, 'best_day': 20, 'days_on_target': 5},
 {'week': 4, 'total': 72400000, 'best_day': 27, 'days_on_target': 4}]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
