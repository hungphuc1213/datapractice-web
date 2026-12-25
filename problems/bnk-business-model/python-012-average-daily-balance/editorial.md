## Approach

1. Pivot: one column per account, one row per change day.
2. Add all the days of June to the index, sort, then `ffill()`.
3. Cut out June **after** the fill, otherwise the May balance is lost.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(balance_changes):
    days = pd.date_range("2026-06-01", "2026-06-30")
    w = balance_changes.pivot(index="change_date", columns="account_id", values="balance")
    w = w.reindex(w.index.union(days)).sort_index().ffill().loc[days]
    out = pd.DataFrame({"average_balance": w.mean(), "month_end_balance": w.iloc[-1]})
    out["average_balance"] = out["average_balance"].round(0)
    out["interest"] = (out["average_balance"] * 0.024 * 30 / 365).round(0)
    out.index.name = "account_id"
    return out.reset_index().sort_values("account_id")
```

## Common mistakes

- Averages the rows that exist, so a balance held 20 days weighs as much as one held 1 day
- Pays interest on the last balance
- Fills backwards: a deposit counts before it was made

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
