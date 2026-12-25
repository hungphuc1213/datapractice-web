## Approach

1. Pivot to one row per device.
2. Compare each device with the total rate before.
3. Check that both columns together equal the total change.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(visits):
    p = visits.pivot(index="device", columns="period", values=["visits", "orders"])
    v0, v1 = p["visits"]["before"], p["visits"]["after"]
    c0, c1 = p["orders"]["before"] / v0, p["orders"]["after"] / v1
    s0, s1 = v0 / v0.sum(), v1 / v1.sum()
    total0 = (s0 * c0).sum()
    out = pd.DataFrame({"cvr_before_pct": c0 * 100, "cvr_after_pct": c1 * 100, "mix_effect": (s1 - s0) * (c0 - total0) * 100, "rate_effect": s1 * (c1 - c0) * 100})
    return out.astype(float).round(3).reset_index().sort_values("device")
```

## Common mistakes

- Weights the rate change with the old share, so the parts do not add up
- Multiplies the mix with the plain CVR: every growing device looks like a gain

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
