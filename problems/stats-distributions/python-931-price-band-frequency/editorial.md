## Approach

1. `pd.cut(..., bins=[0, 100, …, 500, np.inf], right=False, labels=…)` puts each price in a band that includes its lower edge.
2. `value_counts().reindex(LABELS, fill_value=0)` keeps every band, in order, even when it is empty.
3. Divide by the number of products for the share and round.

## Reference solution

```python
import numpy as np
import pandas as pd


LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


def solve(products):
    band = pd.cut(
        products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], right=False, labels=LABELS
    )
    counts = band.value_counts().reindex(LABELS, fill_value=0)
    out = pd.DataFrame({"price_band": LABELS, "products": counts.to_numpy()})
    out["share_pct"] = (out["products"] / len(products) * 100).round(2)
    return out
```

## Common mistakes

- Uses `pd.cut` with the default `right=True` -> a price of exactly 100, 200… lands in the band below
- Drops bands with no products instead of showing them with 0

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
