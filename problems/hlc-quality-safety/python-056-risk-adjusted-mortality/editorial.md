## Approach

1. Multiply the patients of each risk group by the reference rate, then add up per hospital.
2. Compare the crude rate and the ratio of Central and North.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(results, reference):
    d = results.merge(reference, on="risk_group")
    d["expected"] = d["patients"] * d["expected_rate"]
    out = d.groupby("hospital")[["patients", "deaths", "expected"]].sum()
    ratio = out["deaths"] / out["expected"]
    out["crude_rate_pct"] = (out["deaths"] / out["patients"] * 100).round(2)
    out["oe_ratio"] = ratio.round(2)
    out["reading"] = np.select([out["expected"] < 5, ratio > 1.2, ratio < 0.8], ["Too few cases", "Higher than expected", "Lower than expected"], "As expected")
    out["expected"] = out["expected"].round(2)
    return out.reset_index()[["hospital", "patients", "deaths", "crude_rate_pct", "expected", "oe_ratio", "reading"]].sort_values("hospital")
```

## Common mistakes

- Expects the same rate for every patient, light or severe
- Judges a hospital with one or two expected cases

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
