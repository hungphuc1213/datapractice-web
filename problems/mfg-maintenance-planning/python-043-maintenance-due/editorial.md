## Approach

1. Filter the kind, then take the latest date per machine.
2. Convert days to running hours before comparing.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(machines, jobs):
    today = pd.Timestamp("2026-06-30")
    last = jobs[jobs["kind"] == "service"].groupby("machine")["job_date"].max()
    d = machines.copy()
    d["last_service"] = d["machine"].map(last)
    d["hours_since"] = (today - d["last_service"]).dt.days * d["hours_per_day"]
    d["used_pct"] = (d["hours_since"] / d["interval_hours"] * 100).round(1)
    d["status"] = np.select([d["hours_since"] >= d["interval_hours"], d["hours_since"] >= 0.8 * d["interval_hours"]], ["Overdue", "Plan now"], "OK")
    return d.sort_values(["used_pct", "machine"], ascending=[False, True])[["machine", "last_service", "hours_since", "used_pct", "status"]]
```

## Common mistakes

- Lets a repair reset the counter, so overdue machines look fine
- Compares days with an interval in hours

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
