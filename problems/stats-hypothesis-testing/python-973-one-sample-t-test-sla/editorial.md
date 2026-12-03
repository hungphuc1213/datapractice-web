## Approach

1. Standard error = s / √n.
2. The question is one-sided (above 30 only), so compare with 1.645, not 1.96.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"].agg(n="count", mean_min="mean", sd_min="std").reset_index()
    g["t_stat"] = (g["mean_min"] - 30) / (g["sd_min"] / np.sqrt(g["n"]))
    g["breach"] = np.where(g["t_stat"] > 1.645, "yes", "no")
    g["mean_min"] = g["mean_min"].round(2)
    g["t_stat"] = g["t_stat"].round(3)
    return g[["city", "n", "mean_min", "t_stat", "breach"]].sort_values("city")
```

## Common mistakes

- Divides by s instead of the standard error s / √n
- Uses the two-sided critical value 1.96 for a one-sided question

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
