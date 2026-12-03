## Approach

1. Aggregate revenue per day (only days with data, as asked).
2. `shift(1)` moves values one row down, so each row sees the previous one; `diff()` = value - previous, `pct_change()` = value / previous - 1.
3. Round each column as required and format the date.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    rev = charging_sessions.groupby(charging_sessions["start_time"].dt.normalize())["cost_usd"].sum()
    out = pd.DataFrame({"revenue": rev, "prev_revenue": rev.shift(1), "change": rev.diff(), "change_pct": rev.pct_change() * 100})
    out[["revenue", "prev_revenue", "change"]] = out[["revenue", "prev_revenue", "change"]].round(2)
    out["change_pct"] = out["change_pct"].round(1)
    out = out.reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "revenue", "prev_revenue", "change", "change_pct"]]
```

## Common mistakes

- shift(-1) → compares with the NEXT day
- Forgets * 100 on pct_change

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
