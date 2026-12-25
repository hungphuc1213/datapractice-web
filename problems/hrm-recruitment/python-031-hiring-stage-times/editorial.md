## Approach

1. Pivot to one row per application and one column per stage.
2. Subtract neighbouring columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(stage_log):
    order = ["Applied", "Screened", "Interviewed", "Offered", "Accepted"]
    w = stage_log.pivot(index="application_id", columns="stage", values="reached_on").reindex(columns=order)
    rows = []
    for a, b in zip(order, order[1:]):
        days = (w[b] - w[a]).dt.days.dropna()
        rows.append((f"{a} → {b}", len(days), round(len(days) / w[a].notna().sum() * 100, 1), float(days.median()), int((days > 14).sum())))
    return pd.DataFrame(rows, columns=["step", "candidates", "pass_rate_pct", "median_days", "over_14_days"])
```

## Common mistakes

- Divides by all applications, so late steps look terrible
- Uses the average: a few forgotten candidates dominate

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
