## Approach

1. Integer division gives the band: `score // 50 * 50`.
2. Each curve is divided by its own total, so both end at 100%.
3. KS around 40 or more usually means a useful scorecard, below 20 a weak one.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(loans):
    d = loans.copy()
    d["band"] = d["score"] // 50 * 50
    g = d.groupby("band").agg(loans=("loan_id", "count"), bad=("is_bad", "sum")).reset_index().sort_values("band")
    g["good"] = g["loans"] - g["bad"]
    g["cum_bad_pct"] = g["bad"].cumsum() / g["bad"].sum() * 100
    g["cum_good_pct"] = g["good"].cumsum() / g["good"].sum() * 100
    g["gap"] = (g["cum_bad_pct"] - g["cum_good_pct"]).round(2)
    g["is_ks"] = np.where(g["gap"] == g["gap"].max(), "yes", "no")
    g[["cum_bad_pct", "cum_good_pct"]] = g[["cum_bad_pct", "cum_good_pct"]].round(2)
    return g[["band", "loans", "bad", "cum_bad_pct", "cum_good_pct", "gap", "is_ks"]]
```

## Common mistakes

- Divides both curves by all loans
- Rounds to the nearest 50 instead of down

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
