## Approach

1. P(X ≥ k) is easiest through the complement: 1 − P(X ≤ k − 1).
2. `range(k)` gives 0 … k − 1.
3. `math.comb(n, i)` is the number of ways to choose which i visitors convert.

## Reference solution

```python
import numpy as np
import pandas as pd


import math


def solve(campaigns):
    rows = []
    for _, r in campaigns.iterrows():
        n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
        below = sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k))
        rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2), "p_at_least_target": round(1 - below, 4)})
    return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
```

## Common mistakes

- Computes P(X = target) instead of P(X ≥ target)
- Off by one: computes P(X > target) (sums i ≤ target)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
