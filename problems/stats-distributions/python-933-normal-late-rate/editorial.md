## Approach

1. For each zone, take its delivery times.
2. Standardise the promise: z = (promise − mean) / sd.
3. The upper-tail probability of a standard normal is 0.5 × erfc(z / √2); `math.erfc` is in the standard library.
4. Check the estimate against the observed share: z ≈ 1 → about 16% late, z ≈ 2 → about 2.5% (rule 68-95-99.7).

## Reference solution

```python
import numpy as np
import pandas as pd


import math


def solve(deliveries, sla):
    rows = []
    for _, r in sla.iterrows():
        s = deliveries.loc[deliveries["zone"] == r["zone"], "minutes"]
        mean, sd = s.mean(), s.std(ddof=1)
        z = (r["promise_min"] - mean) / sd
        rows.append({"zone": r["zone"], "mean_min": round(mean, 2), "sd_min": round(sd, 2), "z": round(z, 2),
                     "est_late_pct": round(50 * math.erfc(z / math.sqrt(2)), 2),
                     "actual_late_pct": round((s > r["promise_min"]).mean() * 100, 2)})
    return pd.DataFrame(rows).sort_values("zone")
```

## Common mistakes

- Returns P(X < promise), the on-time share, instead of the late share
- Uses the population SD (`ddof=0`, NumPy's default)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
