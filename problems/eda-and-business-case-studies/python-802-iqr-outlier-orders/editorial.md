## Approach

1. `quantile([0.25, 0.75])` returns both quartiles at once.
2. The fences are Q1 - 1.5·IQR and Q3 + 1.5·IQR; the IQR rule is robust because quartiles are not pulled by extreme values (unlike mean and std).
3. Filter both sides and label them with `np.where`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    q1, q3 = orders["amount_usd"].quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = orders[(orders["amount_usd"] < low) | (orders["amount_usd"] > high)].copy()
    out["side"] = np.where(out["amount_usd"] > high, "high", "low")
    return out.sort_values("amount_usd", ascending=False)[["order_id", "customer_id", "amount_usd", "side"]]
```

## Common mistakes

- Uses 3 x IQR fences (extreme outliers only) instead of 1.5 x IQR
- Uses mean ± 1.5 std instead of the IQR fences

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
