## Approach

1. Work in minutes to avoid fractions.
2. `left // minutes` gives the whole cases that fit.
3. Reduce the remaining time in each step of the loop.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(procedures, theatre):
    d = procedures.copy()
    d["margin"] = d["payment"] - d["variable_cost"]
    d["per_hour"] = d["margin"] / (d["theatre_min"] / 60)
    d = d.sort_values(["per_hour", "procedure"], ascending=[False, True]).reset_index(drop=True)
    left = int(theatre["hours_available"].iloc[0]) * 60
    cases = []
    for row in d.itertuples():
        k = min(row.waiting_patients, left // row.theatre_min)
        left -= k * row.theatre_min
        cases.append(k)
    d["cases"] = cases
    d["total_margin"] = d["cases"] * d["margin"]
    d["margin_per_hour"] = d["per_hour"].round(0)
    return d[["procedure", "margin", "margin_per_hour", "cases", "total_margin"]]
```

## Common mistakes

- Starts with the largest margin per case and uses up the theatre
- Plans more operations than there are patients

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
