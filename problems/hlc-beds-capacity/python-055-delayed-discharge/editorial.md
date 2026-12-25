## Approach

1. Subtract the two dates and keep the rows above 0.
2. Sum of the days and number of patients answer different questions.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(discharges):
    d = discharges.copy()
    d["days"] = (d["left_on"] - d["ready_on"]).dt.days
    late = d[d["days"] > 0]
    out = late.groupby("reason").agg(patients=("stay_id", "size"), blocked_days=("days", "sum"), avg_delay=("days", "mean")).reset_index()
    out["avg_delay"] = out["avg_delay"].round(1)
    out = out.sort_values(["blocked_days", "reason"], ascending=[False, True])
    out["share_pct"] = (out["blocked_days"] / out["blocked_days"].sum() * 100).round(1)
    out["beds_blocked"] = (out["blocked_days"] / 30).round(2)
    return out
```

## Common mistakes

- Ranks by the number of patients, not by the days
- Divides the delay by all patients of the ward

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
