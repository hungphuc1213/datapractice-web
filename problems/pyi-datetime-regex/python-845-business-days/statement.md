# Count Business Days

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **hard** · Exercise: **Write the function** · Language: **Python**

## Task

Delivery SLAs count business days only.

## Function

```python
def business_days(start, end, holidays):
    ...
```

## Arguments

- **`start`**: a single value (str): first day (ISO)
- **`end`**: a single value (str): last day (ISO)
- **`holidays`**: a list of values (str): public holiday (ISO)

## Requirements

- Count the days from `start` to `end`, **both included**, that are Monday-Friday and not holidays.
- Use `timedelta(days=1)` to step through the days.

## Return

An `int`.

## Example (Test case 1)

```python
start = '2026-03-11'
end = '2026-04-22'
holidays = ['2026-03-25', '2026-04-01', '2026-12-25']

>>> business_days(start, end, holidays)
29
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
