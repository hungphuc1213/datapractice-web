## Approach

1. `weekday()` is 0 for Monday ... 6 for Sunday.
2. Put the holidays in a set of dates for fast lookup.
3. Loop while `day <= last`.

## Reference solution

```python
from datetime import date, timedelta


def business_days(start, end, holidays):
    day = date.fromisoformat(start)
    last = date.fromisoformat(end)
    off = {date.fromisoformat(h) for h in holidays}
    count = 0
    while day <= last:
        if day.weekday() < 5 and day not in off:
            count += 1
        day += timedelta(days=1)
    return count
```

## Common mistakes

- stops before the end date (day < last)
- ignores holidays

## Try it yourself

Close this tab, rewrite `business_days` from memory, **Run** it on the sample data and **Submit**.
