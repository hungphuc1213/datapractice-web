## Approach

1. Loop over `groupby('channel')` (or use `apply`).
2. `Series.corr` computes Pearson's r by default.
3. Square the unrounded r for r², round both, then sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(weekly_marketing):
    rows = []
    for channel, g in weekly_marketing.groupby("channel"):
        r = g["ad_spend"].corr(g["revenue"])
        rows.append({"channel": channel, "weeks": len(g), "pearson_r": round(r, 4), "r_squared": round(r**2, 4)})
    return pd.DataFrame(rows).sort_values("pearson_r", ascending=False)
```

## Common mistakes

- Uses the Spearman rank correlation instead of Pearson
- Computes one correlation on all channels together and repeats it for every channel

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
