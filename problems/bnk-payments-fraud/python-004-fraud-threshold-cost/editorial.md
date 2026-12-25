## Approach

1. Build two boolean Series: alert and fraud.
2. Precision divides by alerts, recall by all fraud.
3. Turn both errors into money: missed fraud and review work.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(payments, settings):
    cost = settings["review_cost"].iloc[0]
    rows = []
    for t in (50, 70, 90):
        alert = payments["risk_score"] >= t
        fraud = payments["is_fraud"] == 1
        hit = (alert & fraud).sum()
        missed = payments.loc[~alert & fraud, "amount"].sum()
        rows.append({"threshold": t, "alerts": int(alert.sum()), "precision_pct": round(hit / alert.sum() * 100, 2), "recall_pct": round(hit / fraud.sum() * 100, 2),
                     "missed_fraud": int(missed), "total_cost": int(missed + cost * alert.sum())})
    return pd.DataFrame(rows).sort_values("threshold")
```

## Common mistakes

- Uses > instead of ≥, so a score equal to the threshold escapes
- Swaps precision and recall
- Charges only the false alerts, but every alert needs a review

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
