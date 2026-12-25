## Approach

1. Turn the margin into money first.
2. `np.where` writes the decision.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(campaigns):
    d = campaigns.copy()
    d["roas"] = (d["revenue"] / d["spend"]).round(2)
    d["break_even_roas"] = (100 / d["margin_pct"]).round(2)
    d["profit"] = (d["revenue"] * d["margin_pct"] / 100 - d["spend"]).round(0)
    d["decision"] = np.where(d["profit"] > 0, "Scale", "Fix or stop")
    return d.sort_values("profit", ascending=False)[["campaign", "roas", "break_even_roas", "profit", "decision"]]
```

## Common mistakes

- Subtracts the spend from the revenue and forgets the cost of the products
- Uses a ROAS of 3 for every product, whatever its margin

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
