## Approach

1. Merge accounts and plans first. This gives every allowed pair.
2. A left join keeps the pairs without usage.
3. `count` skips NaN, `size` does not.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(accounts, plan_features, usage):
    eligible = accounts.merge(plan_features, on="plan")
    used = usage.groupby(["account", "feature"], as_index=False).agg(days=("used_on", "nunique"))
    d = eligible.merge(used, on=["account", "feature"], how="left")
    g = d.groupby("feature")
    out = pd.DataFrame({"eligible": g.size(), "adopters": g["days"].count(), "avg_days_used": g["days"].mean().round(2)})
    out["adoption_pct"] = (out["adopters"] / out["eligible"] * 100).round(1)
    out["regular_pct"] = (d["days"].ge(3).groupby(d["feature"]).sum() / out["eligible"] * 100).round(1)
    return out.reset_index()[["feature", "eligible", "adopters", "adoption_pct", "avg_days_used", "regular_pct"]].sort_values(["adoption_pct", "feature"], ascending=[False, True])
```

## Common mistakes

- Divides by all accounts, also those without the feature
- Counts the trials of Starter customers as adoption

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
