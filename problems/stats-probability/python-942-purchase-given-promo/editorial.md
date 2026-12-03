## Approach

1. Label each session `promo` / `no_promo` with `np.where`.
2. Group by the label: count sessions, sum `purchased`.
3. P(purchase | group) divides by the group's sessions; P(group | purchase) divides by all purchases.
4. Round and sort (alphabetical order puts `no_promo` first).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(sessions):
    df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
    g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
    g["p_purchase_given_group"] = (g["purchases"] / g["sessions"]).round(4)
    g["share_of_purchases"] = (g["purchases"] / g["purchases"].sum()).round(4)
    return g.sort_values("group")
```

## Common mistakes

- Puts P(group | purchase) in the purchase-rate column -> confuses P(A | B) with P(B | A)
- Divides each group's purchases by all sessions -> a joint probability, not a conditional one

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
