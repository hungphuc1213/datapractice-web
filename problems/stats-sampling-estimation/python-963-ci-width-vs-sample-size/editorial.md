## Approach

1. Sort by `order_id` and keep the `amount` Series.
2. Loop over the three sizes; `head(n)` takes the first n orders.
3. Width = 2 × 1.96 × sd / √n: it shrinks roughly with √n, so 4× the data halves the width.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.sort_values("order_id")["amount"]
    rows = []
    for n in [25, 100, len(a)]:
        s = a.head(n)
        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 2 * 1.96 * s.std() / np.sqrt(n)})
    return pd.DataFrame(rows).round(2)
```

## Common mistakes

- Takes the first rows as they come instead of the first orders by `order_id`
- Reports the margin of error (1.96 × se) as the width -> forgets that the interval spans both sides of the mean

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
