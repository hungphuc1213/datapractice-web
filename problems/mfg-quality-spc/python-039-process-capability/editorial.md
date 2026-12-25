## Approach

1. Group once for mean and standard deviation.
2. Cp asks: is the spread small enough? Cpk asks: and is it in the right place?

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(measurements, spec):
    lo, hi = spec["lower_spec"].iloc[0], spec["upper_spec"].iloc[0]
    g = measurements.groupby("machine")["diameter_mm"].agg(["mean", "std"])
    cp = (hi - lo) / (6 * g["std"])
    cpk = np.minimum(hi - g["mean"], g["mean"] - lo) / (3 * g["std"])
    g["cp"], g["cpk"] = cp.round(2), cpk.round(2)
    g["advice"] = np.select([cpk >= 1.33, cp >= 1.33], ["Capable", "Centre the process"], "Reduce the variation")
    g["mean"], g["std"] = g["mean"].round(3), g["std"].round(3)
    return g.reset_index().sort_values("machine")[["machine", "mean", "std", "cp", "cpk", "advice"]]
```

## Common mistakes

- Checks the upper limit only: a machine that runs too thin looks perfect
- Decides with Cp and ignores that the process is not centred

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
