## Approach

1. Convert percent to fractions first.
2. `np.ceil` rounds up, `np.maximum` sets the minimum.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(plans):
    d = plans.copy()
    p, e = d["base_rate_pct"] / 100, d["min_effect_points"] / 100
    n = np.ceil((16 * p * (1 - p) / e**2).round(6))
    d["visitors_per_group"] = n.astype(int)
    d["days_needed"] = np.maximum(np.ceil(2 * n / d["visitors_per_day"]), 14).astype(int)
    d["feasible"] = np.where(d["days_needed"] <= 42, "yes", "no")
    return d.sort_values("experiment")[["experiment", "visitors_per_group", "days_needed", "feasible"]]
```

## Common mistakes

- Fills only one of the two groups
- Allows tests of a few days, which miss the weekend

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
