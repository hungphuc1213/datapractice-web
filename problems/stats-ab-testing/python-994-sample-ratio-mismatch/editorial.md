## Approach

1. SRM is a chi-square goodness-of-fit test against 50/50.
2. A 0.7-point gap is noise with 4,000 users but a real problem with 40,000.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(experiments):
    out = experiments.copy()
    e = (out["users_a"] + out["users_b"]) / 2
    chi2 = (out["users_a"] - e) ** 2 / e + (out["users_b"] - e) ** 2 / e
    out["share_a_pct"] = (out["users_a"] / (out["users_a"] + out["users_b"]) * 100).round(2)
    out["chi2"] = chi2.round(3)
    out["srm"] = np.where(chi2 > 3.841, "yes", "no")
    return out.sort_values("experiment")
```

## Common mistakes

- Divides by the observed counts instead of the expected ones
- Flags SRM when the share is off by more than 1 point, whatever the sample size

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
