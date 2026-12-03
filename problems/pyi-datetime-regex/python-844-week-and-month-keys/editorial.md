## Approach

1. `date.fromisoformat(d).isocalendar()` gives (ISO year, week, weekday).
2. Format the week with `:02d`.

## Reference solution

```python
from datetime import date


def period_keys(dates):
    out = []
    for d in dates:
        day = date.fromisoformat(d)
        year, week, _ = day.isocalendar()
        out.append((f"{year}-W{week:02d}", d[:7]))
    return out
```

## Common mistakes

- uses %U (weeks starting on Sunday, week 0 at New Year) instead of ISO weeks
- week without leading zero ('2026-W3')

## Try it yourself

Close this tab, rewrite `period_keys` from memory, **Run** it on the sample data and **Submit**.
