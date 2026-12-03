## Approach

1. `axis=1` collapses the columns (one value per row); `axis=0` collapses the rows (one value per column).

## Reference solution

```python
import numpy as np


def warehouse_means(grid):
    return {"by_warehouse": np.round(grid.mean(axis=1), 2).tolist(), "by_hour": np.round(grid.mean(axis=0), 2).tolist()}
```

## Common mistakes

- axis=0 and axis=1 swapped

## Try it yourself

Close this tab, rewrite `warehouse_means` from memory, **Run** it on the sample data and **Submit**.
