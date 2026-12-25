## Approach

1. `transform("min")` writes the first month next to each payment.
2. The difference in months is the age.
3. Decide for each cohort which ages can be observed.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(payments):
    d = payments.copy()
    first = d.groupby("account")["month"].transform("min")
    d["month_no"] = (d["month"].dt.year - first.dt.year) * 12 + d["month"].dt.month - first.dt.month
    d["cohort"] = first
    table = d.pivot_table(index="cohort", columns="month_no", values="account", aggfunc="nunique").reindex(columns=range(0, 6)).fillna(0)
    size = table[0]
    last = pd.Timestamp("2026-06-01")
    rows = []
    for c in table.index:
        for k in range(0, (last.year - c.year) * 12 + last.month - c.month + 1):
            rows.append((c, k, int(size[c]), int(table.loc[c, k]), round(table.loc[c, k] / size[c] * 100, 1)))
    return pd.DataFrame(rows, columns=["cohort", "month_no", "cohort_size", "paying", "retention_pct"])
```

## Common mistakes

- Shows months that have not happened yet as 0%: young cohorts look terrible
- Divides by the month before instead of the starting size

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
