## Approach

1. `Series.corr` gives Pearson r.
2. Strength is about |r|; the sign only tells the direction.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(weekly):
    rows = []
    for col in ["visits", "ad_spend_m", "discount_pct", "avg_rating"]:
        r = weekly[col].corr(weekly["revenue_m"])
        a = abs(r)
        rows.append({"metric": col, "r": round(r, 3),
                     "strength": "strong" if a >= 0.7 else "moderate" if a >= 0.4 else "weak",
                     "_abs": a})
    out = pd.DataFrame(rows).sort_values("_abs", ascending=False)
    return out[["metric", "r", "strength"]]
```

## Common mistakes

- Sorts by r instead of |r|, so strong negative correlations end up last
- Labels strength from r, so negative correlations are always 'weak'

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
