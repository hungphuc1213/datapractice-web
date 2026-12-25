## Approach

1. `pivot_table` turns the types into columns.
2. `cumsum` rolls the balance forward.
3. Replace a loss of 0 by NaN before you divide.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(movements, opening):
    t = movements.pivot_table(index="month", columns="type", values="amount", aggfunc="sum")
    t = t.reindex(columns=["new", "reactivation", "expansion", "contraction", "churn"]).fillna(0).sort_index()
    gain = t["new"] + t["reactivation"] + t["expansion"]
    loss = t["contraction"] + t["churn"]
    closing = opening["mrr"].iloc[0] + (gain - loss).cumsum()
    start = closing - (gain - loss)
    out = pd.DataFrame({"opening_mrr": start, "gained": gain, "lost": loss, "closing_mrr": closing})
    out["growth_pct"] = ((closing / start - 1) * 100).round(1)
    out["quick_ratio"] = (gain / loss.where(loss > 0)).round(2)
    return out.reset_index()
```

## Common mistakes

- A month without contraction becomes NaN instead of 0
- Forgets customers who reduced their plan

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
