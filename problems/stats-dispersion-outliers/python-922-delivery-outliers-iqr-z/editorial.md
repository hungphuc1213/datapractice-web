## Approach

1. Compute Q1, Q3 and IQR = Q3 − Q1 on `minutes`, then the two fences.
2. Compute z with the mean and the sample sd (`Series.std()` already uses n − 1).
3. Turn both conditions into 1 / 0 columns with `.astype(int)`.
4. Keep rows where either flag is 1 (`|`), select the columns and sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    m = deliveries["minutes"]
    q1, q3 = m.quantile(0.25), m.quantile(0.75)
    iqr = q3 - q1
    z = (m - m.mean()) / m.std()
    out = deliveries.assign(
        iqr_flag=((m < q1 - 1.5 * iqr) | (m > q3 + 1.5 * iqr)).astype(int),
        z_flag=(z.abs() > 2.5).astype(int),
    )
    out = out[(out["iqr_flag"] == 1) | (out["z_flag"] == 1)]
    return out[["order_id", "minutes", "iqr_flag", "z_flag"]].sort_values("order_id")
```

## Common mistakes

- Computes z with the population sd (ddof=0) -> borderline orders get flagged by mistake
- Keeps only orders flagged by both rules (AND) instead of at least one (OR)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
