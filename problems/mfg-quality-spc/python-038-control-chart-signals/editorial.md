## Approach

1. Sort by `sample_no` first.
2. A new run starts where the side changes: `(side != side.shift()).cumsum()`.
3. `cumcount() + 1` counts inside the run.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(samples):
    d = samples.sort_values("sample_no").copy()
    ref = d.loc[d["sample_no"] <= 20, "length_mm"]
    mean, sd = ref.mean(), ref.std(ddof=1)
    d["low"], d["high"] = round(mean - 3 * sd, 3), round(mean + 3 * sd, 3)
    out = (d["length_mm"] - mean).abs() > 3 * sd
    side = np.sign(d["length_mm"] - mean)
    run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
    d["run_length"] = run
    d["signal"] = np.select([out, (run >= 8) & (side != 0)], ["outside limits", "shift"], "")
    return d[(d["signal"] != "") & (d["sample_no"] > 20)][["sample_no", "length_mm", "low", "high", "run_length", "signal"]]
```

## Common mistakes

- Calculates the limits with the bad samples, so they widen and hide the problem
- Looks only for outliers and misses the slow shift

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
