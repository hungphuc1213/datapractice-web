# Parse delivery dates

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Couriers type dates as DD/MM/YYYY. The warehouse system needs ISO dates.

## Function

```python
def to_iso(dates):
    ...
```

## Arguments

- **`dates`**: a list of values (str): date as DD/MM/YYYY

## Requirements

- `'15/03/2026'` → `'2026-03-15'`.
- Use `datetime.strptime` and `strftime` (or `.date().isoformat()`).

## Return

A list of ISO date strings.

## Example (Test case 1)

```python
dates = ['15/03/2026', '17/10/2026', '14/03/2026', '06/07/2026', '15/04/2026']

>>> to_iso(dates)
['2026-03-15', '2026-10-17', '2026-03-14', '2026-07-06', '2026-04-15']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
