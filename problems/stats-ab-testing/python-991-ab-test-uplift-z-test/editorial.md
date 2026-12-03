## Approach

1. Count users and conversions per variant with `groupby('variant')['converted'].agg(['count', 'sum'])`.
2. Under H0 both variants share one rate, so the z-test uses the pooled rate in the standard error.
3. Relative uplift divides by the control rate; compare |z| with 1.96 for the 5% level.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(ab_users):
    g = ab_users.groupby("variant")["converted"].agg(["count", "sum"])
    na, nb = g.loc["A", "count"], g.loc["B", "count"]
    pa, pb = g.loc["A", "sum"] / na, g.loc["B", "sum"] / nb
    pooled = (g.loc["A", "sum"] + g.loc["B", "sum"]) / (na + nb)
    z = (pb - pa) / np.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    return pd.DataFrame(
        {
            "users_a": [int(na)],
            "users_b": [int(nb)],
            "cr_a": [round(pa, 4)],
            "cr_b": [round(pb, 4)],
            "uplift_pct": [round((pb / pa - 1) * 100, 2)],
            "z_stat": [round(z, 3)],
            "significant": ["yes" if abs(z) > 1.96 else "no"],
        }
    )
```

## Common mistakes

- Reports the difference in percentage points (cr_b − cr_a) × 100 as the uplift
- Uses the unpooled standard error √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B) instead of the pooled one

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
