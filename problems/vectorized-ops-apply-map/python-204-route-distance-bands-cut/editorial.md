## Approach

1. `pd.cut(values, bins, labels)` puts each value into an interval.
2. By default intervals are closed on the right, `(800, 2000]`; `right=False` makes them `[800, 2000)` as the task asks.
3. Use `np.inf` as the last edge and convert the categorical result to text with `.astype(str)`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(routes):
    out = routes[["route_code", "distance_km"]].copy()
    out["band"] = pd.cut(routes["distance_km"], bins=[0, 800, 2000, np.inf],
                         labels=["Short", "Medium", "Long"], right=False).astype(str)
    return out
```

## Common mistakes

- Default right=True → exactly 800 km lands in Short
- Uses qcut (equal-size groups) instead of fixed boundaries

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
