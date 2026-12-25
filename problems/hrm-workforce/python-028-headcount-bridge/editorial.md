## Approach

1. Write one function that counts the staff on a date.
2. `pd.offsets.MonthEnd(1)` finds the last day of the month.
3. Check: closing = opening of the next month.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    rows = []
    for start in pd.date_range("2026-01-01", "2026-06-01", freq="MS"):
        end = start + pd.offsets.MonthEnd(1)
        before = start - pd.Timedelta(days=1)
        def present(d):
            return int(((e["hire_date"] <= d) & (e["leave_date"].isna() | (e["leave_date"] > d))).sum())
        joined = int(((e["hire_date"] >= start) & (e["hire_date"] <= end)).sum())
        rows.append((start.strftime("%Y-%m"), present(before), joined, present(before) + joined - present(end), present(end)))
    return pd.DataFrame(rows, columns=["month", "opening", "joined", "left", "closing"])
```

## Common mistakes

- Counts someone on the first day of absence
- Looks only at people who are still employed today

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
