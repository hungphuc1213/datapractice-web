## Approach

1. Multiply each k by its probability and sum: that is the long-run average.
2. Var(X) = E[X²] − E[X]².

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(order_dist):
    d = order_dist.assign(x_p=order_dist["orders"] * order_dist["prob"],
                          x2_p=order_dist["orders"] ** 2 * order_dist["prob"])
    g = d.groupby("store")
    out = pd.DataFrame({"expected_orders": g["x_p"].sum()})
    out["variance"] = g["x2_p"].sum() - out["expected_orders"] ** 2
    out["sd"] = np.sqrt(out["variance"])
    return out.round(3).reset_index().sort_values("store")
```

## Common mistakes

- Averages the k values without weighting them by their probability
- Reports E[X²] as the variance (forgets to subtract E[X]²)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
