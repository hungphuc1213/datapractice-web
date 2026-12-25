## Approach

1. Create all days with `pd.date_range`.
2. Check your result: census today = census yesterday + admissions − discharges.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(stays, wards):
    rows = []
    for w in wards.itertuples():
        s = stays[stays["ward"] == w.ward]
        for d in pd.date_range("2026-06-01", "2026-06-14"):
            census = ((s["admitted_on"] <= d) & (s["discharged_on"].isna() | (s["discharged_on"] > d))).sum()
            rows.append((w.ward, d, int((s["admitted_on"] == d).sum()), int((s["discharged_on"] == d).sum()), int(census), int(w.beds - census)))
    return pd.DataFrame(rows, columns=["ward", "day", "admissions", "discharges", "census", "free_beds"]).sort_values(["ward", "day"])
```

## Common mistakes

- Counts patients who left during the day
- Loses the patients without a discharge date

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
