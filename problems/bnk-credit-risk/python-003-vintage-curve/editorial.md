## Approach

1. Compute MOB from year and month differences.
2. "Ever" means: keep every row up to MOB k with `dpd` ≥ 30, then take the unique loans.
3. Mask immature vintages with `where(age >= k)`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(loans, monthly_dpd):
    m = monthly_dpd.merge(loans, on="loan_id")
    m["mob"] = (m["report_month"].dt.year - m["disbursed_month"].dt.year) * 12 + m["report_month"].dt.month - m["disbursed_month"].dt.month
    last = monthly_dpd["report_month"].max()
    out = loans.groupby("disbursed_month").agg(loans=("loan_id", "count"), amount=("amount", "sum")).reset_index()
    age = (last.year - out["disbursed_month"].dt.year) * 12 + last.month - out["disbursed_month"].dt.month
    for mob in (3, 6):
        bad = m[(m["mob"] <= mob) & (m["dpd"] >= 30)]["loan_id"].unique()
        amt = loans[loans["loan_id"].isin(bad)].groupby("disbursed_month")["amount"].sum()
        rate = (out["disbursed_month"].map(amt).fillna(0) / out["amount"] * 100).round(2)
        out[f"bad_rate_mob{mob}"] = rate.where(age >= mob)
    return out.sort_values("disbursed_month")
```

## Common mistakes

- Looks only at the status in month k and forgets loans that were late earlier
- Shows young vintages as if they were already measured

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
