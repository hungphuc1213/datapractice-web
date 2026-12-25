## Approach

1. Pivot to one row per experiment.
2. An interval that contains 0 proves nothing in either direction.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(results):
    p = results.pivot(index="experiment", columns="variant", values=["visitors", "buyers"])
    na, nb = p["visitors"]["A"], p["visitors"]["B"]
    ra, rb = p["buyers"]["A"] / na, p["buyers"]["B"] / nb
    se = np.sqrt(ra * (1 - ra) / na + rb * (1 - rb) / nb)
    d = rb - ra
    out = pd.DataFrame({"diff_points": d * 100, "low": (d - 1.96 * se) * 100, "high": (d + 1.96 * se) * 100})
    out["verdict"] = np.select([out["low"] > 0, out["high"] < 0], ["B better", "B worse"], "Not proven")
    return out.round(2).reset_index().sort_values("experiment")
```

## Common mistakes

- Names a winner from the sign of the difference
- Uses one standard error: only 68% confidence

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
