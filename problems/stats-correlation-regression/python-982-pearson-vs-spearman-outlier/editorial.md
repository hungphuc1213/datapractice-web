## Approach

1. Pearson: `stores['staff'].corr(stores['revenue'])`. The outlier pulls it far from the typical pattern.
2. Spearman: rank both columns with `rank()` (average ranks for ties), then take the Pearson correlation of the ranks. Ranks cap the outlier's influence.
3. Put both in a two-row DataFrame and round.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(stores):
    return pd.DataFrame(
        {
            "method": ["pearson", "spearman"],
            "r": [
                round(stores["staff"].corr(stores["revenue"]), 4),
                round(stores["staff"].rank().corr(stores["revenue"].rank()), 4),
            ],
        }
    )
```

## Common mistakes

- Ranks with `method='first'` before Pearson -> tied staff counts get different ranks
- Ranks with `method='dense'` -> ties are not given their average rank

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
