## Approach

1. Sum users and conversions per week and variant, then divide: big days weigh more, as they should.
2. An uplift that is large in week 1 and small afterwards is a novelty effect: judge the test on the later weeks.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily):
    g = daily.groupby(["week", "variant"])[["users", "conversions"]].sum()
    cr = (g["conversions"] / g["users"]).unstack("variant")
    out = pd.DataFrame({
        "week": cr.index,
        "cr_a_pct": (cr["A"] * 100).round(3).values,
        "cr_b_pct": (cr["B"] * 100).round(3).values,
        "uplift_pct": ((cr["B"] / cr["A"] - 1) * 100).round(1).values,
    })
    return out.sort_values("week")
```

## Common mistakes

- Averages the daily rates instead of pooling users and conversions
- Reports the absolute difference in points instead of the relative uplift

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
