## Approach

1. Cumulative amount due per loan against total paid: an instalment is covered when `cum_due <= paid`.
2. The first instalment not covered gives the due date to count from.
3. `reindex` and `fillna(0)` keep the loans that are up to date.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(schedule, payments):
    today = pd.Timestamp("2026-06-30")
    s = schedule.sort_values(["loan_id", "instalment_no"]).copy()
    s["cum_due"] = s.groupby("loan_id")["amount_due"].cumsum()
    paid = payments.groupby("loan_id")["amount"].sum()
    s["paid"] = s["loan_id"].map(paid).fillna(0)
    late = s[s["cum_due"] > s["paid"]]
    oldest = late.groupby("loan_id")["due_date"].min()
    g = s.groupby("loan_id").agg(due=("amount_due", "sum"), paid_amount=("paid", "first"))
    out = pd.DataFrame({"overdue_amount": (g["due"] - g["paid_amount"]).clip(lower=0).astype("int64")})
    out["dpd"] = (today - oldest).dt.days.reindex(out.index).fillna(0).astype(int)
    out["risk_group"] = np.select([out["dpd"] == 0, out["dpd"] <= 30, out["dpd"] <= 90], ["current", "1-30", "31-90"], "90+")
    return out.reset_index().sort_values(["dpd", "loan_id"], ascending=[False, True])
```

## Common mistakes

- Counts from the newest unpaid instalment, which makes every loan look better
- Compares the total paid with each single instalment
- Treats a partly paid instalment as covered

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
