# Week and month keys

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Weekly and monthly reports need a period key for every delivery.

## Function

```python
def period_keys(dates):
    ...
```

## Arguments

- **`dates`**: a list of values (str): ISO date YYYY-MM-DD

## Requirements

- Week key: ISO year and week, e.g. `'2026-W11'` (two-digit week) from `date.isocalendar()`.
- Month key: `'2026-03'`.
- Return `(week_key, month_key)` per date. Careful: 2026-01-01 belongs to ISO week 2026-W01.

## Return

A list of tuples.

## Example (Test case 1)

```python
dates = ['2026-01-01', '2026-08-23', '2026-06-06', '2026-03-15', '2026-07-09']

>>> period_keys(dates)
[('2026-W01', '2026-01'),
 ('2026-W34', '2026-08'),
 ('2026-W23', '2026-06'),
 ('2026-W11', '2026-03'),
 ('2026-W28', '2026-07')]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
